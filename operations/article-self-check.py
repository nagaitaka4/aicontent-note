#!/usr/bin/env python3
"""
記事MDファイルの機械チェック統合スクリプト。
rules/article-flow.mdの「機械チェック」項目をすべてここに集約する。
使い方: python3 operations/article-self-check.py articles/[slug].md

このスクリプトが検出できるのはルールのうち「grep・文字数・パターンで機械的に判定できるもの」のみ。
判断が必要な項目（事実性・トーン・体験談の圧縮加減など）はこのスクリプトの対象外。
実行後は必ずスクリプトの出力を読んでから記事を提示する（実行しただけで満足しない）。
"""

import os
import re
import subprocess
import sys
import itertools
from pathlib import Path
import difflib
from constraints import T, VAGUE_NOUN_RE, SOURCE_ONLY_RE, ISO_DATE_RE
from collections import Counter

# 2026-08-19追加：動作を抽象名詞に畳む構文（no.59でユーザー指摘）。
# 意味は通るが人が声に出して言わない形。既存の公開記事でヒット0本のものだけを入れている。
NG_AI_PHRASES = [
    r"ここまで.{0,15}(書いて|説明して|見て|解説して)きました",
    r"について整理すると、大きく",
    r"という点が重要です",
    r"ということが言えます",
    r"の要否",
    r"取れる手",
    r"を余儀なく",
    r"に他なりません",
    r"と言えるでしょう",
]

# 2026-08-19：「しましょう」だけでは「進めていきましょう」「見ていきましょう」が漏れる
NG_INSTRUCTION = ["ましょう"]
NG_CTA_OLD = ["コンテンツ更新が止まっていませんか", "▶", "お気軽にご相談ください。", "ぜひ"]
CTA_STANDARD = "企画から執筆・公開まで、まるごとお任せください。お気軽にご相談を。"
CTA_SHIGYO = "企画から執筆・公開まで、まるごとお任せください。お気軽にご相談を。"

# 意図的に同じ文言が複数回出てOK（CTA・ブロック名単独行など）
BOILERPLATE_EXACT = {
    CTA_STANDARD,
    CTA_SHIGYO,
    "お気軽にご相談を。",
    "お問い合わせフォームはこちら",
    "＼　ブログ更新が止まっている・記事運用を任せたい方へ　／",
    "＼　ブログ運用代行を行っています　／",
}


def strip_decoration(text):
    """字数を数えるとき、強調の記法そのものは本文に数えない（2026-08-26追加）。

    `==text==`（最重要・太字＋黄色マーカー）を導入したので、記法の記号が
    一文の長さ・段落の長さに乗らないようにする。`**` も同じ扱いにする。
    """
    text = re.sub(r"==(.+?)==", r"\1", text, flags=re.S)
    # 強調の中に `*` が入ることがある（例：Read(./.env.*)）。
    # `[^*]+` だと剥がせず、記号4文字ぶん字数が増えて誤検知になる（2026-09-22・no.70）。
    return re.sub(r"\*\*(.+?)\*\*", r"\1", text, flags=re.S)


def mask_code_blocks(body):
    """```で囲んだコードの欄を、行の数はそのままに「```」だけの行へ置き換える（2026-11-12追加・no.82）。
    コードの欄は読者が読む地の文ではない（プロンプトの実物など）。中身まで数えると、一文・段落の長さ・
    ・のネスト・引用の使い回しなどが、載せた実物に対して出ていた。行の数を変えないので、報告する行番号はずれない。
    「```」は文字だけの段落の連続チェックでは区切りとして数え、見える本文の字数には入らない。"""
    out, inside = [], False
    for line in body.split("\n"):
        if line.strip().startswith("```"):
            inside = not inside
            out.append("```")
        elif inside:
            out.append("```")
        else:
            out.append(line)
    return "\n".join(out)


def load(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    parts = text.split("---", 2)
    frontmatter = parts[1] if len(parts) > 2 else ""
    body = parts[2] if len(parts) > 2 else text
    return text, frontmatter, body


def visible_chars(body):
    """読者が読む本文の字数（2026-10-13追加）。URL・記法・空白・画像のaltを数えない。
    従来の「本文◯字」はリンクのURLまで数えていて、no.74では実際の読む量（2,614字）と
    4,336字の差があった。前の版と比べる歯止め（下）はこの字数で行う。"""
    t = re.sub(r'^!\[[^\]]*\]\([^)\s]+(?:\s+"([^"]*)")?\)$', lambda m: m.group(1) or "", body, flags=re.M)
    t = re.sub(r"\]\([^)]*\)", "]", t)
    t = re.sub(r"<br>|【[^】]*】", "", t)
    t = re.sub(r"[\s#|*=\[\]`\-]", "", t)
    return len(t)


def previous_committed_body(path):
    """コミット済みの前の版の本文（frontmatterを除く）。無ければNone。"""
    try:
        top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                             cwd=os.path.dirname(os.path.abspath(path)) or ".").stdout.strip()
        if not top:
            return None
        rel = os.path.relpath(os.path.abspath(path), top)
        r = subprocess.run(["git", "show", f"HEAD:{rel}"], capture_output=True, text=True, cwd=top)
        if r.returncode != 0:
            return None
        parts = r.stdout.split("---", 2)
        return parts[2] if len(parts) > 2 else r.stdout
    except Exception:
        return None


def fm_value(frontmatter, key):
    # 2026-09-10修正：`\s*` は改行も食うため、値が空のキー（下書きの`url:`など）で
    # 次の行を値として拾っていた。行内の空白だけを飛ばす。
    m = re.search(rf"^{key}:[^\S\n]*(.*)$", frontmatter, re.M)
    return m.group(1).strip() if m else ""


def report(label, ok, detail=""):
    mark = "OK" if ok else "NG"
    line = f"[{mark}] {label}"
    if detail:
        line += f" — {detail}"
    print(line)
    return ok


def main(path):
    text, frontmatter, body = load(path)
    lines = body.split("\n")
    # bodyはfrontmatter除去後のため、報告する行番号にファイル基準のオフセットを加える
    offset = text[: text.index(body)].count("\n") if body in text else 0
    body = mask_code_blocks(body)
    lines = body.split("\n")
    failures = 0

    print("=== 🤖 機械チェック（rules/article-flow.md準拠） ===\n")

    # --- フロントマター ---
    title = fm_value(frontmatter, "title")
    desc = fm_value(frontmatter, "description")
    if not report(f"タイトル{T['title_max']}字以内", len(title) <= T["title_max"], f"{len(title)}字: {title}"):
        failures += 1
    if not report(f"descriptionが{T['desc_min']}〜{T['desc_max']}字", T["desc_min"] <= len(desc) <= T["desc_max"], f"{len(desc)}字"):
        failures += 1

    # --- 禁止記号・表記 ---
    bad_bullets = [i for i, l in enumerate(lines, 1) if l.startswith("- ")]
    if not report("`-`箇条書きが残っていない", not bad_bullets, f"該当行: {bad_bullets}"):
        failures += 1

    nested = [
        i + offset
        for i, l in enumerate(lines, 1)
        # 2026-10-09：「Pro・Max」のように英数字どうしをつなぐ中黒は名前の一部なので、入れ子と見なさない（no.74で誤検知）
        if re.match(r"^・.*・", re.sub(r"(?<=[A-Za-z0-9])・(?=[A-Za-z0-9])", "", re.sub(r"\[.*?\]\(.*?\)", "", l)))
        and not l.lstrip().startswith(("|", "#"))
    ]
    if not report("`・`のネストがない", not nested, f"該当行（ファイル基準）: {nested}／項目内の列挙は`A / B`にする"):
        failures += 1

    blank_sep = re.findall(r"^・.*$\n\n^・.*$", body, re.M)
    if not report("`・`箇条書きが空行区切りになっていない（<br>を使う）", not blank_sep, f"{len(blank_sep)}件"):
        failures += 1

    # --- リンク記法（2026-09-10追加）---
    # 記事本文をチャットへ貼り付けたレビューが「リンク記法が崩れている」を繰り返し報告するが、
    # 実ファイルは4回とも正常だった（no.57で2回・no.66で2回。経緯はoperations/lessons.md）。
    # 原因は貼り付け時のエスケープ。毎回の出力に実測を残し、指摘が来た時点で証拠が揃う状態にする。
    # 画像は `![alt](url "title")` の形を取るため、URLの後ろの `"title"` を正常として許す。
    URL_PART = r'https?://[^\s()\[\]]+(?:\s+"[^"]*")?'
    # インラインコード（`[タイトル](URL)` のような記法の説明）は判定対象から外す
    text_nocode = re.sub(r"`[^`\n]*`", "", text)
    md_links = re.findall(rf"\[([^\]\[]+)\]\(({URL_PART})\)", text_nocode)
    # ページ内リンク `[問い](#q1)` は、見出し末尾の `{#q1}` とセットで使う（2026-09-18・no.69）。
    # 飛び先の見出しが無いリンクは、崩れたリンクとして数える。
    ANCHOR_PART = r"#[A-Za-z][\w-]*"
    anchors = set(re.findall(r"^#{2,3} .*\{#([A-Za-z][\w-]*)\}\s*$", text, re.M))
    md_links += re.findall(rf"\[([^\]\[]+)\]\(({ANCHOR_PART})\)", text_nocode)
    broken = [
        m.group(0)[:70]
        for m in re.finditer(r"\]\(([^)]*)\)", text_nocode)
        if not re.fullmatch(URL_PART, m.group(1))
        and not (re.fullmatch(ANCHOR_PART, m.group(1)) and m.group(1)[1:] in anchors)
    ]
    # `\[` `\]` `\(` `\)` のエスケープが混入していないか（貼り付け由来の典型）
    escaped = [
        i + 1
        for i, l in enumerate(text.split("\n"))
        if re.search(r"\\[\[\]()]", re.sub(r"`[^`\n]*`", "", l))
    ]
    if not report(
        "リンク記法が崩れていない",
        not broken and not escaped,
        f"正常なリンク{len(md_links)}本／崩れ{len(broken)}件{broken[:3] if broken else ''}"
        f"／リンク記号のエスケープがある行{escaped if escaped else 'なし'}",
    ):
        failures += 1

    fm_url = fm_value(frontmatter, "url")
    if not report(
        "frontmatterの`url`が生のURL（Markdownリンクにしない）",
        bool(re.fullmatch(r"https?://\S+", fm_url)) if fm_url else True,
        fm_url if fm_url else "url未記入",
    ):
        failures += 1

    # 2026-08-06：文頭の接続語・主題の「〜は」のあとに読点がないと読みづらいという
    # 指摘を受けて追加。目的語（〜を）や短い副詞の直後は対象外（読点過多を防ぐ）。
    CONJ = "ただし|しかし|また|なお|さらに|一方|逆に|つまり|そのため|例えば"
    comma_miss = []
    for i, l in enumerate(lines, 1):
        if l.lstrip().startswith(("|", "#", "・", "＼", ">")):
            continue
        for m in re.finditer(rf"(?:^|。)({CONJ})(?![、。])", l):
            comma_miss.append((i + offset, m.group(1)))
        for m in re.finditer(r"(当サービス|このメディア|当社)は(?![、。])", l):
            comma_miss.append((i + offset, m.group(0)))
        # 2026-08-07追加：サービス紹介文の主題を取りこぼしていた（「対応範囲と料金は」
        # 「当メディアのブログ運用代行は」がpublished記事へ混入）。
        # 一般の長い主題まで対象にすると全62記事が該当し検査として機能しないため、
        # サービス言及の型だけを対象にする。残りは目視で確認する（lessons.md参照）。
        # リンク記法はアンカーテキストに畳んでから判定する（URLの長さで検出が漏れるため）
        l_flat = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", l)
        for m in re.finditer(
            r"(当メディア(?:の[^、。]{0,20})?|(?:対応範囲|料金|価格|費用|プラン)[^、。]{0,10}[^、。でにとは])は(?![、。])",
            l_flat,
        ):
            comma_miss.append((i + offset, m.group(0)))
    if not report(
        "接続語・主題の「〜は」の後に読点がある",
        not comma_miss,
        f"該当（ファイル基準）: {comma_miss}／「ただし、」「当サービスは、」の形にする",
    ):
        failures += 1

    half_space = [i for i, l in enumerate(lines, 1) if re.search(r"[。、] ", l)]
    if not report("句読点の後に不要な半角スペースがない", not half_space, f"該当行: {half_space}"):
        failures += 1

    quote_block = re.findall(r"^> ", body, re.M)
    if not report("`>`（Markdown引用）を使っていない", not quote_block, f"{len(quote_block)}件"):
        failures += 1

    old_comment = "<!-- [WP入稿" in body
    if not report("旧HTMLコメント形式のブロック記法がない", not old_comment):
        failures += 1

    shikou = [i for i, l in enumerate(lines, 1) if "しましょう" in l]
    if not report("「〜しましょう」の指示形を使っていない", not shikou, f"該当行: {shikou}"):
        failures += 1

    kiji_ni_kaki = "記事に書き" in body
    if not report("「記事に書きます」ではなく「ノートに残します」", not kiji_ni_kaki):
        failures += 1

    pronoun = [i for i, l in enumerate(lines, 1) if re.search(r"僕|俺", l)]
    if not report("一人称が「私」で統一されている", not pronoun, f"該当行: {pronoun}"):
        failures += 1

    # --- 見出しルール ---
    h2s = re.findall(r"^## (.+)$", body, re.M)
    matome_h2 = [h for h in h2s if "まとめ" in h]
    if not report("H2見出しに「まとめ」がない", not matome_h2, f"{matome_h2}"):
        failures += 1

    # 2026-10-09：「導入」は、見出しの区切り（はじめに）として単独で使う形だけを禁止する。
    # 「Claude Code導入の手順」「会社に導入する」のように、KWや動詞の一部として使う形は対象外（no.74のKW「claude code 導入」で誤検知）
    ng_heading_words = [h for h in [title] + h2s
                        if re.search(r"結論|まとめ", h)
                        or re.search(r"(^|[\s　：:・、。｜|（(【])導入($|[\s　：:・、。｜|）)】]|編|部分)", h)]
    if not report("タイトル・見出しに「導入」「結論」「まとめ」がない", not ng_heading_words, f"{ng_heading_words}"):
        failures += 1

    # --- 表・H3の使いすぎ ---
    # 2026-08-12：NG判定からINFOに変更。公開53本の実測は中央値1.2個・最大5個で、
    # 上限3に当たった記事がほぼなく制約として機能していなかった。
    # かつ「表・ブロック要素中心の視覚的構成にする」という方針とは逆向きの制約だった。
    table_count = len(re.findall(r"^\|.*\|\s*$\n\|[-:| ]+\|", body, re.M))
    note = "（4個以上は多い。比較・多列情報以外を表にしていないか確認）" if table_count >= T["table_count_info"] else ""
    print(f"[INFO] 表 {table_count}個{note}")

    # --- 表に強調（太字かマーカー）があるか（2026-10-20 ユーザー指示・恒久）---
    # 「表の重要な部分を太字にしたりマーカーを入れたりして見やすく。この指摘も何度もしている」（no.75）。
    # 表の本文（見出し行と区切り行を除く）に `**` も `==` も無い表をNGにする。
    # 何を強調するかは目視：各行の要の語句を太字に、持ち帰ってほしい行・数字にマーカー。
    plain_tables = []
    for m in re.finditer(r"((?:^\|.*\|\s*$\n?)+)", body, re.M):
        rows = [r for r in m.group(1).strip("\n").split("\n") if r.strip()]
        if len(rows) < 3 or not re.fullmatch(r"\|[-:| ]+\|\s*", rows[1]):
            continue
        body_rows = "\n".join(rows[2:])
        if "**" not in body_rows and "==" not in body_rows:
            plain_tables.append(rows[0][:34])
    if not report("表に強調（太字かマーカー）がある", not plain_tables, f"強調の無い表: {plain_tables}／各行の要の語句を**太字**に、持ち帰ってほしい行・数字に==マーカー==を入れる"):
        failures += 1

    h3s = re.findall(r"^### ", body, re.M)
    # 同一H2配下のH3が3つ以上連続していないか
    h2_blocks = re.split(r"^## ", body, flags=re.M)[1:]
    over_h3 = [b.split("\n", 1)[0] for b in h2_blocks if len(re.findall(r"^### ", b, re.M)) >= T["h3_run_check"]]
    if over_h3:
        print(f"[要確認] 同一H2内にH3が3つ以上: {over_h3}（表化を検討）")

    # --- 表の直後で、表の内容を地の文で言い直していないか（2026-08-13追加）---
    # no.57で、表の各行を直後の段落が順番に説明し直す箇所が約400字あった。
    # 読者は同じ情報を2回読むことになり、一文が短くても「文字が多い」と感じる原因になる。
    # 数値の再出現で検出する。判断は目視のため[要確認]に留める（誤検知でシグナルを消さないため）。
    print("\n--- 表の言い直しチェック（表の直後の地の文に、表と同じ数値が出ていないか） ---")
    restate_hits = []
    for m in re.finditer(r"((?:^\|.*\|\s*$\n)+)", body, re.M):
        table_src = m.group(1)
        # 「no.7」等の記事番号は行ラベルとして本文でも自然に使うため除外する
        nums = set(re.findall(r"\d+", re.sub(r"no\.\s*\d+", "", table_src)))
        after = body[m.end():]
        # 次の見出し・表・箇条書き・ブロック・CTA・注記までを「表の直後の地の文」とみなす
        after = re.split(r"\n(?:#{2,3} |\||・|【|＼|※|---)", after)[0]
        after_nums = set(re.findall(r"\d+", re.sub(r"no\.\s*\d+", "", after)))
        shared = sorted(nums & after_nums, key=lambda x: -len(x))
        if len(shared) >= T["table_shared_nums"]:
            head = table_src.split("\n")[0][:34]
            restate_hits.append((head, shared[:6]))
    if restate_hits:
        for head, shared in restate_hits:
            print(f"[要確認] 表「{head}」の直後に同じ数値が{len(shared)}種類: {shared}")
        print("   → 表に書いた内容を文章で繰り返していないか確認する。要点1〜2文に畳む")
    else:
        print("[OK] 表の内容を直後の地の文で言い直している箇所はない")

    # --- ブロック要素（【ポイント】等）が長すぎないか ---
    block_matches = re.finditer(r"^【([^】]+)】<br>\n((?:.+\n?)+?)(?=\n\n|\n---|\Z)", body, re.M)
    long_blocks = []
    for m in block_matches:
        block_name, block_body = m.group(1), m.group(2)
        block_body_no_links = strip_decoration(
            re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", block_body)
        )
        block_chars = len(re.sub(r"\s|<br>", "", block_body_no_links))
        if block_chars > T["block_chars_max"]:
            long_blocks.append((block_name, block_chars))
    if not report(f"ブロック要素が{T['block_chars_max']}字以内", not long_blocks, f"{long_blocks}（一言で伝わる長さか確認・箇条書き2つ以上の対比説明は表に戻すことを検討。内容が濃く80字超が妥当な場合のみ目視判断でOK扱いにしてよい）"):
        failures += 1

    # --- 箇条書き3行以上連続（表化候補） ---
    bullet_runs = re.findall(r"(?:^・.*\n){3,}", body, re.M)
    if bullet_runs:
        print(f"[要確認] `・`箇条書きが3行以上連続する箇所が{len(bullet_runs)}件（表化を検討）")

    # --- AIっぽい接続表現 ---
    # 2026-10-30（no.78「AIっぽい文章の特徴と直し方」）：言い回しを例として見せる記事のために、
    # 「」の中と、見出しに「直す前」がある表のその列は数えない。地の文で使えば今までどおりNG。
    ai_hits = []
    before_col = None
    for i, l in enumerate(lines, 1):
        t = l
        if l.startswith("|"):
            cells = l.strip().strip("|").split("|")
            if before_col is None and any("直す前" in c for c in cells):
                before_col = next(k for k, c in enumerate(cells) if "直す前" in c)
            elif before_col is not None and before_col < len(cells):
                cells[before_col] = ""
            t = "|".join(cells)
        else:
            before_col = None
        t = re.sub(r"「[^」]*」", "", t)
        ai_hits += [(i, p) for p in NG_AI_PHRASES if re.search(p, t)]
    if not report("AIっぽい接続表現が混入していない", not ai_hits, f"{ai_hits}"):
        failures += 1

    # --- CTA ---
    cta_count = body.count("お問い合わせフォームはこちら")
    ng_cta_hits = [p for p in NG_CTA_OLD if p in body]
    is_standard_ok = (CTA_STANDARD in body) or (CTA_SHIGYO in body)
    print(f"[INFO] CTA出現回数: {cta_count}（副業検証シリーズ・Rシリーズは0が正しい。それ以外は通常2）")
    if cta_count > 0:
        if not report("CTA文言が現行フォーマット（通常/士業紹介型）と一致", is_standard_ok):
            failures += 1
        if not report("旧CTA表現（▶・ぜひ・お気軽にご相談ください等）が残っていない", not ng_cta_hits, f"{ng_cta_hits}"):
            failures += 1
    if cta_count == 2:
        cta_positions = [m.start() for m in re.finditer(r"お問い合わせフォームはこちら", body)]
        between = body[cta_positions[0]:cta_positions[1]]
        h2_between = len(re.findall(r"^## ", between, re.M))
        if not report(f"途中CTAと末尾CTAの間が{T['cta_gap_sections_min']}セクション以上", h2_between >= T["cta_gap_sections_min"], f"{h2_between}セクション"):
            failures += 1

    # --- 関連記事 ---
    related_match = re.search(r"\*\*関連記事\*\*\n((?:・.*\n?)+)", body)
    if related_match:
        related_items = [l for l in related_match.group(1).split("\n") if l.strip()]
        report(f"関連記事が{T['related_count']}本", len(related_items) == T["related_count"], f"{len(related_items)}本")

    # --- 外部一次情報リンク（2026-08-12追加。ルール自体は2026-08-03制定）---
    # GEO論文（arXiv:2311.09735）で統計的に有意だった3施策のうち、このメディアが
    # 手当てできているのはサイテーション（引用元明示）。ルールはあるが機械チェックがなく
    # 形骸化しやすいためINFOで可視化する（公開53本中46本が0本のまま）。
    all_links = re.findall(r"\[([^\]]*)\]\((https?://[^)]+)\)", body)
    ext_links = [u for _, u in all_links if "aicontent-note.com" not in u]
    int_links = [u for _, u in all_links if "aicontent-note.com" in u]
    hint = ""
    if not ext_links:
        hint = "（統計・製品・公式の仕組みに触れているなら一次情報へのリンクが要る）"
    print(f"[INFO] 外部一次情報リンク {len(ext_links)}本／内部リンク {len(int_links)}本{hint}")

    # --- 外部リンクを貼る語句（2026-11-24追加・no.91）---
    # リンクは出典の名前（「日経COMEMO」「Google CloudのDORAレポート」「Workdayの調査」）に貼る。
    # no.91では「生成AIに当てはめています」（述語）と「調査」（名前の抜けた一語）に貼っていて、
    # 別のレビュー役2回とGPTレビューを素通りし、入稿後にユーザーが指摘した。
    # 述語で終わる語句・名前の無い一般語だけの語句をNGにする。やむを得ないときだけ ALLOW_ANCHOR="理由"。
    generic_anchor = {"調査", "レポート", "記事", "ページ", "こちら", "ここ", "発表", "資料",
                      "データ", "解説", "説明", "論文", "報告", "リンク", "ブログ", "サイト"}
    bad_anchors = [a for a, u in all_links if "aicontent-note.com" not in u
                   and (a.strip() in generic_anchor
                        or re.search(r"(ます|ました|ません|ている|ていた|した|です|でした)$", a.strip()))]
    allow_anchor = os.environ.get("ALLOW_ANCHOR", "")
    report(
        "外部リンクは出典の名前に貼る（述語・「調査」だけの語句に貼らない）",
        not bad_anchors or bool(allow_anchor),
        f"{bad_anchors[:5]}" + (f"／許可の理由：{allow_anchor}" if allow_anchor and bad_anchors else ""),
    )

    # --- 英語のページへのリンク・英語の引用（2026-10-28追加・no.77）---
    # 調べるのは英語の一次情報でよいが、読者は英語を読めない。リンク先は日本語版、
    # 引用は日本語の説明にする。no.77では英語リンク4本と英語の引用1か所が、
    # 別のレビュー役2回とGPTレビュー2回を素通りした（ユーザー指摘「英語のページで読むことが不可能」）。
    # 日本語版が本当に無いときだけ ALLOW_EN_LINK="理由" で通す。
    # 日本語版が無いと確かめ、本文で中身を日本語で説明しているリンクは operations/en-link-allow.tsv に
    # 理由つきで載せる（10/28・既存の公開記事16本）。載っているURLは毎回の ALLOW_EN_LINK なしで通る。
    allow_tsv = os.path.join(os.path.dirname(os.path.abspath(__file__)), "en-link-allow.tsv")
    allowed_en = set()
    if os.path.exists(allow_tsv):
        allowed_en = {l.split("\t")[0] for l in open(allow_tsv, encoding="utf-8")
                      if l.strip() and not l.startswith("#")}
    en_links = [u for _, u in all_links
                if re.search(r"/en(-[a-z]{2})?/|[?&]hl=en\b|/en$", u) and u not in allowed_en]
    en_quotes = [q for q in re.findall(r"「([^」]+)」", strip_decoration(body))
                 if len(re.findall(r"[A-Za-z]+", q)) >= 3 and not re.search(r"[ぁ-んァ-ヶ一-龠]", q)]
    allow_en = os.environ.get("ALLOW_EN_LINK", "")
    report(
        "英語のページへのリンク・英語の引用がない（日本語版へ・引用は日本語の説明に）",
        not (en_links or en_quotes) or bool(allow_en),
        f"英語リンク{en_links[:3]}／英語の引用{en_quotes[:3]}"
        + (f"／許可の理由：{allow_en}" if allow_en and (en_links or en_quotes) else ""),
    )

    # --- H2直下リード文の文数・字数 ---
    # 2026-08-12：字数の上限を追加。従来は「3文まで」しか見ておらず、
    # 7月〜の公開記事では中央値66字・最大204字まで膨らんでいた（5〜6月は44字）。
    print("\n--- H2直下リード文チェック（3文以内・100字以内） ---")
    for s in re.split(r"^## ", body, flags=re.M)[1:]:
        h2title, rest = s.split("\n", 1) if "\n" in s else (s, "")
        # 【ブロック】・箇条書き（・と 1. の番号付き）・H3・表・画像・CTA(＼)・コードの欄(```)のいずれかが出た時点でリード文とみなす
        # 2026-11-17：コードの欄を追加（no.85でプロンプトの型の中の行までリードとして数えていた）
        lead = re.split(r"\n(【|・|\d+\. |### |＼|\||!\[|```)", rest)[0].strip()
        # 内部リンクのアンカーテキスト内の「。」は文区切りではないため除外してからカウント
        lead_for_count = re.sub(r"\[[^\]]*\]", lambda m: m.group(0).replace("。", ""), lead)
        sentence_count = lead_for_count.count("。")
        lead_chars = len(
            re.sub(r"\s|<br>", "", strip_decoration(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", lead)))
        )
        reasons = []
        if sentence_count > T["h2_lead_sents_max"]:
            reasons.append(f"{T['h2_lead_sents_max']}文超")
        if lead_chars > T["h2_lead_chars_max"]:
            reasons.append("100字超")
        over = bool(reasons)
        print(
            f"[{'NG' if over else 'OK'}] {h2title[:30]} リード文{sentence_count}文/{lead_chars}字"
            + (f"（{'・'.join(reasons)}）" if over else "")
        )
        if over:
            failures += 1

    # --- H1直下リード文チェック（2026-08-12新設）---
    # それまでH1直下のリードは段落チェック・一文チェックのどちらの対象でもなく、
    # 完全な無検査領域だった（下の body_for_para_check が最初の ## 以降しか見ていないため）。
    # 実測は中央値191字・5文、最大409字。GEOルールで「冒頭でメインクエリに直接答える」と
    # 決めているのに、5文あると回答が埋もれる。3文・150字・1文目40字を上限とする。
    print("\n--- H1直下リード文チェック（3文以内・150字以内・1文目40字以内） ---")
    intro_m = re.search(r"^# .*?$(.*?)(?=^## )", body, re.M | re.S)
    intro_raw = intro_m.group(1) if intro_m else ""
    # 2026-12-01：リード直後の【インフォ】等のブロック（用語の説明・no.54が先例）はリードに数えない。
    # H2直下リードと同じく、【ブロック】が出た時点でリードは終わりとみなす（no.95で4文・212字と誤検知）
    intro_raw = re.split(r"\n【", intro_raw)[0]
    intro_lines = []
    for line in intro_raw.split("\n"):
        line = line.strip()
        if not line or line in BOILERPLATE_EXACT:
            continue
        if re.match(r"^(#|---|\||＼|!\[|\d+\. |\[お問い合わせ)", line):
            continue
        intro_lines.append(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", line))
    intro_plain = re.sub(r"\s|<br>", "", strip_decoration("".join(intro_lines)))
    intro_for_count = re.sub(r"\[[^\]]*\]", lambda m: m.group(0).replace("。", ""), intro_plain)
    intro_sents = intro_for_count.count("。")
    first_sent = ""
    for line in intro_lines:
        cand = re.split(r"(?<=。)", strip_decoration(re.sub(r"<br>", "", line)))[0].strip()
        if len(cand) >= 5:
            first_sent = cand
            break
    intro_reasons = []
    if not intro_plain:
        intro_reasons.append("リードがない（冒頭でメインクエリに直接答える）")
    else:
        if intro_sents > T["intro_sents_max"]:
            intro_reasons.append(f"{intro_sents}文（{T['intro_sents_max']}文超）")
        if len(intro_plain) > T["intro_chars_max"]:
            intro_reasons.append(f"{len(intro_plain)}字（150字超）")
        if len(first_sent) > T["intro_first_sent_max"]:
            intro_reasons.append(f"1文目{len(first_sent)}字（40字超）")
    if not report(
        "リードが3文・150字以内で、1文目が40字以内",
        not intro_reasons,
        "／".join(intro_reasons) if intro_reasons else f"{intro_sents}文/{len(intro_plain)}字/1文目{len(first_sent)}字",
    ):
        print(f"   1文目: {first_sent}")
        failures += 1

    # --- 1文目を打ち消しで始めない（2026-11-19新設・no.90）---
    # 「ライターの仕事が全部なくなるわけではありません。」のように1文目を打ち消しにすると、
    # 「全部なくなる」が世間の常識であるかのように読める＝読者が持っていない前提を作って否定している（決めつけ）。
    # ユーザーが何度も指摘（「また一行目で決めつけてます」）。言い方を工夫で直さず、肯定の文で答えを言う。
    print("\n--- 1文目を打ち消しで始めていないか（リード・説明文） ---")
    NEG_OPENING = re.compile(r"(わけでは|だけでは|必要は|わけじゃ)(ない|なく|ありません)|とは限(らない|らず|りません)|では(ない|ありません)。?$")
    desc_first = re.split(r"(?<=。)", desc or "")[0].strip()
    neg_hits = [(name, t) for name, t in (("リード1文目", first_sent), ("説明文1文目", desc_first)) if t and NEG_OPENING.search(t)]
    if not report(
        "リードと説明文の1文目が打ち消しの文ではない（読者が持っていない前提を否定して始めない）",
        not neg_hits,
        "／".join(f"{n}：{t}" for n, t in neg_hits) if neg_hits else "",
    ):
        print("   → 「〜わけではありません」「〜だけではありません」「〜とは限りません」で始めると、その前提が常識のように読める。答えを肯定の文で言う")
        failures += 1

    # --- 「何の◯◯か」が抜けた抽象名詞（2026-09-16新設）---
    # 「明確なライン」のように、な形容動詞＋抽象名詞だけで書くと何の線か伝わらない。
    # 目立つ場所（タイトル・説明文・リード1文目・見出し）だけを見る。公開65本ではヒット0件。
    print("\n--- 「何の◯◯か」が抜けた抽象名詞チェック（タイトル・説明文・リード1文目・見出し） ---")
    vague_targets = [("タイトル", title), ("説明文", desc), ("リード1文目", first_sent)]
    vague_targets += [("見出し", h) for h in re.findall(r"^#{2,3} .*$", body, re.M)]
    vague_hits = []
    for kind, text in vague_targets:
        plain = strip_decoration(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text or ""))
        for m in re.finditer(VAGUE_NOUN_RE, plain):
            vague_hits.append(f"{kind}「{plain[max(0, m.start() - 6):m.end() + 4]}」")
    if not report("「何の◯◯か」が抜けた抽象名詞がない", not vague_hits, "／".join(vague_hits)):
        print("   → 何の線・何の基準かを付ける（例：どこまで似たらパクリかの線）")
        failures += 1

    # --- 資料の紹介で終わっている行（2026-09-16追加）---
    # no.68のH2⑥で「OpenAIとCanvaは〜と書いている」のように、資料が何と言ったかだけで終わる行が並び、
    # 「それで自分は何を気にすればいいのか」が読み取れないと指摘された。NGにはしない（要確認）。
    print("\n--- 資料の紹介で終わっていないかチェック（要確認・NGにはしない） ---")
    source_only = []
    for line in body.split("\n"):
        text = strip_decoration(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", line)).strip()
        text = re.sub(r"<br>$", "", text).strip()
        if not text or text.startswith(("|", "#", "!")):
            continue
        if re.search(SOURCE_ONLY_RE, text.rstrip("。")):
            source_only.append(text[:48])
    if source_only:
        print(f"[要確認] 資料の紹介で終わる行が{len(source_only)}件（読み手に何が起きるかまで書く）")
        for t in source_only:
            print(f"   {t}")
    else:
        print("[OK] 資料の紹介で終わる行がない")

    # --- 制作の記録の日付が本文に残っていないか（2026-09-18追加・NG）---
    # 「2026-08-14：〜」のような作業メモの書き方は、読み手には意味が届かない（no.69）。
    iso_lines = []
    for line in body.split("\n"):
        text = re.sub(r"\]\([^)]*\)", "]", line)  # リンクのURL内の日付は対象外
        if re.search(ISO_DATE_RE, text):
            iso_lines.append(strip_decoration(text).strip()[:48])
    if not report("本文に制作の記録の日付（YYYY-MM-DD）がない", not iso_lines, iso_lines or ""):
        failures += 1

    # --- 段落の長さチェック（リード文だけでなく本文中の全段落が対象。2026-07-31〜）---
    # 従来のリード文チェックは「最初のブロック/箇条書きが出るまで」しか見ておらず、
    # 箇条書き・表・ブロックの後に続く地の文が野放しになっていた。文数だけでなく字数（4行=160字目安）も見る。
    print("\n--- 段落の長さチェック（4行=160字目安。箇条書き・ブロック後の地の文も対象） ---")
    # H1直下の導入リード文はGEO対応ルール（メインKW+直接回答を1文目に含む別基準）の対象のため除外する
    body_after_intro = re.split(r"^## ", body, maxsplit=1, flags=re.M)
    body_for_para_check = "## " + body_after_intro[1] if len(body_after_intro) > 1 else ""
    paragraphs = re.split(r"\n\s*\n", body_for_para_check)
    long_paras = []
    for p in paragraphs:
        p = p.strip()
        if not p or p in BOILERPLATE_EXACT:
            continue
        if re.match(r"^(#|---|\||＼|【|・|-|\d+\. |\[お問い合わせ)", p):
            continue
        plain = strip_decoration(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", p))
        plain = re.sub(r"<br>|\s", "", plain)
        if len(plain) > T["paragraph_max"]:
            long_paras.append((len(plain), p[:30] + "…"))
    if not report("4行(160字)を超える段落がない", not long_paras, f"{long_paras}"):
        failures += 1

    # --- 1段落に文を並べすぎていないか（2026-08-26追加）---
    # 一文60字・段落160字をすべて満たしていても、同じ形の文を並べると読みにくい。
    # no.62の初稿で「Aは〜でした。Bは〜です。Cは〜でした。」と3つの概念を地の文で並べ、
    # 115字・各文60字以内で全チェックを通過したまま「長い」と指摘された。
    # 4文以上の段落は、箇条書き・表に移すか文を削れないかを目視で見る。
    print("\n--- 1段落の文数チェック（3文まで・4文以上は要確認） ---")
    many_sent = []
    for para in paragraphs:
        para = para.strip()
        if not para or para in BOILERPLATE_EXACT:
            continue
        if re.match(r"^(#|---|\||＼|【|・|-|\d+\. |\[お問い合わせ)", para):
            continue
        plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", para)
        plain = re.sub(r"<br>|\s", "", plain)
        n = plain.count("。")
        if n >= 4:
            many_sent.append((n, plain[:28] + "…"))
    if many_sent:
        print(f"[要確認] 4文以上の段落が{len(many_sent)}件（箇条書き・表への移動か、削れる文がないか見る）")
        for n, t in many_sent:
            print(f"   {n}文: {t}")
    else:
        print("[OK] 4文以上の段落はない")

    # --- 文字だけの段落が続いていないか（2026-08-13追加）---
    # 1文が短くても、同じ大きさの段落が並び続けると「文字の壁」になる。
    # プロースの「H2内の段落が4つ以上になったらH3を1〜2個」を機械化したもの。
    # H3・表・箇条書き・ブロック・CTAはいずれも区切りとして数え、4連続までを許容する。
    # 公開53本の実測は中央値6連続（最大12）。no.57は言い直しを削って6→3連続になった。
    # 直し方は「視覚要素を足す」ではなく「冗長な段落を畳む・H3で切る」（原則2）。
    print("\n--- 文字だけの段落の連続チェック（4連続まで） ---")
    BREAKERS = ("|", "・", "【", "＼", "※", "![", "---", "[お問い合わせ", "```")
    runs_over = []
    for blk in re.split(r"^## ", body, flags=re.M)[1:]:
        h2title = blk.split("\n", 1)[0][:30]
        run = 0
        worst = 0
        for para in re.split(r"\n\s*\n", blk):
            para = para.strip()
            if not para or para in BOILERPLATE_EXACT:
                continue
            first = para.split("\n")[0]
            if first.startswith("#") or first.startswith(BREAKERS) or re.match(r"^\d+\. ", first):
                run = 0
                continue
            run += 1
            worst = max(worst, run)
        if worst >= T["plain_para_run_ng"]:
            runs_over.append((h2title, worst))
    if not report("文字だけの段落が5つ以上続くH2がない", not runs_over, f"{runs_over}"):
        print("   → 冗長な段落を畳むか、H3で切るか、比較情報なら表に寄せる")
        failures += 1

    # --- 一文の長さチェック（2026-08-05〜。2026-08-12に70字→60字）---
    # 段落チェック（160字）は通っても、1文が長いままだと読みにくい。
    # 旧70字は「当時の実測の上端」に合わせて置いたためブレーキとして機能していなかった
    # （70字超は記事あたり中央値1件）。一方で平均文長は29.0→33.0→36.5字、
    # 50字超の割合は8.7%→14.4%→21.5%（〜4月／5〜6月／7月〜）と伸び続けていた。
    # 上限は60字。50字超の割合は参考値として出す（サイト上位2本は2.1%・6.6%）。
    # ※長い文は「削る」のではなく「分ける」で直す（原則2：数値のために内容を削らない）
    print("\n--- 一文の長さチェック（60字上限） ---")
    # 2026-09-03：`![alt](url)` の画像行は読者が読む文ではないので、先に落とす。
    # （リンクの `[text](url)` はテキストを残すが、画像はaltごと対象外にする）
    sent_src = strip_decoration(
        re.sub(
            r"\[([^\]]*)\]\([^)]*\)",
            r"\1",
            re.sub(r"^!\[[^\]]*\]\([^)]*\)$", "", body_for_para_check, flags=re.M),
        )
    )
    long_sents = []
    all_sents = []
    # 2026-12-02（no.97）：【バッド】【グッド】で「直す前と後」として、公開済みの別の記事の文を
    # 一字一句そのまま引いたときは、元の記事の文なので60字を数えない（引用を縮めると事実が変わる）。
    # 対象は、その文が articles/ の別の記事に、装飾を外した形でそのまま入っている場合だけ。
    quote_corpus = None
    def is_site_quote(sent):
        nonlocal quote_corpus
        if quote_corpus is None:
            parts = []
            for other in Path(path).resolve().parent.glob("*.md"):
                if other.resolve() == Path(path).resolve():
                    continue
                t = strip_decoration(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", other.read_text(encoding="utf-8")))
                parts.append(re.sub(r"<br>", "", t))
            quote_corpus = "\n".join(parts)
        return sent in quote_corpus
    in_quote_block = False
    for line in sent_src.split("\n"):
        line = line.strip()
        if not line or line in BOILERPLATE_EXACT:
            in_quote_block = False
            continue
        if re.match(r"^【(バッド|グッド)】", line):
            in_quote_block = True
            continue
        if re.match(r"^(#|---|\||＼|\[お問い合わせ)", line):
            continue
        for sent in re.split(r"(?<=。)", re.sub(r"<br>", "", line)):
            sent = sent.strip()
            if len(sent) < 5:
                continue
            all_sents.append(len(sent))
            if len(sent) > T["sentence_max"] and not (in_quote_block and is_site_quote(sent)):
                long_sents.append((len(sent), sent[:40] + "…"))
    if not report("60字を超える一文がない", not long_sents, f"{len(long_sents)}件"):
        for n, s in long_sents:
            print(f"   {n}字: {s}")
        failures += 1
    if all_sents:
        over50 = sum(1 for n in all_sents if n > 50)
        ratio = over50 / len(all_sents) * 100
        hint = "（サイト上位2本は2.1%・6.6%。15%を超えたら詰まって読みにくい）" if ratio > 15 else ""
        print(
            f"[INFO] 全{len(all_sents)}文／平均{sum(all_sents) / len(all_sents):.1f}字／"
            f"50字超{over50}件（{ratio:.1f}%）{hint}"
        )

    # --- 重複チェック（feedback_no_repetition.mdより統合） ---
    print("\n--- 重複チェック ---")
    # 画像行のaltとキャプションは、本文と同じ画面名を指すので「」が重なる。除外する。
    body_no_img = re.sub(r"^!\[[^\]]*\]\([^)]*\)$", "", body, flags=re.M)
    quotes = re.findall(r"「[^」]{2,20}」", body_no_img)
    # 2026-09-28：画面の表記（モード名・ボタン名など）は毎回「」で囲むのが正しい書き方なので数えない。
    # 記事のfrontmatterに `ui_labels: 自動,手動,…` と書いた語だけを除く（no.71でモード名を囲むとNGになった誤検知）
    ui_labels = {f"「{w.strip()}」" for w in fm_value(frontmatter, "ui_labels").split(",") if w.strip()}
    dup_quotes = {k: v for k, v in Counter(quotes).items() if v > 1 and k not in ui_labels}
    if not report("同じ引用フレーズの使い回しがない", not dup_quotes, f"{dup_quotes}"):
        failures += 1  # 2026-09-03修正：[NG]を表示しながら件数に加算していなかった

    chunks = []
    # 2026-12-02（no.97）：【バッド】の直後と【グッド】の直後に並べた「直す前と後」の文の組は、
    # 最小限の直しを見せるので似ていて当然。この組だけは類似度の対象から外す（ほかの組み合わせは見る）。
    # ブロックの中の文（複数行・1行に複数の文でも）をすべて組にする。
    bad_good_pairs = set()
    bad_sents = []
    block_kind = None
    def block_sents(l):
        return [x.strip() for x in re.split(r"(?<=。)", l) if x.strip()]
    for line in body.split("\n"):
        line = line.strip()
        m_block = re.match(r"^【(バッド|グッド)】", line)
        if m_block:
            if m_block.group(1) == "バッド":
                bad_sents = []
            block_kind = m_block.group(1)
            continue
        if not line:
            block_kind = None
            continue
        if block_kind == "バッド":
            bad_sents.extend(block_sents(line))
        elif block_kind == "グッド":
            for g in block_sents(line):
                for b in bad_sents:
                    bad_good_pairs.add((b, g))
        if not line or line.startswith(("#", "---", "＼", "[", "【")):
            continue
        # 2026-09-04：画像行（![alt](url "caption")）は読者が読む文ではない。
        # altとキャプションは同じ画面を指すので語が重なるのが正常。対象外にする。
        if line.startswith("!["):
            continue
        if line in BOILERPLATE_EXACT:
            continue
        if re.match(r"^\|[-:| ]+\|$", line):  # 表の区切り行
            continue
        if re.match(r"^・?\[.*\]\(https?://[^)]+\)\s*$", line):  # リンクのみの行（関連記事リスト等）は構造上似るため除外
            continue
        # 2026-08-06：表のセルは構造化データであり、同じ製品名・項目名が複数の表に出るのは正常。
        # 旧実装はセルを「|」を外して取り出していたため、後段の「表の行同士は除外」条件が一度も
        # 効かず、ヘッダーの製品名同士が完全一致NGとして毎回上がっていた。このチェックの目的は
        # 地の文の言い回しの使い回し検出なので、表の行そのものを対象外にする。
        if line.startswith("|"):
            continue
        # 2026-09-03：箇条書きの項目は「並列に並べるもの」であり、構文が似るのは正常。
        # 地の文の言い回しの使い回しを検出するのがこのチェックの目的なので、`・`で始まる行は
        # 対象外にする（`**・…**` のように強調が付いた形も同じ）。
        if re.match(r"^(\*\*)?・", line):
            continue
        for sent in re.split(r"(?<=。)", line):
            sent = sent.strip()
            if sent and sent not in BOILERPLATE_EXACT:
                chunks.append(sent)
    def link_href(s):
        m = re.search(r"\((https?://[^)]+)\)", s)
        return m.group(1) if m else None

    similar = [
        (round(difflib.SequenceMatcher(None, a, b).ratio(), 2), a, b)
        for a, b in itertools.combinations(chunks, 2)
        if len(a) >= 12 and len(b) >= 12
        and difflib.SequenceMatcher(None, a, b).ratio() >= T["similarity_threshold"]
        and not (link_href(a) and link_href(a) == link_href(b))  # 同じ内部リンクの本文/関連記事欄への重複掲載は仕様上OK
        and not (link_href(a) and link_href(b))  # 内部リンク導入文同士は「〜は「記事名」で〜」の型が似るため除外
        and (a, b) not in bad_good_pairs and (b, a) not in bad_good_pairs  # 直す前と後の組（上の2026-12-02）
        and not (
            a.lstrip().startswith("・") and b.lstrip().startswith("・")
            and difflib.SequenceMatcher(None, a, b).ratio() < 0.99
        )  # 箇条書き同士は型が揃うのが自然（チェックリスト等）。完全一致のみ検出する
    ]
    # 2026-08-05：閾値0.4は表の並列や導入文の型まで拾い、毎回20件超のNGが出て
    # 「目視で判断」の名のもとに読み流される状態だった。実害のある重複だけを
    # 検出するよう0.6へ引き上げ、表の行同士と内部リンク導入文同士を除外する。
    # 完全一致（1.0）は文言の使い回しなので、閾値に関わらず必ず検出される。
    if similar:
        exact = [x for x in similar if x[0] >= 0.99]
        print(f"[NG] 類似度0.6以上の文ペアが{len(similar)}件（うち完全一致{len(exact)}件）")
        print("     → 完全一致は必ず修正する。0.6〜0.99は片方の表現を変えるか、内容の重複ならセクションごと見直す")
        for ratio, a, b in similar:
            mark = "★完全一致" if ratio >= 0.99 else "        "
            print(f"   {mark} {ratio}: {a[:38]} / {b[:38]}")
        failures += 1
    else:
        print("[OK] 文単位の類似度チェックで重複なし")
    # 2026-08-13：このチェックは文字列の類似度しか見ておらず、言い換えられた同義文は素通りする。
    # no.57でリード1文目と1章1文目が同じ定義を別の言い回しで書いていたが検出できなかった。
    print("   ⚠️ このチェックは言い換えを検出できない。下の目視チェックで意味の重複を必ず確認する")

    # --- 文字数（2026-08-05〜 INFO表示からNG判定へ変更）---
    # ※かつて4,000字を上限NGにしていたが、それが「NG 0件にするために内容を削る」
    #   という原則2違反を誘発したため2026-08-06に撤廃した。
    # 2026-08-06：文字数をNG判定にしていたため「NG 0件にするために内容を削る」
    # という原則2違反を誘発していた。適正な分量は記事とKWによって異なるので
    # 上限は設けず、参考値の表示のみにする（判断は人が行う）。
    print("\n--- 文字数（参考値・NG判定はしない） ---")
    # 2026-09-04：画像のalt（読者は読まない）を字数に含めない。
    # キャプションは読者が読むので、画像行からキャプションだけ残して数える。
    body_for_count = re.sub(
        r'^!\[[^\]]*\]\([^)\s]+(?:\s+"([^"]*)")?\)$',
        lambda m: m.group(1) or "",
        body,
        flags=re.M,
    )
    char_count = len(re.sub(r"\s", "", body_for_count))
    n_img = len(re.findall(r"^!\[", body, flags=re.M))
    note = f"／画像{n_img}枚（altは字数に含めない）" if n_img else ""
    print(f"[INFO] 本文 {char_count}字（公開記事の中央値は約3,500字）{note}")
    print("   → 冗長なら削る。ただし数値を理由に内容を削らない（原則2）")

    # --- 前の版より膨らんでいないか（2026-10-13新設・no.74） ---
    # 総量の上限は設けない（2026-09-03の決定どおり）。止めるのは「直すたびに膨らむ」ことだけ。
    # no.74で、レビューの指摘を毎回「1文足す」で直し、本文が倍になった（ユーザー「2重にひどい」）。
    # 指摘は書き換えか削るで直す。足すなら同じ量をどこかで削る。
    # 増やすのが正しいとき（ユーザーが足すよう頼んだ等）だけ、環境変数 ALLOW_GROWTH="理由" を付けて実行する。
    vis = visible_chars(body)
    prev = previous_committed_body(path)
    print(f"[INFO] 見える本文 {vis}字（URL・記法を除いた、読者が読む量）")
    if prev is not None:
        prev_vis = visible_chars(mask_code_blocks(prev))
        grew = vis > prev_vis
        allow = os.environ.get("ALLOW_GROWTH", "").strip()
        detail = f"前の版（HEAD）{prev_vis}字 → 今 {vis}字（{vis - prev_vis:+d}字）"
        if grew and allow:
            print(f"[OK] 前の版より見える本文が増えた — {detail}／許可の理由：{allow}")
        elif not report("前の版より見える本文が増えていない（直すたびに膨らませない）", not grew,
                        detail + ("／指摘は書き換えか削るで直す。増やすのが正しいときだけ ALLOW_GROWTH=\"理由\" を付けて再実行" if grew else "")):
            failures += 1

    print(f"\n=== 結果: NG {failures}件 ===")
    print("\n--- 👁 判断チェック（このスクリプトでは検出不可・目視で毎回確認） ---")
    for item in [
        "事実以外を書いていないか（実体験のないことを「試みた」と書いていないか）",
        "AIと人が対等な目線か（「AIはこういうもの」という断定がないか）",
        "一般論と自社サービスの説明を混同していないか",
        "断定を避ける表現・本音を出す表現が自然に入っているか",
        "軽い自虐が1〜2箇所程度か（多すぎ・なさすぎでないか）",
        "ネガティブな内容の後に前を向く一文があるか",
        "体験談セクションが記事全体の3割を超えていないか",
        "内部リンクが前回記事の振り返り文の中に自然に埋め込まれているか",
        "文字だけで長く続くセクションに図解画像候補の提案余地がないか",
        "【意味の重複】同じ内容を別の言い回しで2回書いていないか（類似度チェックは言い換えを検出できない）",
        "  └ 特に見る4箇所：①リード↔1章の定義 ②【ポイント】ブロック↔同じセクションの地の文",
        "  └ ③まとめ↔本文の再掲 ④H2見出し↔その直下のリード文（見出しの言い直しになっていないか）",
    ]:
        print(f"  - {item}")

    return failures


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("使い方: python3 operations/article-self-check.py articles/[slug].md")
        sys.exit(1)
    n = main(sys.argv[1])
    sys.exit(1 if n else 0)

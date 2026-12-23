#!/usr/bin/env python3
"""X投稿の合否を「本人の基準の3問」で出す（2026-12-17新設・本人承認「3問に置き換える」）。

旧来の盲検（x-review-pack.py → x-review-judge.py）は「通じるか」しか見ておらず、
合格した投稿が本人には「薄い・AIに聞けば分かる・フォローしたいと思えない」で外れ続けた
（12/7 NAOSHITA-01・12/17 KIKIKAESHI-01）。投稿の合否はこの3問で決める。

  問1 AIに聞いたら同じ答えが出るか          → 出るなら×（捨てる）
  問2 本人の記録にしかない線引き（いつ効く・効かない・なぜ）が入っているか → 無ければ×
  問3 AIを使っている人が読んで、この人をフォローしたいと思えるか → 思えなければ×
  対処 同じことが起きた読者が、次に何をすればいいかが具体的に書いてあるか → 無ければ×（2026-12-24 本人の指示）

使い方:
  python3 operations/x-three-q.py pack 候補1.txt [候補2.txt ...] [--run 名前]
      → operations/x-review-runs/<日付>/<run>/ に prompt-1〜3.md と key.json を作る
        prompt-N.md の中身だけを別々の Agent（general-purpose・並列）に渡し、
        返ってきたJSONを result-1.json〜result-3.json に保存する
  python3 operations/x-three-q.py judge operations/x-review-runs/<日付>/<run>
      → 合否を出す。合格した本文は q3-pass-<ハッシュ>.txt に保存（x-gate.py がこれを見る）

合格の条件（読者役3人）:
  問1：「AIの答えと同じ」と答えた人が0人（1人でも同じと言えば×・ここがいちばん大事なので厳しく）
  問2：線引きがあり、しかも本人が何度もやって得たものと読めた人が2人以上
  問3：**2026-12-21〜本人が判定する（本人承認「本人の判定に替える」）**。読者役の答え（フォロー◯/3と理由）は
        参考として表示するだけで、合否には使わない。経緯：12/16〜12/21の6日で3問の合格は1本だけ。
        落ち方が「手当てなし→問3×」「手当てを書く→問1×」に固まり、同じ中身が12/17合格・12/21不合格とぶれた
  → スクリプトの合格（問1・問2）＝「本人に問3を見てもらう候補」。本人が「フォローしたいと思える」と言ったものだけ出す
  対処：「読んだだけで、何をすればいいか分かる」と答えた人が2人以上（2026-12-24追加）。
        本人「いつもいってますが、で？ってなります。何をどうしていいのかがないとただの報告で終わります」。
        12/1・12/22にも同じ指摘。読者役が「真似できることが残らない」と3人とも言っていたのに、CCは注意点に書いただけで出した
CCが点数やコメントを読んで合否を変えない。
"""
import importlib.util
import json
import re
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RUNS = HERE / "x-review-runs"


def _pack():
    spec = importlib.util.spec_from_file_location("x_review_pack", HERE / "x-review-pack.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# 読者＝AIを使っている・使ったことがある人（2026-12-11 本人の定義）
PERSONAS = [
    "日本の会社員です。ChatGPTを仕事でほぼ毎日使っていて、分からないことはまずAIに聞きます。",
    "個人事業主で、ブログやSNSの更新にChatGPTやClaudeを使っています。AIの使い方の情報はAIやYouTubeで済ませることが多いです。",
    "中小企業のWeb担当です。社内のブログやSNSをAIで回せないか試しています。AIの基本的な使い方はもう知っています。",
]

PROMPT = """あなたは次の人物です：{persona}
Xのタイムラインで、知らないアカウントの投稿を読んでいます。
（ツールやファイルは使わず、あなたの知識と読んだ印象だけで答えてください）

下の{labels}を1本ずつ読み、次の3問と「対処」に答えてください。甘くしないでください。あなたは分からないことがあればまずAIに聞く人です。

問1 AIに聞いたら同じ答えが出るか
  - q1.question：この投稿が答えている問い・困りごとを1文で
  - q1.ai_answer：その問いをChatGPTやClaudeにそのまま聞いたら返ってきそうな答えを、投稿を思い出さずに3〜5行で
  - q1.same：投稿の言いたいこと（やり方・結論）が、その答えにほぼ含まれるか（true/false）
  - q1.only_here：AIの答えには出てこない、この投稿にしかない中身（無ければ空文字）

問2 線引きがあるか
  - q2.line：「いつ効く・いつ効かない・なぜそうなるか・やってみて分かった条件」に当たる文を、投稿からそのまま抜き出す（無ければ空文字）
  - q2.has：その線引きが入っているか（true/false）
  - q2.from_experience：その線引きが、書き手が実際に何度もやって得たものと読めるか（true/false）。一般論・誰でも言えることなら false

問3 フォローしたいか
  - q3.follow：この1本を読んで、この人をフォローしたいと思うか（true/false）
  - q3.reason：理由を1文で

対処 読んだ人が次に何をすればいいか
  - q4.action：あなたに同じ困りごとが起きたら、この投稿を読んで何をするか。投稿に書いてあることだけで1文で（書いてなければ空文字。あなたの知識で補わない）
  - q4.has：頼み方・設定・手順などが、そのまま真似できる具体さで書いてあるか（true/false）。書き手が自分でやったことの報告だけで、読者がどうすればいいか分からなければ false

**回答はJSONだけを1つ返してください。前後に文章を書かないでください。**形：
{{"posts": {{"A": {{"q1": {{"question": "", "ai_answer": "", "same": false, "only_here": ""}}, "q2": {{"line": "", "has": true, "from_experience": true}}, "q3": {{"follow": true, "reason": ""}}, "q4": {{"action": "", "has": true}}}}, ...}}}}

{body}
"""


def cmd_pack(args):
    pack = _pack()
    run = None
    if "--run" in args:
        i = args.index("--run")
        run = args[i + 1]
        del args[i:i + 2]
    if not 1 <= len(args) <= 4:
        sys.exit("候補は1〜4本（ファイルパス）を渡してください")
    items = []
    for p in args:
        t, q = pack.split_quote(Path(p).read_text(encoding="utf-8"))
        items.append({"id": Path(p).stem, "text": t, "quote": q, "hash": pack.text_hash(t)})
    labels = [chr(ord("A") + i) for i in range(len(items))]
    for lab, it in zip(labels, items):
        it["label"] = lab

    day = RUNS / date.today().isoformat()
    if not run:
        run = f"q3run{len(list(day.glob('q3run*'))) + 1 if day.exists() else 1}"
    d = day / run
    d.mkdir(parents=True, exist_ok=True)

    def show(it):
        s = f"【{it['label']}】\n{it['text']}"
        if it.get("quote"):
            s += "\n\n（この投稿は次の投稿を引用している）\n> " + it["quote"].replace("\n", "\n> ")
        return s

    body = "\n\n".join(show(it) for it in items)
    lab = labels[0] if len(labels) == 1 else f"{labels[0]}〜{labels[-1]}"
    for n, persona in enumerate(PERSONAS, 1):
        (d / f"prompt-{n}.md").write_text(PROMPT.format(persona=persona, labels=lab, body=body), encoding="utf-8")
    (d / "key.json").write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"出力先: {d.relative_to(ROOT)}")
    for it in items:
        print(f"  {it['label']} = {it['id']}")
    print("次: prompt-1〜3.md をそれぞれ別のAgent（general-purpose・並列）に渡し、")
    print(f"    返ってきたJSONを result-1.json〜result-3.json に保存 → python3 operations/x-three-q.py judge {d.relative_to(ROOT)}")


def load_result(p):
    raw = p.read_text(encoding="utf-8")
    m = re.search(r"\{.*\}", raw, re.S)
    if not m:
        sys.exit(f"{p.name}: JSONが見つかりません")
    return json.loads(m.group(0))


def cmd_judge(args):
    if len(args) != 1:
        sys.exit(__doc__)
    d = Path(args[0])
    key = json.loads((d / "key.json").read_text(encoding="utf-8"))
    results = [load_result(p) for p in sorted(d.glob("result-*.json"))]
    if len(results) < 3:
        sys.exit(f"読者役の返答が{len(results)}件しかありません（3件必要）")
    rows, passed = [], []
    for it in key:
        ps = [r["posts"][it["label"]] for r in results]
        same = sum(1 for p in ps if p["q1"].get("same"))
        line_ok = sum(1 for p in ps if p["q2"].get("has") and p["q2"].get("from_experience"))
        follow = sum(1 for p in ps if p["q3"].get("follow"))
        q1, q2, q3 = same == 0, line_ok >= 2, follow >= 2
        row = dict(it, q1=q1, q2=q2, q3=q3, same=same, line_ok=line_ok, follow=follow,
                   ai_answers=[p["q1"].get("ai_answer", "") for p in ps],
                   only_here=[p["q1"].get("only_here", "") for p in ps],
                   lines=[p["q2"].get("line", "") for p in ps],
                   reasons=[p["q3"].get("reason", "") for p in ps])
        # 対処（2026-12-24〜）：q4 が無い古い結果は不合格にする（かけ直す）
        act = sum(1 for p in ps if (p.get("q4") or {}).get("has") and (p.get("q4") or {}).get("action"))
        q4 = act >= 2
        row.update(q4=q4, act=act, actions=[(p.get("q4") or {}).get("action", "") for p in ps])
        row["pass"] = q1 and q2 and q4  # 2026-12-21〜問3は本人が判定（読者役の答えは参考）
        rows.append(row)
        mark = lambda b: "○" if b else "×"
        print(f"{it['id']}  問1{mark(q1)}（AIと同じ{same}/3）  問2{mark(q2)}（線引きあり{line_ok}/3）"
              f"  対処{mark(q4)}（何をすればいいか分かる{act}/3）"
              f"  問3は本人（参考：フォロー{follow}/3）  → {'✅合格（問3は本人が判定）' if row['pass'] else '❌不合格'}  hash={it['hash']}")
        if not q1:
            for a in row["ai_answers"]:
                if a:
                    print(f"    AIの答え：{a.replace(chr(10), ' ')[:160]}")
                    break
        if not q3:
            for r in row["reasons"]:
                if r:
                    print(f"    （参考）読者役がフォローしない理由：{r}")
        if row["pass"]:
            (d / f"q3-pass-{it['hash']}.txt").write_text(it["text"] + "\n", encoding="utf-8")
            passed.append(row)
    (d / "judge.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print()
    if passed:
        print(f"判定: [合格・問3は本人] {'・'.join(r['id'] for r in passed)}  次：python3 operations/x-gate.py 本文ファイル --model <ID か 記録>")
        print("      出力では問3の判定を本人に頼む（読者役のフォロー◯/3と理由を1行添える）。本人が「フォローしたいと思えない」なら出さない")
    else:
        print("判定: [不合格] 問1・問2・対処の合格0本。言い回しの手直しで通そうとしない。題材を選び直すか、今日は「出せる案なし」と書く。")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("pack", "judge"):
        sys.exit(__doc__)
    (cmd_pack if sys.argv[1] == "pack" else cmd_judge)(sys.argv[2:])


if __name__ == "__main__":
    main()

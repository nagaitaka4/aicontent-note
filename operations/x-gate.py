#!/usr/bin/env python3
"""X投稿を「出してよいか」を1回で判定する最終ゲート（2026-09-25新設）。

使い方:
  python3 operations/x-gate.py 本文.txt --model <型ID> [--overlap "続き物として出す理由"]
  python3 operations/x-gate.py 本文.txt --reply   # リプライ（別エージェントのリプライレビュー合格を求める）

見るもの（全部 [OK] で「出してよい」）:
  1. 重み：280以下かつ残り5以上（x-count.py の数え方）
  2. 1行目の型：x-hook.py のA（報告型の語尾でない）
  3. 構成：x-hook.py のB（一人称が最後のブロックだけ＝ニュース紹介型でない）
  4. 文脈漏れ：x-hook.py のC（「昨日の」など前を知らないと通じない言い回しがない）
  5. 3問（2026-12-17〜・旧：盲検）：この本文と一字一句同じものが、今日か昨日の x-three-q.py judge で合格している（2026-12-21〜合格＝問1・問2。問3は本人が判定）
     （問1 AIに聞いたら同じ答えが出ない／問2 本人の記録にしかない線引きがある／問3 フォローしたいと思える）
     → レビューのあとで1文字でも直したら、ここで落ちる（2026-09-25：最後の2語修正が未レビューのまま出た）
  6. 型（2026-09-30新設）：--model の型IDが knowledge/x/model-posts.md の型一覧にある（本人の記録から書いたなら --model 記録・2026-12-17〜）
     → 伸びた実物のどの型を真似たかが言えない候補は出さない
  10. 見送り（2026-10-19新設）：queue.md で見送り・不採用の下書きと同じ材料なら止める（--overlap でも通らない）。
  7. カニバリ（2026-09-30新設）：x-cannibal.py で直近14日の投稿・キューと重なっていない。
     重なる場合は --overlap に「続き物として出す理由」を書けば通す（出力にその1行を載せる）
  8. 文体（2026-10-11新設）：丁寧体（です・ます）の文末が投稿は2つ以上・リプライは1つ以上ある
     → 2026-10-11：型T-ぼやきの元投稿の口調に引っぱられ、常体だけの投稿（PROJ-02）が7項目を全部通った。
       盲検の読者役は初見なので「このアカウントの声と違う」を判定できない。8/21以降の投稿は全部2つ以上（posts-stock.mdで実測）

  11. 書き出し（2026-11-11新設）：1行目の先頭6文字が、直近5投稿のどれかの1行目と同じなら止める
     → 2026-11-11：前日の`FABLE52-04`と同じ「非エンジニアの私」で始まる候補を出し、ユーザーに指摘された
  12. 怠慢（2026-11-11新設）：「サボる・怠惰・ラクする」などを書いていたら止める
     → 2026-11-11：写す元（究極目標は怠惰）をそのまま置き換えた`SABORI80-リ`に「メディアの信用に関わる」
  13. 手の内（2026-11-18新設・投稿もリプライも）：「投稿案」「リプライ先」「朝ブリーフ」「Xの下書き」「XをClaudeに」など、
      X運用でAIが投稿・リプライの案を出している仕組みを書いていたら止める
     → 2026-11-18：朝ブリーフの`BRIEF-01`（毎朝6時半にClaudeがXの投稿案とリプライ先を出す）に
       「手の内を明かさない。ポストが全部AIで作ったものと思われる。実際は毎日8割以上を自分の言葉に直している」

  14. リプライの型（2026-11-25新設・リプライのみ）：本文80字超／3文以上／書き出しが「」の引用・定型の共感／
      「ブログ・記事」と「Claude Code」の両方、のどれかで止める。問いで終わっているかは参考表示（問いは必須ではない・11/27〜）
     → 2026-11-25：11月のリプライが毎回「「相手の言葉」、私もです→ブログでClaude Code→締め」の3文で、
       ユーザーに「AI臭い。AIの自動返信と気づかれてる気がする」。11/13以降のビューは2〜160

  15. 温度（2026-12-17新設・投稿もリプライも）：「笑」・堅い言い回しで止める。2026-12-22〜「〜ですよね」系は投稿1個まで・リプライ0個、1行目の「〜って思っちゃいますよね」も止める（「目印2個以上」の条件は廃止）

x-firstline.py（1行目の固有名詞）は[要目視]を返すだけなので、ここでは参考表示にとどめる。
"""
import importlib.util
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "x-review-runs"
MARGIN = 5


def polite_endings(text):
    """文末ごとに分け、丁寧体（です・ます系）で終わる文末を返す。体言止め・カギカッコは数えない。"""
    import re
    pat = re.compile(r"(です|ます|でした|ました|ません|でしょう|ください)(ね|よね|よ|か|が|けど|けれど|し|から|ので)?$")
    out = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("http"):
            continue
        for sent in re.split(r"[。！？!?]+", line):
            sent = re.sub(r"[\U0001F000-\U0001FFFF\u2600-\u27BF＞＜>< ]+", "", sent)
            sent = re.sub(r"[\s…・、）)」』\"'〜ー]+$", "", sent).strip()
            if len(sent) >= 4 and pat.search(sent):
                out.append(sent)
    return out


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), HERE / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    argv = sys.argv[1:]
    def opt(name):
        if name in argv:
            i = argv.index(name)
            v = argv[i + 1] if i + 1 < len(argv) else ""
            del argv[i:i + 2]
            return v
        return None
    model = opt("--model")
    overlap = opt("--overlap")
    reply = "--reply" in argv
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    count, hook, first, pack = load("x-count"), load("x-hook"), load("x-firstline"), load("x-review-pack")
    text = pack.norm(Path(args[0]).read_text(encoding="utf-8"))
    ng = []

    w = count.weight(text)
    rest = count.MAX_WEIGHT - w
    ok = rest >= MARGIN
    print(f"1 重み   : {w}/{count.MAX_WEIGHT}（残り{rest}） {'[OK]' if ok else '[NG] 残り5未満'}")
    if not ok:
        ng.append("重み")

    if not reply:
        _, tail, signals, has_num = hook.check_first_line(text)
        a_ng = bool(tail and not signals and not has_num)
        print(f"2 1行目  : {'[NG] 報告型の語尾「' + tail + '」' if a_ng else '[OK]'}")
        if a_ng:
            ng.append("1行目")

        _, shape = hook.check_shape(text)
        b_ng = shape in ("last", "reader")
        print(f"3 構成   : {'[NG] 自分の話が最後だけ（ニュース紹介型）' if b_ng else '[OK]'}")
        if b_ng:
            ng.append("構成")

    import re
    leaks = sorted({m.group(0) for p in hook.CONTEXT_LEAK for m in re.finditer(p, text)})
    print(f"4 文脈漏れ: {'[NG] ' + '・'.join(leaks) if leaks else '[OK]'}")
    if leaks:
        ng.append("文脈漏れ")

    h = pack.text_hash(text)
    days = [date.today(), date.today() - timedelta(days=1)]
    # 2026-12-17：投稿の合否は x-three-q.py（本人の基準の3問）。旧盲検の pass- では通さない
    prefix = "reply-pass" if reply else "q3-pass"
    hits = [p for d in days for p in (RUNS / d.isoformat()).glob(f"*/{prefix}-{h}.txt")]
    label = "リプライレビュー" if reply else "3問"
    print(f"5 {label}: {'[OK] ' + str(hits[0].relative_to(HERE.parent)) if hits else '[NG] この本文は' + label + 'に合格していない（hash=' + h + '）'}")
    if not hits:
        ng.append(label)
    if not reply:
        lib = (HERE.parent / "knowledge" / "x" / "model-posts.md").read_text(encoding="utf-8")
        # 2026-12-17：本人の記録から書いた投稿は --model 記録 で通す（写す元は必須にしない）
        ok_model = model == "記録" or (bool(model) and f"| {model} |" in lib)
        print(f"6 型     : {'[OK] ' + model if ok_model else '[NG] --model の型IDが model-posts.md の型一覧にない（' + str(model) + '）。本人の記録から書いたなら --model 記録'}")
        if not ok_model:
            ng.append("型")
        import subprocess
        cp = subprocess.run([sys.executable, str(HERE / "x-cannibal.py"), args[0]], capture_output=True, text=True)
        over = "[要確認]" in cp.stdout
        lines = [l.strip() for l in cp.stdout.splitlines() if l.startswith("  ")]
        if over and overlap:
            print(f"7 カニバリ: [OK] 重なりあり・続き物として出す：{overlap}")
            for l in lines:
                print(f"           {l}")
        elif over:
            print("7 カニバリ: [NG] 直近の投稿・キューと重なる（--overlap に理由を書くか、題材・数字を替える）")
            for l in lines:
                print(f"           {l}")
            ng.append("カニバリ")
        else:
            print("7 カニバリ: [OK] 重なりなし")
        dp = subprocess.run([sys.executable, str(HERE / "x-cannibal.py"), args[0], "--declined"], capture_output=True, text=True)
        if "[見送り]" in dp.stdout:
            print("10 見送り: [NG] 一度見送った下書きと同じ材料（--overlap では通らない・2026-10-19 ユーザー指示）")
            for l in [l.strip() for l in dp.stdout.splitlines() if l.startswith("  ")]:
                print(f"           {l}")
            ng.append("見送り")
        else:
            print("10 見送り: [OK]")
        cm = load("x-cannibal")
        head = text.strip().splitlines()[0].strip()[:6]
        same = [pid for pid, body in cm.recent_posts(14)[:5]
                if body.strip() != text.strip() and body.strip().splitlines()[0].strip()[:6] == head]
        print(f"11 書き出し: {'[NG] 直近5投稿と同じ入り「' + head + '」（' + '・'.join(same) + '）' if same else '[OK]'}")
        if same:
            ng.append("書き出し")
        # 2026-12-22：AIのセリフとして「」の中に出る「怠慢・怠惰」は本人の手抜きの話ではないので数えない（本人の指定）
        lazy_text = re.sub(r"「[^」]*」", lambda m: re.sub(r"怠慢|怠惰", "", m.group(0)), text)
        lazy = re.findall(r"サボ|怠惰|怠け|怠慢|手抜き|手を抜|ラクす|ラクし|楽す|楽し?たい", lazy_text)
        print(f"12 怠慢   : {'[NG] 「' + '・'.join(lazy) + '」＝怠けている印象・メディアの信用に関わる（2026-11-11 ユーザー指示）' if lazy else '[OK]'}")
        if lazy:
            ng.append("怠慢")
        _, nouns, _ = first.check(text)
        print(f"  参考   : 1行目の固有名詞 {'・'.join(nouns) if nouns else 'なし（1行目だけで何の話か分かるか目で見る）'}")

    hand = re.findall(r"投稿案|ポスト案|リプライ先|リプライ案|返信先|朝ブリーフ|(?:投稿|ポスト|リプライ|返信)の?下書き"
                      r"|(?:Xの?|ポストを|投稿を|リプライを|返信を)(?:Claude|ChatGPT|AI)(?:に|が)", text)
    print(f"13 手の内: {'[NG] 「' + '・'.join(hand) + '」＝X運用の仕組み（AIが投稿・リプライの案を出している）を明かしている。投稿が全部AI製に見える（2026-11-18 ユーザー指示）' if hand else '[OK]'}")
    if hand:
        ng.append("手の内")

    if reply:
        # 14 リプライの型（2026-11-25新設・ユーザー指摘「リプライ、なんかAI臭い。AIの自動返信と気づかれてる気がする」）
        body = "".join(l.strip() for l in text.splitlines() if l.strip() and not l.strip().startswith("http"))
        sents = [x for x in re.split(r"[。！？!?]+", body) if len(x.strip()) >= 2]
        why = []
        if len(body) > 80:
            why.append(f"本文{len(body)}字（80字まで）")
        if len(sents) >= 3:
            why.append(f"文が{len(sents)}つ（2文まで）")
        if body.startswith(("「", "『")):
            why.append("書き出しが相手の言葉の「」引用")
        if re.search(r"^.{0,15}(まさに私|私もです|私も同じ|わかります|分かります)", body):
            why.append("書き出しが定型の共感")
        if re.search(r"ブログ|記事", body) and re.search(r"Claude ?Code", body):
            why.append("「ブログ・記事」と「Claude Code」の自分の紹介が両方")
        print(f"14 リプライの型: {'[NG] ' + '・'.join(why) + '＝同じ型の自動返信に見える（rules/x-post-flow.md「リプライの書き方」🔒2026-11-25）' if why else '[OK]'}")
        asks = text.strip().endswith(("？", "?"))
        print("  参考   : " + ("問いで終わっている" if asks else "問いで終わっていない（問いは必須ではない・11/27〜）"))
        if why:
            ng.append("リプライの型")

    jibun = len(re.findall("自分", text))
    print(f"9 一人称 : {'[NG] 「自分」が' + str(jibun) + '個。主語を省くか「私」にする（2026-10-13ユーザー指示）' if jibun else '[OK]'}")
    if jibun:
        ng.append("一人称")

    need = 1 if reply else 2
    pol = polite_endings(text)
    ok_tone = len(pol) >= need
    print(f"8 文体   : {'[OK] 丁寧体の文末' + str(len(pol)) if ok_tone else '[NG] 丁寧体（です・ます）の文末が' + str(len(pol)) + '個（' + str(need) + '個以上必要）。過去の投稿の声で書き直す'}")
    if not ok_tone:
        ng.append("文体")

    # 15 温度（2026-12-17新設・投稿もリプライも）：本人「何度もいってますが、ポストはカジュアルにして。ただ、笑とかはやめて。何回目ですか？」
    #    カジュアルの指摘は12/15・12/15・12/16・12/16・12/17で5回目。「笑」は12/16に使ってよいにしたが本人が禁止（12/17）
    body15 = "\n".join(l for l in text.splitlines() if not l.strip().startswith("http"))
    # 2026-12-22 改訂：「話し言葉の目印が2個未満なら止める」を廃止。この条件が「〜ですよね」の多用を作っていた
    #    （本人「〜ですよね。を多用するの変です。カジュアルの意味をはきちがえてます」）。目印は数えず、使いすぎを止める
    stiff = sorted(set(re.findall(r"笑|ｗ|ほうが効く|と分かりました|ております", body15)))
    yone = re.findall(r"(?:です|ます|ました|でした|ません)よね|んですね", body15)
    limit = 0 if reply else 1
    first15 = next((l for l in body15.splitlines() if l.strip()), "")
    why15 = []
    if stiff:
        why15.append("「" + "・".join(stiff) + "」")
    if len(yone) > limit:
        why15.append(f"「〜ですよね／〜ますよね／〜んですね」が{len(yone)}個（{'リプライは0個' if reply else '投稿は1個まで'}）")
    if not reply and re.search(r"よね[。！？!?]*$|って思っちゃ", first15):
        why15.append("1行目が「〜って思っちゃいますよね」型の同意を求める入り")
    print(f"15 温度  : {'[NG] ' + '／'.join(why15) if why15 else '[OK] 「〜ですよね」' + str(len(yone)) + '個'}")
    if why15:
        ng.append("温度")

    print()
    if ng:
        print(f"判定: [出さない] {'・'.join(ng)}")
        sys.exit(1)
    print("判定: [出してよい]")


if __name__ == "__main__":
    main()

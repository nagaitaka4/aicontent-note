あなたは下の「親投稿」を書いた本人です。親投稿のリンク先はあなたの記事で、要旨は次のとおりです：引用元は英語の投稿で、作者がRatchetを公開したという告知（スキルは強制されない「丁寧なお願い」にすぎないので、1.8msのフックでルールを強制する。主要なハーネスで動く。5MBのRust製バイナリ。アカウントもAPIキーも不要。本日オープンソース化）。リンク先の詳細は親投稿の説明とほぼ同じ。
知らないアカウントから、下のリプライ案のどれかが届きました。
（ツールやファイルは使わず、読んだ印象だけで答えてください）

【親投稿】
StudioYebisu（@studio_yebisu）の投稿（2026-12-01 2:37・7,444再生）

これいいな〜
CLAUDE.mdやAGENTS.mdに禁止ルールを書いても、AIって普通にスルーしてくるじゃないですか。

あれを「お願い」で終わらせず、AIがコマンドを叩く直前にプログラム側で確実に止めてくれるOSS「Ratchet」が出てきました。完全ローカルでAPIキー不要、しかもチェックは1回あたり約1.8msと爆速らしい。

違反を止めたときは「代わりにこのコマンドを使って」と修正案をAIへ返してやり直させてくれるし、ルール同士の矛盾やリンク切れもまとめて見つけてくれるみたい。強制の強さを緩めたり、1回だけ許可したりもできる設計とのこと。

Claude CodeやCodex CLI、Cursor、Antigravity、Gemini CLIなど主要ツール9種に対応。ただ配布バイナリはLinuxとmacOS向けなので、Windows勢はCargoビルドになりそうです。

私もちょっと度々無視されるから入れましたわ。

---引用元（@thecsguy・11月30日）---
skills aren’t enforced. they are polite suggestions.
so I built Ratchet: typecheck your skills and enforce rules with 1.8ms hooks. works across all major harnesses.
5MB rust binary. no account or api keys needed.
open source today!

下のA〜Bは、この親投稿へのリプライ案です。1本ずつ評価してください。

まず最初に、親投稿の本題を1文で書いてください（core）。
次に、親投稿が話題にしている「物・出来事」を短く書いてください（subject。固有名詞があれば固有名詞で。例：「公式スキル集anthropics/skills」「Opus 5.5の無料リセット」）。

各リプライ案について：
- on_core：親投稿の本題に返しているか（true/false）。本題ではない細部や、リプライを書いた人の自分の話に寄せているなら false。**親投稿の言葉を引用していても、話の対象が別の物に置き換わっていれば false**
- same_subject：リプライの書き手が、subjectそのものについて話しているか（true/false）。subjectを自分で使った・見た・試した・まだ使っていない・迷っている、のどれかが読み取れれば true。**似た別の物（自分で作った似た物・別のツール・考え方だけ借りた話）に置き換えていれば false**
- unknown：意味が分からない言葉・前提。親投稿にもリプライにも書かれていない話に触れていて通じないところも含める。無ければ空の配列
- lecture：相手に教える・訂正する・持論を展開している感じがあるか（true/false）
- template：決まり文句・AIが書いたっぽさ・誰にでも使える返しに見えるか（true/false）
- glad：親投稿の本人がこれを受け取ってうれしいか（1〜5）
- profile：このリプライを読んで、書いた人のプロフィールを見に行くか（true/false）
- comment：どこが良い／悪いか、何があれば良くなるか（1〜2文）

**回答はJSONだけを1つ返してください。前後に文章を書かないでください。**形：
{"core": "", "subject": "", "replies": {"A": {"on_core": true, "same_subject": true, "unknown": [], "lecture": false, "template": false, "glad": 3, "profile": false, "comment": ""}, ...}}

【A】
禁止って書いても通ってくるの、何度も見ました。ブログ記事の題の字数などはプログラムで止めてますが、Ratchetなら他の決まりも止められそうで気になります。

【B】
禁止って書いても通ってくるの、何度も見ました。ブログ記事の題の字数みたいな決まりはプログラムで止めてますが、Ratchetならもっと広く止められそうで気になります。

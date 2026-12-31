# SEOトレンド・キーワード調査

最終更新: 2027-01-01

---

## [2027-01-01] 調査結果（フル版・金曜／元日）

**③の注目：Googleの公式発表は年末で止まっている（January 2027 core updateは未開始）。新しい一次情報は、Googleのジョン・ミューラー氏が12/30に答えた「AIで大量に作ったページの消し方」だけ。**

- **ランキングの履歴**（[incidents.json](https://status.search.google.com/incidents.json)）：12/28の記録から変化なし。January 2027 core updateは12/16の予告のまま・未開始（1/1朝の時点）
- **Search Central Blog**：12/29に年末のあいさつ「[Thank you, 2026!](https://developers.google.com/search/blog/2026/12/thank-you-2026)」が1本。2026年の振り返りで、新しい機能・日程の発表は無い（来年について verbatim `We're already plotting more docs, events, community talks, and rubber chicken chaos for next year.`）
- **Search Centralのドキュメント更新**（[Latest updates](https://developers.google.com/search/updates)）：最新は12/11のまま＝差分なし
- **【新規・12/30】AIで作ったページを消すときは、noindexでも404でもよい**（ミューラー氏の[Blueskyの投稿](https://bsky.app/profile/johnmu.com/post/3n5ur7qwbat2l)・原文を確認）：verbatim `Returning noindex is great. Making them 404 is also great. Both result in the content dropping from the index.`／`some pages go months between recrawls`＝消えるまで数か月かかるページもある。検索結果から急いで隠すときはURLの削除ツールを使うが、インデックスからは消えないのでnoindexも要る、とも書いている。質を上げるための作業なら verbatim `I'd avoid trying to do the minimal amount of work. Make significant & very visible improvements.`
  - 相談の中身（AIのひな形ページを10万以上公開していたサイト）は[Search Engine Roundtable 12/31](https://www.seroundtable.com/google-ai-content-removal-42875.html)の要約による
- **【続報・12/30】Search ConsoleのMCP**：有志が作った非公式のMCPの紹介に、ミューラー氏が verbatim `There are a lot of inofficial MCP servers, I don't think that's what people are looking for`（[Bluesky](https://bsky.app/profile/johnmu.com/post/3n5urbij34t2l)）。公式のMCPを出す・出さないの発言は無い＝12/28の「使わない」のまま
- **【未確認の観測】ChatGPTの検索結果に、GoogleのAI経由を示す目印が付いたURLが出ている**（[Search Engine Roundtable 12/31](https://www.seroundtable.com/chatgpt-google-ai-url-42877.html)）：Peec AIの担当者がXで報告したもので、英国のChatGPTの会話（情報源つき）の3.8%に`googsrc=ai-uk`付きのURLがあったという。⚠️ OpenAI・Googleのコメントは無く、原因も不明。1社の計測＝事実として使わない
- 見られなかった面：Search Engine Landの「2026年のアップデートまとめ」（403）。日付は上のincidents.jsonで足りる

### 記事側への影響
- 質の低いページを消す・まとめる話を書くとき、「noindexと404はどちらでもよい・消えるまで数か月かかることがある」を公式の人の発言として書ける（発言はBluesky・公式ドキュメントではない点に注意）
- GSCの数字：1月のコアアップデートがまだ始まっていない＝12/19以降は、今のところアップデートの期間に重なっていない

---

## [2026-12-28] 調査結果（フル版・月曜）

**③の注目：December 2026 core update の期間が公式に確定（12/2開始〜12/18完了）。12/25に書いたSearch ConsoleのMCPは、Googleのジョン・ミューラー氏が「取り下げる」と発言。**

- **【訂正・拾い漏れ】December 2026 core update＝12/2開始・12/18完了**（[incidents.json](https://status.search.google.com/incidents.json)）：verbatim `Released the December 2026 core update on December 2, 2026.`（この告知が載ったのは12/16）／`The rollout was complete as of December 18, 2026.` → 12/21の「開始日は未確認」を解消。12/7・12/11・12/14の「未開始」は、Googleが開始を後から告知したため結果として誤り
- **【続報】Search ConsoleのMCPは使わない**（[Search Engine Roundtable](https://www.seroundtable.com/google-search-console-mcp-going-away-42854.html)）：ミューラー氏の発言 verbatim `Yes, it will be taken down.`／`It's just not a supported interface.` 続けて使うなら通常のAPIを、と案内している
- **【拾い漏れ・12/9】Search Console APIで、生成AIのクリック・表示・CTRが取れるようになった**（[Search Central Blog 12/9](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms)）：`scope`に`generativeAi`を指定する。verbatim `historical data going back to May 18, 2026`／`average position and query-level breakdowns aren't included`＝平均順位と検索語ごとの内訳は取れない。GSCの定点観測を自動にするなら、MCPではなくこちら（Google Cloudの設定は本人の作業）
- **【拾い漏れ・12/21】Google Cloudが「AIの回答で元ページへ行く人が減った」という趣旨のブログ記事を出し、削除した**：公開は12/15（[9to5Google](https://9to5google.com/2026/12/21/google-ai-search-contract-is-breaking-deleted/)）。Googleの説明 verbatim `it was framed too broadly and didn't reflect Google Search's guidance`（[TechCrunch 12/21](https://techcrunch.com/2026/12/21/google-blames-editorial-lapse-for-deleted-blog-post-on-ai-search-and-traffic-declines/)）。⚠️ 書いたのは検索ではなくCloudの部署・元記事は未読（報道で確認）＝「Googleが認めた」とは書かない
- January 2027 core update：12/16の予告のまま・未開始（12/28朝の時点）
- Search Central Blog：12/9より後の新しい記事なし／ドキュメント更新：12/11より後なし

### 記事側への影響
- GSCの数字は12/2〜12/18をコアアップデートの期間として読む（12/21に書いた「11/24〜12/18ごろ」は広すぎた。11/10〜11/24は別のNovember 2026 core update）
- 1月にもう1回来る予告がある＝改稿の効果を測る期間が重なる可能性がある

---

## [2026-12-25] 調査結果（フル版・金曜）

**③の注目：OpenAIが、ChatGPTの検索が結果をどう選び、並べるかの説明ページを公開（12/23の夜・米国時間）。**

- **ChatGPTの検索の並べ方（公式）**：[ヘルプ](https://help.openai.com/en/articles/20001763-chatgpt-search-recommendation-ranking-and-personalization)。要因は3つ＝関連性（Relevance・質問の主題にどれだけ合うか）／新しさ（Recency）／目的（Intent・やりたいことに答えているか）。verbatim `if you ask how to renew your passport, a step-by-step guide may rank higher`＝やり方の質問には手順のページが上に来ることがある。1つの質問を複数の検索語に分けることがある・場所とメモリの好みも検索語に影響する・ほかの検索サービスの並べ方が「情報源」の順番に影響することがある、とも書いている。公開日は[Search Engine Roundtable 12/24](https://www.seroundtable.com/openai-chatgpt-search-ranks-web-results-42844.html)による（ヘルプの更新表示は取得した時刻のもの）
- **Search ConsoleのMCP（Googleは未発表）**：`searchconsole.googleapis.com/mcp` が動いているという報告を[Search Engine Roundtable](https://www.seroundtable.com/google-search-console-mcp-42834.html)が紹介。クリック・表示・順位と、AI Overviews／AIモードの数字も取れるという。⚠️ 公式の案内は無い＝試していない。使えればGSCの定点観測をChromeなしで回せる可能性がある（Google CloudでのOAuthの設定は本人の作業）
- ランキングの履歴（[Search Status Dashboard](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history)）：12/21の記録から変化なし（January 2027 core updateは12/16の予告のまま）
- Search Centralのドキュメント更新：最新は12/11（UGC Fresh Data Program）＝このサイトに関係なし

### 記事側への影響
- 「AIに引用されるには」系の記事（ai-search-homepage-check・blog-owakon-ai-searchなど）を次に改稿するとき、ChatGPT側の一次情報として上のヘルプを使える

---

## [2026-12-21] 調査結果（フル版・月曜）

**③の注目：Search Status Dashboardの履歴では「December 2026 core update」が終わった扱い（`24 Nov 2026`・`23 days, 19 hours`＝12/18ごろまで）。**

- **December 2026 core update**（[Search Status Dashboard・ランキングの履歴](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history)）：表示は `24 Nov 2026`・`23 days, 19 hours`＝12/18ごろに終わった扱い。⚠️ 11/24は予告の日で、12/14の`incidents.json`は `scheduled to be released in December 2026` のままだった＝実際の展開の開始日はこのページからは分からない（未確認）
- **December 2026 spam update**：開始 `8 Dec 2026`・期間 `1 day, 4 hours`
- **January 2027 core update**：12/16の予告から変化なし（`16 Dec 2026`・Information）
- Search Central Blog：12/18以降の新しい記事なし
- AI Overviews／AIモード：12/16にブラジル・メキシコでAI OverviewsとAIモードに広告を入れる発表があったと業界メディア（[Search Engine Roundtable 12/16のまとめ](https://www.seroundtable.com/recap-12-16-2026-42779.html)）が報じている。Googleの公式発表は未確認・日本は対象外の報道

### 記事側への影響
- 11/24〜12/18ごろはコアアップデートの最中＝この期間のGSCの順位・クリックの上下は、記事の改稿の効果と切り分けて読む（計測カレンダーで答え合わせをするときの注意）

---

## [2026-12-18] 調査結果（フル版・金曜）

**③の注目：Googleが「January 2027 core update」を事前告知（12/16・Search Status Dashboard・Informational）。中身は「情報の新しさ」の評価、とくに長く込み入った質問のとき。**

- **January 2027 core update（予告）**（[Search Status Dashboard](https://status.search.google.com/incidents/fU879N8NogSGvAqh2dqp)）：verbatim `Preannounced the January 2027 core update, which focuses on improving how our systems evaluate content, including freshness, especially when people ask longer, more complex questions.`／`This update is scheduled to be released in January 2027.` ⚠️ 12/14時点で「December 2026 core update は未開始」と記録していた。12月分が始まったか・1月に回ったかは今回確かめていない（未確認）
- Search Central Blog：12/14以降の新しい記事なし（12月は12/1の2本・12/9の1本）
- AI Overviews／AIモード：12/14以降の公式発表は見当たらず（blog.googleは検索での確認のみ＝未確認）

### 記事側への影響
- 1月のアップデートは「情報の新しさ」が中心＝製品の仕様・料金・日付を書いた記事（AI動向・Claude運用の記事）は、古いまま残っていないか見直す価値がある。改稿の優先順位を決めるときの材料（TOP10の順位は自動で動かさない）

---

## [2026-12-14] 調査結果（フル版・月曜）

**③の注目：December 2026 core update は12/14時点でも未開始。Search Centralの12/10以降の新規もなし。**

- **December 2026 core update：未開始**（[incidents.json](https://status.search.google.com/incidents.json)・verbatim `This update is scheduled to be released in December 2026.`・11/24の予告のまま。12/10以降に作られた項目なし）
- **Search Central Latest updates**（[Latest updates](https://developers.google.com/search/updates)）：12/10〜14の項目なし（12/11付「Updated UGC Fresh Data Program eligibility criteria for forum and Q&A platforms」＝掲示板・Q&Aサイト向け・このサイトに関係なし）
- Search Central Blog・Google Japan Blog：12/11以降のAI Overviews／AIモードの発表は見当たらず（ページに日付が出ないため検索でも確認）

### 記事側への影響
- なし

---

## [2026-12-11] 調査結果（フル版・金曜）

**③の注目：December 2026 spam update が12/8〜12/9に完了した（core update はまだ未開始）。スパムの手法は使っていないので影響は小さい見込み。**

- **December 2026 spam update：完了**（[incidents.json](https://status.search.google.com/incidents.json)・verbatim `The rollout was complete as of December 9, 2026.`・開始12/8）
- **December 2026 core update：未開始**（verbatim `This update is scheduled to be released in December 2026.`・予告11/24のまま）。始まったら約2週間は順位の数字で記事を評価しない
- **Search Central Latest updates**（[Latest updates](https://developers.google.com/search/updates)）：12/9「Updated guidance on allowing Googlebot to fetch explicit video files」（成人向け動画の扱い＝このサイトに関係なし）
- AI Overviews／AIモードの日本での変更：Google Japan Blogで新しい発表は見当たらず

### 記事側への影響
- なし

---

## [2026-12-07] 調査結果（フル版・月曜）

**③の注目：December 2026 core update は12/7時点でも未開始（11/24の予告のみ）。Search Centralの新規は12/4のドキュメント更新2件だけで、このサイトへの影響は小さい。**

- **Search Central Latest updates 12/4（2件）**（[Latest updates](https://developers.google.com/search/updates)）：
  - 「Added button label options and a new button attribute to the favorites documentation」＝verbatim `You can now choose a button label that better describes whether readers are adding a publication or a creator to their favorites.`（お気に入りボタンの表示文言を選べる・今のボタンの書き換えは不要）
  - 「Bringing the aggregator and supplier features to AI Mode and AI Overviews」＝verbatim `The aggregator and supplier features are now available in AI Mode and AI Overviews.`（比較サイト・提供元の表示がAIモード・AI Overviewsにも・個人ブログへの直接の影響は小さい）
- **Search Central Blog**：12/4以降の新しい記事なし（最新は12/1の2本＝記録済み）
- **December 2026 core update：未開始**（[incidents.json](https://status.search.google.com/incidents.json)・verbatim `This update is scheduled to be released in December 2026.`）。始まったら約2週間は順位の数字で記事を評価しない
- **AI Overviews／AIモードの日本での変更**：12/4以降の発表なし（Google Japan Blogの最新は11/18）

### 記事側への影響
- なし（no.65の改稿は12/5にWPへ反映済み）

---

## [2026-12-04] 調査結果（フル版・金曜）

**③の注目：Search Consoleの生成AIレポート（AI Overviews・AIモード）に「クリック数」と「平均CTR」が足された（2026-12-01）。これまでは表示回数だけだった。December 2026 core update は未開始のまま。**

- **🆕 生成AIレポートにクリックとCTR**（[Search Central Blog 2026-12-01](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights)・本日curl）：verbatim `When we first launched the generative AI performance reports for Search results (including AI Overviews and AI Mode) and Discover, the reports focused on impressions. Starting today, we are adding clicks and average CTR to both reports.` ほかに①Insightsレポートに「生成AIの検索語グループ」と表示シェア（verbatim `We are rolling out the generative AI features query groups card gradually to a global subset of properties first`＝**一部のプロパティから順に**）②X・YouTube・Instagram・TikTokの「プラットフォーム プロパティ」にも生成AIレポート③同じブランドのサイトとSNSを「プロパティ グループ」でまとめて見られる
  - **自サイトへの意味**：AI検索からの実際のクリックを、ウェブの数字と分けて見られる。日本語UIでの項目名・このサイトで数字が出るかは**本人の画面で未確認**。⚠️ 検索語グループは段階展開＝「誰でも見られる」と書かない
- **🆕 同日のブログ「How to be heard within the AI search conversation」**（[2026-12-01](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation)）：verbatim `Our generative AI search features (such as AI Overviews and AI Mode) are built on our core Search ranking and quality systems, so the SEO guidance we've given over the years remains valid.`／`The average AI Mode search is triple the length of a traditional Search query!` 独自の専門性・経験のある内容を勧める（verbatim `Create content highlighting unique expertise or experiences`）
- **Search Central の更新**（[Latest updates](https://developers.google.com/search/updates)・`Last updated 2026-12-03 UTC`）：12/3 エコシステムのカルーセルがAIモードにも／12/2「AI features and your website」のページを廃止し「AI optimization guide」へ統合・転送／12/1 上の新しいレポートの使い方を追記・「preferred sources」を「favorites」に名称統一・英国のAI機能からの流入を示す`googsrc=ai-uk`
- **December 2026 core update：未開始**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：11/24の予告のみ

### 記事側への影響
- **訂正が必要な記事：no.65「AI Overviewの確認方法。管理画面と検索画面の2つで見る」（`articles/ai-overview-check-method.md`）**＝H2「この数字が答えていないこと」に「**・クリックされたのか**」（67行）を挙げ、description（10行）も「表示回数まで確認できます」。12/1からクリックとCTRが出る＝**この項目は古くなった**。直すなら本人の画面で項目名とこのサイトに数字が出るかを確かめてから（`tasks/README.md`に改稿メモとして記録）。旧ページ「AI features and your website」へのリンクは転送されるが、リンク先の名前が変わる
- 既存記事の更新材料：AI検索からのクリックを確かめる手順を、公式の一次情報で書ける

---

## [2026-11-30] 調査結果（フル版・月曜）

**③の注目：December 2026 core update はまだ開始前（11/24の事前告知のみ）。Search Centralの更新は11/27の説明の整理2件だけ。**

- **December 2026 core update：未開始**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：更新は11/24の予告1件のみ（verbatim `This update is scheduled to be released in December 2026.`）。「Released」の更新なし。November 2026 core update は `The rollout was complete as of November 24, 2026.` のまま
  - **自サイトへの意味**：11/27の記録どおり、判定の窓は「12/1〜12月の開始日」。明日（12/1）から11月の影響をGSCで見られる
- **🆕 Search Central の更新2件（2026-11-27）**（[Latest updates](https://developers.google.com/search/updates)・`Last updated 2026-11-27 UTC.`）：①「Ported still-relevant guidance from 2005 blog posts」＝2005年のブログ記事の今も有効な内容をサイトマップの説明ページへ移した（入れ子のサイトマップインデックスは使えない・HTMLのサイトマップはSearch Consoleから送れない 等）②「Expanded guidance on handling 404 errors」＝404を無視してよい場合・404のURLとクロールの量・消したURLのサイトマップの直し方・よくある失敗（404ページをrobots.txtで止める・トップへ転送する）。評価の仕組みの変更ではない＝記録のみ
- Search Central Blog：11月は既録の3本のまま（新着なし）
- AI Overviews・AIモード（日本・11/27〜30）：公式・出典のはっきりした新情報なし

### 記事側への影響
- 訂正が必要な記事：なし
- 既存記事の更新材料：WordPressの転送・404に触れる記事を改稿するとき、「404ページをトップへ転送しない」を公式の一次情報で書ける（no.84の`/llms.txt`が名前の似た記事へ転送される話の隣）

---

## [2026-11-27] 調査結果（フル版・金曜）

**③の注目：November 2026 core update が11/24に完了し、同じ日に「December 2026 core update」が事前告知された（12月中に開始・開始日は未定）。Search Centralに「ランキング」の節と、生成AIの制御・出典の選び方の公式ドキュメント2本が新設。**

- **🆕 November 2026 core update 完了**（[Search Status Dashboard incidents.json](https://status.search.google.com/incidents.json)・本日curl）：verbatim `The rollout was complete as of November 24, 2026.`（end `2026-11-24T14:03:00+00:00`＝開始から14日）
- **🆕 December 2026 core update の事前告知**（[incident](https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X)・2026-11-24 15:03 UTC）：verbatim `Preannounced the December 2026 core update, which focuses on multiple improvements to how our systems understand and rank relevant content (including for longer and more complex questions), as well as improving personalized results for people who have personalization turned on.`／`This update is scheduled to be released in December 2026.`。全言語・全地域が対象。**開始前に告知されたのは今回が初めて**（鈴木謙一氏の[解説 11/25](https://www.suzukikenichi.com/blog/google-pre-announces-december-core-update-and-opens-new-hub-for-ranking-transparency/)は「約30日前に告知する新しい運用」と書くが、**公式の[Stay informed](https://developers.google.com/search/docs/ranking/stay-informed)には日数の記載なし**＝「30日」は二次情報）
- **🆕 Search Central に「ランキング」の節**（[Latest updates](https://developers.google.com/search/updates)・`Last updated 2026-11-24 UTC`）：[Ranking](https://developers.google.com/search/docs/ranking)／[Our principles for ranking results](https://developers.google.com/search/docs/ranking/principles-for-ranking-results)／[Stay informed](https://developers.google.com/search/docs/ranking/stay-informed)／[Submit feedback](https://developers.google.com/search/docs/ranking/submit-feedback)。Stay informed の要点：事前告知・開始・完了はSearch Status Dashboardに出す／verbatim 評価は `until an update is marked complete` ＋完了後少なくとも1週間のデータを待ってからSearch Consoleで見る
  - **自サイトへの意味**：11/24完了＋1週間＝**12/1以降のGSCで11月の影響を見られる**。ただし12月のコアアップデートが始まると再び判定できなくなる＝**判定の窓は「12/1〜12月の開始日」の短い期間**。11/26の定点観測（直近2週間は約2割減）は展開中の数字なので、影響の結論にしない
- **🆕 生成AIの制御ドキュメント**（[Control how your content is used for generative AI at Google](https://developers.google.com/search/docs/fundamentals/gen-ai-controls)・2026-11-24）：基盤モデルの学習／Gemini等の検索以外での利用／検索の生成AI機能（AI Overviews・AI Mode・Discover）の3つを別々に管理できると整理。検索側は**Search Consoleの設定**の `Exclude my site's links and content from Search generative AI features`（**提供国・提供状況の記載はページに無い**＝6/3の英国テスト以降の展開は公式には未確認のまま）。Google-Extendedは verbatim `not used as a ranking signal in Search`。共通の学習拒否の目印（`__usage_ai-training`）は2027年初めに対応予定（10/30既録の続き）
- **🆕 出典の選び方ドキュメント**（[Attribution and factuality in Search generative AI features](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality)）：AI Overviews・AI Modeの出典は検索インデックスから選び、関連検索（クエリファンアウト）で補う。出典になれる条件は verbatim `Only pages that are indexed and eligible to be shown in Search with a snippet`／助言は `Make sure important information is available in text`。**新しい対策は無く「インデックス＋スニペット可＋本文テキスト」の確認＝既存記事no.54（GEO）の内容と矛盾しない**
- **Google検索プロフィール：日本からも申請可能に**（[鈴木謙一氏 11/24](https://www.suzukikenichi.com/blog/creators-in-japan-can-now-claim-google-search-profiles-with-new-support-for-linkedin-and-threads/)・**Googleの公式発表は未確認＝筆者の観測**）：条件はInstagram・TikTok・YouTube・Xのどれかでフォロワー1万人以上のまま＝**このメディア（Xフォロワー14人）は対象外・記録のみ**
- 二次情報（記録のみ）：「世界の上位100万サイトで総訪問数が12%減」（鈴木謙一氏の週次まとめ 11/24・**原典・期間は記事本文に無く未確認**）／Googleトップページに折りたたみ式サイドバー（過去のAI検索を再開・11/20）
- Search Central Blog：11月は既録の3本のまま（新着なし）

### 記事側への影響
- 訂正が必要な記事：なし
- 既存記事の更新材料：AI検索の引用に触れる記事（no.54ほか）を改稿するとき、出典の条件を公式ドキュメント（gen-ai-attribution-factuality）で一次情報として書ける

---

## [2026-11-23] 調査結果（フル版・月曜／勤労感謝の日）

**③は新規なし。November 2026 core update は展開中のまま（11/10開始・end未記載＝14日目）。**

- **Search Status Dashboard**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：`November 2026 core update`（begin `2026-11-10T18:06:00+00:00`・end なし）＝展開中のまま。**11/25目安までGSCの数字で影響を判定しない**（11/13・11/20の記録どおり）
- **Search Central Blog**（本日curl）：11月の記事は`crawling-cdn`・`search-analytics-api-update`・`search-central-live-zurich-2026`の3本＝すべて既録
- **Search Central のドキュメント更新**（[Latest updates](https://developers.google.com/search/updates)）：`Last updated 2026-11-18 UTC`＝11/20記録以降の更新なし

### 記事側への影響
- 訂正が必要な記事：なし

---

## [2026-11-20] 調査結果（フル版・金曜）

**③の注目：GoogleがAI Modeの既定のモデルを「Gemini 4 Hydrogen」に切り替えた（11/12・全世界・全ユーザー）。これまでの記録で拾えていなかった。November 2026 core update は展開中のまま（end未記載）。**

- **🆕 Gemini 4 Hydrogen が Google 検索に**（[Google公式ブログ](https://blog.google/products-and-platforms/products/search/gemini-4-hydrogen-search-upgrade/)・`datePublished` `2026-11-12T18:00:00+00:00`）：verbatim `Today, Google Search is bringing cutting-edge intelligence to everyone with Gemini 4 Hydrogen.`／`This is the biggest model upgrade to Search yet.`／`Hydrogen is now available globally in Google Search for all users.`。クエリファンアウト（質問を小分けにして同時に検索する仕組み）が強化され、`connecting you to a broader range of helpful links than before`と説明
  - **公式ブログに書いてないこと**：「既定（デフォルト）」の語とAI Overviewsへの適用は、同じ日のGoogle検索VP Robby Stein氏のXの投稿にだけある（[鈴木謙一氏の解説 11/19](https://www.suzukikenichi.com/blog/how-ai-mode-describes-your-brand-depends-on-search-results-a-gemini-4-hydrogen-test-shows/)による。**Stein氏の投稿そのものは未確認**）。日本語・日本への言及は公式ブログに無い（`all supported AI Mode languages`とだけ）
  - 同記事が紹介するDEJAN社の検証（11/18・API単体で実施＝AI Modeの画面そのものではない）：AI Modeでブランドがどう語られるかは、モデルの記憶より検索がモデルに渡す結果で決まる＝**二次情報・記録のみ**
  - **自サイトへの影響**：AI Modeからのリンク先が広がるとの説明だが、リンク数・サイト数は非公表。コアアップデート展開中と重なるため、**11/25目安までGSCの数字で影響を判定しない**（11/13の記録どおり）
- **🆕 Search Central Blog 11/16「New filtering and reporting capabilities in the Search Analytics API」**（[公式](https://developers.google.com/search/blog/2026/11/search-analytics-api-update)）：verbatim `Today, we're bringing all three capabilities to the Search Analytics API`＝指名検索フィルタ（`brandedClassification`）・マルチモーダル（`webMultimodal`＝Lens・かこって検索）・複数の国／端末の絞り込み（`filterLists`）がAPIでも取れるように。**このメディアはGSCをAPIで取っていない（`operations/*.py`にAPI呼び出しなし）＝記録のみ**。11/16の月曜フル版は同日公開のこの記事を拾えていなかった
- **🆕 Google-Agent の許可手順ドキュメント**（[Allow Google-Agent traffic](https://developers.google.com/crawling/docs/crawlers-fetchers/allow-google-agent)・`Last updated 2026-11-17 UTC`）：Googleのエージェント（ユーザーの依頼でサイト内検索・予約などを行う）をWAF・CDN・ボット対策で誤って止めないための手順。User-Agentの`Google-Agent`と公開IP範囲で見分け、署名（Web Bot Auth・実験中）も検証できる。**予約・購入の導線を持たないこのブログには実害なし＝記録のみ**
- **Search Central のドキュメント更新**（[Latest updates](https://developers.google.com/search/updates)・本日curl）：November 18 `Removed the Data Feed validation tool from the book actions documentation`（予約アクション向け＝影響なし）。ほかは11/12までの既録
- **Search Status Dashboard**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：`November 2026 core update`（begin `2026-11-10T18:06:00+00:00`・end なし）＝展開中のまま

### 記事側への影響
- **訂正が必要な記事：なし**（AI Modeの使用モデル名を書いた記事は`grep -rl "AI Mode\|AIモード" articles/`で次の改稿時に確認）
- 既存記事の更新材料：AI検索・AI Overviewsに触れる記事を改稿するとき「AI Modeは2026-11-12からGemini 4 Hydrogenで動く（公式ブログ）」は一次情報で書ける


## [2026-11-16] 調査結果（フル版・月曜）

**③は一次情報の新着なし。November 2026 core update は展開中のまま（開始11/11 03:06 JST・end未記載＝完了の告知なし）。**

- **Search Status Dashboard**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：先頭は`November 2026 core update`（begin `2026-11-10T18:06:00+00:00`・end なし）＝展開中。**11/25目安までの順位・表示で改稿の当否を判定しない**（11/13の記録どおり）
- **Search Central のドキュメント更新**（[Latest updates](https://developers.google.com/search/updates)・本日curl）：先頭はNovember 12（Search からの流入をRefererで見分けるページの追加・既録）のまま
- WebSearch「Google AI Mode AI Overviews update November 2026」：Googleの一次の告知は見つからず。業界まとめ（[Search Engine Roundtable 11月のまとめ](https://seroundtable.com/november-2026-google-webmaster-report-42431.html)）に「AI Mode・AI Overviewsのリンクの見せ方をまた更新」「クリックのデータは出さない」等＝二次情報のため記録のみ・記事に使わない

### 記事側への影響
- **訂正が必要な記事：なし**


## [2026-11-13] 調査結果（フル版・金曜）

**③の注目：November 2026 core update が11/11 03:06 JSTに開始（最大2週間＝11/25ごろまで）。**

- **🆕 November 2026 core update**（[Search Status Dashboard incidents.json](https://status.search.google.com/incidents.json)・本日curl）：begin `2026-11-10T18:06:00+00:00`／verbatim `Released the November 2026 core update <https://developers.google.com/search/docs/appearance/core-updates>, which applies globally and to all languages. The rollout may take up to 2 weeks to complete.`。11/9のフル版のあとに出た＝今回はじめて記録
  - **自サイトへの影響**：展開中（〜11/25目安）はGSCの順位・表示が揺れる。**この期間の数字で改稿の当否を判定しない**（no.64改稿11/9・no.59改稿11/12・no.80公開11/10・no.82公開11/12がちょうど重なる）→ `operations/measurement-calendar.md`の期日が11/25より前のものは、展開完了後に取り直す
- 🆕 Search Central ドキュメント更新（[Latest updates](https://developers.google.com/search/updates)）：November 12 `Added a new page about identifying traffic from Google Search using HTTP Referer headers.`／November 9 `Added "things to do" query support to the aggregator and supplier units`（旅行系＝影響なし）
- 🆕 Search Central Blog：`Moving to a CDN without overwhelming your origin (or blocking Googlebot)`（11月・技術者向け。本サイトはCDN移行の予定なし＝記録のみ）

### 記事側への影響
- **訂正が必要な記事：なし**（コアアップデートの記述がある記事は、時期の例として古い月名を出しているだけ。grepで要確認は次の改稿時）
- no.83（ブログはオワコン？・執筆中）の材料：「検索の順位はコアアップデートのたびに動く」は一次情報（上のverbatim）で書ける


## [2026-11-09] 調査結果（フル版・月曜）

**③は一次情報の新着なし。Googleの確定アップデートもなし。**

- **【差分なし】Search Status Dashboard**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：最新はSeptember 2026 spam update（開始9/24・10/8完了）のまま
- **【差分なし】Search Central のドキュメント更新**（[Latest updates](https://developers.google.com/search/updates)・本日curl）：先頭は10/26（ユーザー投稿のスパム対策）のまま
- **Search Central Blog**（本日curl）：11月は`search-central-live-zurich-2026`（イベント告知）だけのまま
- WebSearch「Google AI Overviews AI Mode update November 2026」：11月の公式告知は見つからず（最新は10/15の「情報源へのリンクの見せ方の改善」・既出）

### 記事側への影響
- **訂正が必要な記事：なし**


## [2026-11-06] 調査結果（フル版・金曜）

**③は一次情報の新着なし。Googleの確定アップデートもなし。**

- **【差分なし】Search Status Dashboard**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：最新は10/8に完了したSeptember 2026 spam updateのまま
- **【差分なし】Search Central のドキュメント更新**（[Latest updates](https://developers.google.com/search/updates)・本日curl）：先頭は10/26（ユーザー投稿のスパム対策）のまま
- **Search Central Blog**（本日curl）：11月の記事は`search-central-live-zurich-2026`（イベントの告知）だけ＝SEOの方針の変更なし
- WebSearch：AI Overviews・AI Modeの11月の確定した公式告知は見つからず（二次記事は1月のGemini 3既定化などの既出のみ）

### 記事側への影響
- **訂正が必要な記事：なし**


## [2026-11-02] 調査結果（フル版・月曜）

**③は一次情報の新着1件（Search Central Blog 10/30＝robots.txtで複数のAI会社の「学習に使わないで」をまとめて伝える共通の書き方を、Googleも2027年に対応予定）。Googleの確定アップデートはなし。**

- **【差分なし】Search Status Dashboard**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：最新は10/8に完了したSeptember 2026 spam updateのまま
- **【差分なし】Search Central のドキュメント更新**（[Latest updates](https://developers.google.com/search/updates)・本日curl）：先頭は10/26（ユーザー投稿のスパム対策）のまま
- **🆕 Search Central Blog 10/30「Supporting a shared AI training control for websites」**（[公式](https://developers.google.com/search/blog/2026/10/ai-training-control)・本日curl）：verbatim `Today, we're announcing our plans to support a shared AI training control in robots.txt.`／`When a website uses this policy token to opt out of training in its robots.txt file (and Google-Extended is not explicitly specified), Google plans to interpret that as if the publisher had disallowed Google-Extended.`／`We aim to support this new control along with other AI providers in 2027` → IETFのAIPREFの「共通の目印（policy token）」でAIの学習を断ると、GoogleはGoogle-Extendedを断ったのと同じに扱う予定。**検索の順位・表示とは別の話（Google-Extendedは検索に影響しない）・対応は2027年の予定・書き方はまだ草案**＝今日このメディアがやることは無い。記録のみ（記事の更新材料にする既存記事なし）
- **blog.google 検索フィード**：新着なし（10/28のConnected Appsのまま）
- WebSearch：AI Overviews・AI Modeの10月の確定した公式告知は見つからず（前回と同じ）

### 記事側への影響
- **訂正が必要な記事：なし**


## [2026-10-30] 調査結果（フル版・金曜）

**③は一次情報の新着1件（Search Centralのドキュメント更新・10/26＝ユーザー投稿のスパム対策＝このメディアに無関係）。Googleの確定アップデートはなし。**

- **【差分なし】Search Status Dashboard**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：最新は10/8に完了したSeptember 2026 spam updateのまま
- **🆕 Search Central のドキュメント更新**（[Latest updates](https://developers.google.com/search/updates)・本日curl）：10/26付 verbatim `Updated the user-generated spam prevention guide with guidance on blocking indexing of link-shared content and monitoring abuse in Search Console.` → 掲示板・コメント欄などユーザーが書くページを持つサイト向け。このメディアにユーザー投稿のページは無い＝記録のみ
- **【差分なし】Search Central Blog**（[フィード](https://developers.google.com/static/search/blog/feed.xml)）：先頭は10/6の学習用プレイリストのまま
- **blog.google 検索フィード**（[RSS](https://blog.google/products/search/rss/)）：新着は10/28「Build and manage Connected Apps in one place」＝検索のSEOには無関係・記録のみ
- WebSearch「Google AI Mode AI Overviews update October 2026 announcement」：10月の確定した公式告知は見つからず（二次情報のみ）

### 記事側への影響
- **訂正が必要な記事：なし**（10/29改稿のno.67が引いているAI生成コンテンツのガイド・スパムポリシーの定義に変更なし）


## [2026-10-26] 調査結果（フル版・月曜）

**③は一次情報の新着1件（Search Centralのドキュメント整理・10/23＝新しい機能ではない）。Googleの確定アップデートはなし。**

- **【差分なし】Search Status Dashboard**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：最新は10/8に完了したSeptember 2026 spam updateのまま
- **🆕 Search Central のドキュメント更新**（[Latest updates](https://developers.google.com/search/updates)・本日curl）：10/23付 verbatim `Updated the URL structure best practices to clarify word separation guidelines using hyphens versus underscores.`（理由 verbatim `To synchronize the documentation with the episodes of "The Non-Canonical Cabinet" video series.`）。このメディアのスラッグは英語のハイフン区切り（例：`claude-code-conversation-history`）＝**変更不要・記録のみ**
- **【差分なし】Search Central Blog**（[フィード](https://developers.google.com/static/search/blog/feed.xml)）：先頭は10/6の学習用プレイリストのまま
- **blog.google 検索フィード**（[RSS](https://blog.google/products/search/rss/)・本日curlで取得）：新着は10/19「See the top style searches from people in big fashion capitals」（ファッション検索の話題）＝このメディアに無関係・記録のみ
- WebSearch「Google AI Mode AI Overviews update announcement October 2026」：10月の確定した新告知は見つからず

### 記事側への影響
- **訂正が必要な記事：なし**


## [2026-10-23] 調査結果（フル版・金曜）

**③は一次情報の新着1件（Search Centralのドキュメント整理・10/21＝新しい機能ではない）。Googleの確定アップデートはなし。**

- **【差分なし】Search Status Dashboard**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：最新は10/8に完了したSeptember 2026 spam updateのまま
- **🆕 Search Central のドキュメント更新**（[Latest updates](https://developers.google.com/search/updates)・本日curl）：10/21付 verbatim `Updated the control what you share with Google Search documentation to include existing options such as the robots meta tag, data-nosnippet , X-Robots-Tag , and the Search generative AI control`。[該当ページ](https://developers.google.com/search/docs/crawling-indexing/control-what-you-share)（`Last updated 2026-10-21 UTC`）verbatim `You can manage your site's inclusion in generative AI features on Google Search, including AI Overviews and AI Mode, by using the Search generative AI control in Search Console.`＝**既存の設定（9/4に「2026-08-31付で全世界に展開完了」を記録済み）を一覧ページに載せただけ＝記録のみ**
- **【差分なし】Search Central Blog**（[フィード](https://developers.google.com/static/search/blog/feed.xml)）：先頭は10/6の学習用プレイリストのまま
- blog.google 検索フィード：本日curlはリダイレクトで未取得（次回は実Chrome）

### 記事側への影響
- **訂正が必要な記事：なし**（no.65「AI Overviewの確認方法」の設定の記述は変わらない）


## [2026-10-19] 調査結果（フル版・月曜）

**③は一次情報の新着1件（Indexing APIのクォータページ更新・10/16＝このメディアには無関係）。Googleの確定アップデートはなし。**

- **【差分なし】Search Status Dashboard**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：最新は10/8に完了したSeptember 2026 spam updateのまま。新しいインシデント0件
- **🆕 Search Central のドキュメント更新**（[Latest updates](https://developers.google.com/search/updates)・本日curl）：10/16付 verbatim `Updated the Indexing API quota page to reflect the current quota limits and process.`（[クォータページ](https://developers.google.com/search/apis/indexing-api/v3/quota-pricing)：`The default value is set to 200.`）。Indexing APIは求人・ライブ配信ページ向けで、**ブログ記事には使えない＝記録のみ**
- **【差分なし】Search Central Blog**（[フィード](https://developers.google.com/static/search/blog/feed.xml)）：先頭は10/6の学習用プレイリストのまま
- **【差分なし】blog.google 検索フィード**（[RSS](https://blog.google/products/search/rss/)）：先頭は10/15の3本（More ways to connect with the web from Search／News AI pilot 400媒体／ショッピングカート）のまま。10/16記録済み
- **二次情報（記録のみ）**：Search Engine Roundtable 10/16（[記事](https://www.seroundtable.com/google-search-ranking-volatility-chatter-42317.html)・`datePublished` 2026-10-16T07:55-04:00）が順位変動と話題の急増を報告 verbatim `I am seeing a spike in volatility and, now probably more importantly, a spike in chatter over the past 24 hours`。**Googleの確認はなし**（ダッシュボードにも載っていない）。GSCで10/15〜16前後に動きがあれば、この日付と照らす
- WebSearch「Google AI Mode AI Overviews announcement October 2026」：10/15以外の確定した10月の告知は見つからず（日付の誤った記事が混じる）

### 記事側への影響
- **訂正が必要な記事：なし**


## [2026-10-16] 調査結果（フル版・金曜）

**③の新規は1件＝GoogleのAI検索（AI Mode・AI Overviews）でリンクの出し方が変わる（10/15）。**

- **🆕 blog.google 10/15「More ways to connect with the web from Search」**（[blog.google](https://blog.google/products-and-platforms/products/search/updates-ai-mode-overviews-explore-web/)・実Chromeで本文を読んだ）：5点
  1. 回答の文中リンク（インライン）を増やし、上のほうに出す頻度を上げる verbatim `We're also launching updates to show inline links higher up in responses more frequently`
  2. 公式の手続きページなど「1〜2か所しかない正しいページ」を回答の一番上に専用の枠で出すテスト verbatim `We'll be testing a new display in Search AI experiences to prominently surface these links in a dedicated section at the top of a response`
  3. 時事記事のカルーセルを他の地域・言語へ広げる（Preferred Sourcesも強調）
  4. 回答の最後の関連記事リンクにサムネイル画像を付けて目立たせる
  5. AI Modeの動画結果で、作り手の名前から検索プロフィールへ飛べるテスト
  - 数字：`the number of people who now use our Preferred Sources feature has grown by more than 7x since the start of the year`
  - **このメディアへの影響**：4（関連記事リンクのサムネイル）は、AI Overviewsからの流入がアイキャッチで左右されうる。日本語で適用されるか・時期は書かれていない＝**GSCで「AIからの流入」を見る記事（no.27系・GEO記事）の更新材料に留める**
- **【差分なし】Search Status Dashboard**（incidents.json・curl）：最新は10/8に完了したSeptember 2026 spam updateのまま
- **【差分なし】Search Central のドキュメント更新**：10/8（UGC Fresh Data Program）のまま
- **【差分なし】Search Central Blog**：先頭は10/6の学習用プレイリストのまま
- blog.google 同日：News AI pilotに400媒体（報道機関向け）＝記録のみ

### 記事側への影響
- **訂正が必要な記事：なし**（日本語での適用・時期が未確認）


## [2026-10-12] 調査結果（フル版・月曜／スポーツの日）

**③は一次情報の新着なし。**

- **【差分なし】Search Status Dashboard**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：最新は10/8に完了したSeptember 2026 spam updateのまま。新しいインシデント0件
- **【差分なし】Search Central のドキュメント更新**（[Latest updates](https://developers.google.com/search/updates)）：10/8（UGC Fresh Data Program）・10/1（生成AIコンテンツのガイド）のまま
- **【差分なし】Search Central Blog**（[フィード](https://developers.google.com/static/search/blog/feed.xml)）：先頭は10/6の学習用プレイリストのまま
- **【差分なし】blog.google 検索フィード**（[RSS](https://blog.google/products/search/rss/)）：10/5旅行・10/1コーヒーのまま。AI Mode・AI Overviewsの新告知なし
- WebSearch「Google AI Mode AI Overviews update October 2026」：10月の確定した更新は見つからず（日付の誤った記事が混じる）

### 記事側への影響
- **訂正が必要な記事：なし**


## [2026-10-09] 調査結果（フル版・金曜）

**③の新規は3件＝①September 2026 spam updateが10/8に完了 ②検索セントラルに「UGC Fresh Data Program」のページ新設（10/8） ③Search Central Blogに学習用プレイリストの案内（10/6）。**このメディアの手元が変わるのは①の「完了」だけ（GSCを読むときの区切りができた）。

### Google / Search Console

- **【完了】September 2026 spam update**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：`end`＝`2026-10-08T08:00:00+00:00`（**日本時間 10/8 17:00**）。最新の履歴は`The rollout was complete as of October 8, 2026.`。期間は**9/24〜10/8の14日間**（告知の`may take up to two weeks`どおり）。9/24以降に新しいインシデントは0件
  - 使い道：**GSCで9/24〜10/8の変動を見るときの区切り**。変動をこの更新のせいと決めつけない（10/2の注記のまま）。完了後1〜2週の数字で前後を比べる
- **【新規・記録のみ】UGC Fresh Data Program のドキュメント新設**（[Latest updates](https://developers.google.com/search/updates)：`October 8 Added documentation on the UGC Fresh Data Program`／[本体](https://developers.google.com/search/docs/appearance/ugc-fresh-data-program)・`Last updated 2026-10-08 UTC`・本日curl）
  - verbatim：`approved platforms can use a dedicated data ingestion pipeline to send content and interaction signals to Google`／`It's independent of the Google Indexing API and traditional organic crawling for general web content.`／`This program doesn't guarantee that content will appear in Search.`
  - 対象：`The platform must primarily host UGC, social postings, or forum discussions.`＋`A high volume of UGC content and a significant user base.`＋OAuth 2.0とJSON-LD（`SocialMediaPosting`／`DiscussionForumPosting`）の実装力。申込はフォームで、返事は`within 6-8 weeks`
  - **このメディアには当たらない（✕）**：個人ブログ・中小企業サイトは対象外（投稿が主体の大規模プラットフォーム向け）。読み取れるのは「検索がフォーラム・SNSの一次の声を早く拾う方向」という流れだけ。9/16の「Search profiles」・7月の「social and video platforms」の流れと同じ線
- **【新規・記録のみ】Search Central Blog**（[フィード](https://developers.google.com/static/search/blog/feed.xml)・本日curl）：`Tue, 06 Oct 2026`「[New learning paths: curated YouTube playlists for Search fundamentals and Technical SEO](https://developers.google.com/search/blog/2026/10/seo-learning-paths)」＝既存動画を順番に並べた再生リストの案内。**方針の変更ではない**
- **【差分なし】Search Central のドキュメント更新**：10/1（生成AIコンテンツのガイド）と10/8（上のUGC）の2件のみ
- **【差分なし】blog.google 検索フィード**（[RSS](https://blog.google/products/search/rss/)・本日curl）：10/1コーヒー・10/5旅行の生活ネタ2本のみ。AI Mode・AI Overviewsの新告知なし。**AI Mode情報モニタリングの全ユーザー展開（10/2記録）のGoogle公式ブログでの告知は今回も無い**

### 調査・SEOメディア（二次情報・記録のみ）

- **【新規・二次情報】AI Overviewsの無作為化実験（Agarwal氏・Sen氏の論文・SSRN）**（[鈴木謙一氏 10/6](https://www.suzukikenichi.com/blog/google-ai-overviews-reduce-website-clicks-by-nearly-40-with-no-change-in-user-satisfaction/)・本日curlで本文確認／元の論文[SSRN abstract_id=6513059](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6513059)は**curl・WebFetchとも403で未読**）
  - 鈴木氏の要約：米国のPC版Chrome利用者1,065人・2週間・3群に無作為割り当て（通常396／AIO非表示374／AI Mode 295）。AIOが出る検索で外部クリックが1検索あたり0.62→0.37回（39.8%減）、ゼロクリックが54%→73%。AIOが出るのは検索の約41%で、全検索では約18.5%減。AIO内リンクからのクリックは外部クリック5,249件中372件（7.1%）。満足度（5段階）は4.0で差なし。AI Mode群は約40%が途中離脱
  - ⚠️ **二次情報どうしで数字が割れている**：[Search Engine Journal](https://www.searchenginejournal.com/ai-overviews-cut-organic-clicks-38-field-study-finds/)は「38%」と報じている（指標の取り方の違いと見られるが未確認）。**査読前のワーキングペーパー**で、対象は米国のPC利用者のみ。**記事に使うなら論文本体を開いてから**
  - 使い道：GEO記事群（no.54・no.63・no.65）の「AI Overviewsで流入が減る」の裏づけ候補。**ただし原文未読のため今は書かない**
- **【新規・二次情報】優先ソース（Preferred Sources）の登録者数を知らせるメール**（[鈴木謙一氏 10/8](https://www.suzukikenichi.com/blog/google-sends-email-notifications-for-preferred-source-counts-could-search-console-reports-follow/)／元は[Search Engine Roundtable](https://www.seroundtable.com/google-preferred-source-subscribers-email-42244.html)のメール画像と[Glenn Gabe氏のX 10/6](https://x.com/glenngabe/status/2107524839837753413)）
  - メール本文（画像からの転記）：`Here’s your latest preferred sources data as of 2026-10-05`／`Preferred source selections: ###`。同封のアンケートに「Search Consoleで優先ソースのレポートを出すなら」の設問
  - ⚠️ **Googleの告知ではない**（一部サイトへの試験配信と見られる）。GSCへのレポート追加は**アンケートの設問があるだけ＝未定**
  - このメディアには当たりにくい（優先ソースはトップニュース枠向けの話が中心）。記録のみ
- **【差分なし】AI contribution pilot**（9/21記録）：鈴木氏10/4の週次まとめで「約100媒体に支払いテスト」と再掲されたが、**Googleの一次情報は今回も見つけていない**

### 記事側への影響

- **訂正が必要な記事：なし**
- **スパムアップデート完了**：GSCの月次・週次を読むときに「9/24〜10/8は展開中」と区切る


## [2026-10-05] 調査結果（定期リサーチ・月曜のフル版／③のみ）

**③は一次情報の新着なし。**スパムアップデートは展開中のまま（開始から11日目）。

- **【継続・展開中】September 2026 spam update**（[incidents.json](https://status.search.google.com/incidents.json)・本日curl）：`end`は空のまま＝完了の告知なし。履歴は開始の1行だけ（`The rollout may take up to two weeks to complete.`＝〜10/8ごろ）
- **【確認】Search Central のドキュメント更新履歴**（[Latest updates](https://developers.google.com/search/updates)・WebFetch）：最新は10/1「生成AIコンテンツ利用に関するガイド」の更新（10/4に`FACTG-01`で使用済み）。それ以降の更新なし
- **【差分なし】Search Central Blog**（フィード・本日curl）：最新は9/24「web multimodal Search performance reporting」のまま
- **【新規・記録のみ・二次情報】鈴木謙一氏のブログ**（フィード・本日curl・**本文は未読**）：10/1 22:05 UTC「Google、約100社にAI回答への貢献度に応じた報酬を支払いか」（9/21記録の「AI contribution pilot」と同じ話題と見られる。**見出しが「〜か」の推測形で、Googleの一次情報は今回も見つけていない**）／10/2 22:00 UTC「AI時代のコンテンツマーケ！ 現場の『一次情報』『独自の経験』から最高のコンテンツを作る方法」（Web担当者Forumの週次まとめ）。**採らない理由**：一次情報が無い（前者）・新しい方針ではない（後者）


## [2026-10-02] 調査結果（定期リサーチ・金曜のフル版／③のみ）

**③に新規1件＝AI Modeの「情報モニタリング」が有料プラン限定から全ユーザーへ（9/28 PT・Google検索のプロダクト担当VPのX投稿）。**スパムアップデートは展開中のまま。Search Central Blogは新着なし。

### Google / Search Console

- **【継続・展開中】September 2026 spam update**（[Google Search Status Dashboard](https://status.search.google.com/incidents/XhUDXP7A67iHCD2kmbVu)・本日curlで本文と[incidents.json](https://status.search.google.com/incidents.json)を確認）：履歴は`24 Sep 2026 09:15 PDT Released the September 2026 spam update, which applies globally and to all languages. The rollout may take up to two weeks to complete.`の1行のまま。incidents.jsonの`end`も空＝**完了の告知はまだ無い**（開始から8日目・最長2週間＝〜10/8ごろ）。9/24以降に新しいインシデントは0件。**10/1のGSC月次を読むときは、全期間がこの展開と重なる点を注記する**（原因と決めつけない）
- **【新規・要手元確認】AI Modeの情報モニタリングを全ユーザーへ展開**（[Robby Stein氏〔Google検索 プロダクト担当VP〕のX投稿](https://x.com/rmstein/status/2104720139971404016)・投稿時刻`2026-09-28T23:49:19Z`＝**日本時間 9/29 08:49**・本日curlでXの埋め込み用データから本文を取得）
  - verbatim：`Our Ultra and Pro subs have been using info monitoring capabilities in AI Mode in Search, and now we’re rolling it out to everyone globally.`／`Just tell AI Mode exactly what to look for & Search will continuously check across changing info on the web like sites, forums and social`（**取得できた本文はここで切れている。続きは未確認**）
  - 何が変わるか：AI Modeに「この話題を追って」と頼むと、検索が裏で見張り続けて、変化があれば知らせる。これまでは Google AI Ultra／Pro の契約者だけだった
  - 経緯（一次情報）：同氏の6/12の投稿 `Information agents in Search are now available in all AI Mode languages & markets for Google AI Ultra subscribers.`（[X](https://x.com/rmstein/status/2065487390920303050)・`2026-06-12T17:32:23Z`）→ 今回が無料ユーザーへの拡大
  - **⚠️ 未確認が3点**：①**日本のアカウント・日本語で実際に出るか**（`rolling it out`＝順次。手元の画面は見ていない）②使える面（[Search Engine Journal 9/28](https://www.searchenginejournal.com/google-ai-mode-info-monitoring-global-rollout/591312/)は「Googleアプリ」と書くが、一次情報の本文では確認できていない）③**blog.google・Googleヘルプに同じ内容の告知は見つけていない**（[blog.googleの検索フィード](https://blog.google/products/search/rss/)の9/28以降は生活ネタ1本のみ／[AI Modeのヘルプ](https://support.google.com/websearch/answer/16011537?hl=en)に agent の記載なし）
  - **⚠️ 二次情報の食い違い**：[鈴木謙一氏 9/30](https://www.suzukikenichi.com/blog/ai-tracks-topics-for-you-google-expands-ai-modes-information-agents-to-all-users/)は「全ユーザーに拡大」と書きつつ、埋め込みの投稿は**6/12のUltra向け**（上の経緯の投稿）。全ユーザー拡大の根拠は9/28の投稿のほう。**引用するときは9/28の投稿を出典にする**
  - 使い道：**Xネタ候補**（無料の人の手元が変わる＝軸②の基準に当たる。**ただし手元の画面で出ることを見てから**）。記事は`operations/article-backlog.md`の既存ネタ「Googleが検索に『エージェント』を実装…」（2026-07-01 リサーチ由来）の更新材料
- **【差分なし】Search Central Blog**（[フィード](https://developers.google.com/static/search/blog/feed.xml)・本日curl）：最新は9/24の`web-multimodal-in-sc`のまま。**10月の記事は0件**

### 調査会社・SEOメディア

- **鈴木謙一氏**（[フィード](https://www.suzukikenichi.com/blog/feed/)・本日curl）：9/28以降は4本。①9/29「Search Consoleにマルチモーダルフィルタ」＝9/25に一次情報で記録済み ②9/30「AI Modeの情報エージェントを全ユーザーに拡大」＝上に記録 ③9/30 アレイダ・ソリス氏インタビュー＝**見出しのみ・本文未読** ④10/1「2030年の『ググる』はどうなる？」＝Google幹部（記事中「フォックス氏」）のインタビューの紹介
  - ④は**二次情報のみ・元のインタビューは開いていない**。鈴木氏の要約では、作り手への助言は「従来のガイドラインに沿った最適化を続ける」「動画」「掘り下げた独自の人間的視点（インタビュー・独自調査・オリジナルレポート）」。**新しい方針ではなく、記事の根拠には使わない**
  - 同氏は9/30の記事で、スパムアップデートについて「そこそこ大きなランキング変動が発生しているようです」と書いている（リンク先はSearch Engine Roundtable＝**外部ツールの観測で、Googleの発表ではない**）
- AI contribution pilot（9/21記録）の**Googleの一次情報は今回も見つけていない**

### 自サイトのGSC

- **本日は取得していない**（このリサーチの範囲外）

### 記事側への影響

- **訂正が必要な記事：なし**
- **更新材料に入れたもの**：AI Modeの情報モニタリングの全ユーザー展開 → GEO記事群（no.54・no.63・no.65）と、バックログの「検索エージェント」ネタの材料候補。**日本の手元で確認できるまで本文には書かない**

## [2026-09-28] 調査結果（定期リサーチ・月曜のフル版／朝ブリーフに統合後）

**③は差分なし。**9/25から続く「2026年9月スパムアップデート」は展開中のまま（完了の告知なし）。

### Google / Search Console

- **【継続・展開中】September 2026 spam update**（[Google Search Status Dashboard](https://status.search.google.com/incidents/XhUDXP7A67iHCD2kmbVu)・本日curlで確認）：履歴は`24 Sep 2026 09:15 PDT Released the September 2026 spam update`の1行のみ＝**完了の告知はまだ無い**（最長2週間＝〜10/8ごろ）。10/1のGSC月次では展開中の期間を含む点を注記する
- **【差分なし】Search Central Blog**：9月の記事は4件のまま（`web-multimodal-in-sc`＋イベント告知3件・既記録）

### 記事側への影響

- **訂正が必要な記事：なし**

## [2026-09-25] 調査結果（定期リサーチ・金曜のフル版／朝ブリーフに統合後）

**③に新規2件：①Googleが「2026年9月スパムアップデート」を開始（9/24 PT）②Search Consoleに「ウェブのマルチモーダル検索」の掲載結果レポート（9/24）。**どちらも読者の手元の操作は変わらず、X・記事ネタにはしない。

### Google / Search Console

- **【新規・記録のみ】September 2026 spam update**（[Google Search Status Dashboard](https://status.search.google.com/incidents/XhUDXP7A67iHCD2kmbVu)・本日curlで本文確認）：`Incident began at 2026-09-24 09:15`（US/Pacific＝**日本時間 9/25 01:15**）。verbatim `Released the September 2026 spam update, which applies globally and to all languages. The rollout may take up to two weeks to complete.` → **〜10/8ごろまで展開。**自サイトのGSCで10/1の月次（`operations/measurement-calendar.md`）に順位の変動が出たら、この期間と重なることを添えて読む（**原因と決めつけない**）
- **【新規・記録のみ】Search Console のマルチモーダル検索レポート**（[Search Central Blog 2026-09-24](https://developers.google.com/search/blog/2026/09/web-multimodal-in-sc)）：verbatim `The data reported here includes searches with Lens, Circle to Search on Android, image uploads to Google Search, and the Chrome right-click "Search this image" feature.`／`The integration of multimodal search data is rolling out globally starting today.`／`You will start seeing these metrics in your Performance report if your site is receiving traffic from these queries.` **採らない理由：画像から来る検索の流入があるサイト向けで、このメディアの流入はテキスト検索が主。`rolling out`**。10/1のGSC月次で自サイトに項目が出ているかだけ見る
- **【差分なし】Search Central Blog**：9月は上の1件を足して4件（ほか3件はイベント告知・既記録）

### 調査会社・SEOメディア

- **【差分なし】鈴木謙一氏**（[海外SEO情報ブログ](https://www.suzukikenichi.com/blog/)・WebFetchの要約）：最新は9/19の週次まとめ。**9/24〜9/28は更新休止**（9/18の告知）。9/16・9/17の2本（AI Modeの掲載順位は上から下・左から右／AI検索で引用される要因を130人超の専門家が評価）は見出しのみ・本文未読
- AI contribution pilot（9/21記録）の**Googleの一次情報は今回も見つけていない**

### 自サイトのGSC

- **本日は取得していない**（金曜のBは⓪のみ・待機列の◯が5本以上なら③を回さない）

### 記事側への影響

- **訂正が必要な記事：なし**

## [2026-09-21] 調査結果（定期リサーチ・月曜のフル版）

**③はGoogle側の順位変動なし。新しく記録するのは2件（どちらも米国限定・手元は変わらない）。**9/18のフル版が鈴木謙一氏の面を開いていなかったため、9/15〜9/19の5本を読み直した。

### Google / Search Console

- **【差分なし】コアアップデート・スパムアップデートの新規アナウンスなし**（[Google Search Status Dashboard](https://status.search.google.com/summary)・WebFetchの要約）：直近は**8/18開始の2026年8月スパムアップデート（2日16時間）**のまま、**9月は0件**
- **【差分なし】Search Central Blog**（[developers.google.com/search/blog](https://developers.google.com/search/blog)・WebFetchの要約）：9月は3件（Deep Dive Europe／India Bengaluru／Bogota・Ciudad de México）で、**9/18から増えていない**。すべてイベント告知

### 調査会社・SEOメディア

- **【新規・記録のみ】Googleが「AI contribution pilot」をテスト中**——**AI回答（Gemini アプリ・AI Overviews・AI Mode）の生成に自分のページが実質的に寄与したとき、サイト側に報酬を払う**実験。Search Console の中に月次の金額が出る（[鈴木謙一氏 2026-09-15](https://www.suzukikenichi.com/blog/)の見出し／[9to5Google 2026-09-17](https://9to5google.com/2026/09/17/google-ai-contribution-pilot-tests-paying-websites-when-theyre-used-in-ai-results/)／[Search Engine Roundtable](https://www.seroundtable.com/google-al-contribution-pilot-42076.html)・**本日CCがWebSearchの要約で確認**）
  - **招待制**で、声がかかったのは「少なくとも数十社」。ニュース媒体に限らない。**回答が出たあとのリンクやファクトチェックは対象外**で、生成に寄与した分だけ積み上がる
  - 初期の支払額は**広告収入に比べると小さい**と参加側が話している／**どのページで・何回・どう計算されたかは参加者にも見えない**
  - **⚠️ 一次情報（Googleの公式発表・ヘルプ）はまだ開けていない。**現時点で確認できたのは海外メディアの報道と鈴木謙一氏の見出しのみ。**記事に書くなら一次情報を先に探す**
  - **採らない理由（Xネタ）**：招待制で、このメディアも読者も**申し込む先が無い＝手元が変わらない**（軸②の採用基準に当たらない）。**GEO記事群（no.54・no.63・no.65）の更新材料としてだけ持つ**——「AI回答に使われても報われない」という前提が将来変わりうる、という話の裏づけになる
- **【新規・記録のみ】Googleの「検索プロフィール」が3点更新（米国）**（[鈴木謙一氏 2026-09-18](https://www.suzukikenichi.com/blog/google-improves-search-profiles-updates-to-brand-management-article-display-and-eligibility/)・**本日CCがWebSearchの要約で確認**）：①1つのGoogleアカウントで**最大10個**のプロフィールを管理できる ②記事・コンテンツの表示デザインを更新 ③**登録条件の緩和＝どこかのプラットフォームでフォロワー1万人以上**
  - **採らない理由**：**米国での展開**で日本への時期は未公表。条件のフォロワー1万人も、このアカウント（**9人**）には遠い。**8/17に記録した「フォロワー要件を約3分の1に緩和」の続報**として置く
- **【記録のみ】Ahrefs**：9/16付の2本（フランスのAI Overview CTR −23.1%／AIマーケ8トレンド）から**新着なし**。本文は引き続き未読

### 自サイトのGSC

- **本日は取得していない**（③の週次補充の中で取る。**9/17期日のGSC月次・リライト判定は4日超過**＝`pipeline-status.py`で🔴）

### 記事側への影響

- **訂正が必要な記事：なし**
- **更新材料に入れたもの**：AI contribution pilot → GEO記事群（no.54・no.63・no.65）の材料候補。**一次情報が取れるまで本文には書かない**

## [2026-09-18] 調査結果（定期リサーチ・12:00のフル版）

**③はGoogle側の順位変動なし。記録するのは1件：Ahrefsがフランスの「AI OverviewでCTRが23.1%下がった」調査を出した（日本版は`research-20260731-01`で記録済み）。**

### Google / Search Console

- **【差分なし】コアアップデート・スパムアップデートの新規アナウンスなし**（[Google Search Status Dashboard](https://status.search.google.com/summary)・WebFetchの要約）：直近は**8/18開始の2026年8月スパムアップデート（2日16時間）**のまま、9月は0件
- **【記録のみ】Search Central Blog**（[developers.google.com/search/blog](https://developers.google.com/search/blog)・WebFetchの要約）：9月の新着が2件増えた＝`Search Central Live Deep Dive Europe 2026: Meet the community speakers`／`Search Central Live India 2026: Bengaluru, We're Coming (For Real This Time)`。**どちらもイベント告知で、手元は変わらない**

### 調査会社のブログ

- **【記録のみ】Ahrefs**（[ahrefs.com/blog](https://ahrefs.com/blog/)・WebFetchの要約）：**8/28以降の新着0件が5回目で止まり、9/16付で2本**
  - `AI Overviews Cut CTR by 23.1% in France`（Juliette Begue・Data & Studies）。⚠️ **本文は開いていない**。数字は見出しのみで、条件（期間・母数・順位）は未確認
  - `8 AI Marketing Trends I've Seen Firsthand in 2026 (Backed by Data)`（Ryan Law）
  - **採らない理由**：フランスの数字で、このメディアの読者（日本）には日本の調査（`research-20260731-01`・同じAhrefsの日本市場30万キーワード）のほうが近い。**日本の数字を使う記事を書くときに、国ごとの差の比較として本文を読む**
- **Semrush**：本日は開いていない

### 自サイトのGSC

- **本日は取得していない**（金曜は待機列の◯が5本で週次補充③を実行しない。**9/17期日のGSC月次・リライト判定は未実施のまま＝`pipeline-status.py`で🔴超過1日**）

### 記事側への影響

- **訂正が必要な記事：なし**（③の範囲では）
- **M-12の保留は継続**

---

## [2026-09-14] 調査結果（定期リサーチ・12:00のフル版）

**③はGoogle側の順位変動なし。新しく記録するものは無い。**自サイトのGSC（直近3か月）は`operations/site-status.md` 2026-09-14に記録した。

### Google / Search Console

- **【差分なし】コアアップデート・スパムアップデートの新規アナウンスなし**（[Google Search Status Dashboard](https://status.search.google.com/summary)・WebFetchの要約）：直近は**8/18開始の2026年8月スパムアップデート（2日16時間）**のまま、9月の新規は0件
- **【差分なし】Search Central Blog**（[developers.google.com/search/blog](https://developers.google.com/search/blog)）：9月は`Search Central Live is coming to Bogota and Ciudad de México`の1件のまま
- **【記録のみ】鈴木謙一氏のSEO Weekly Update（9/14）**（[原文](https://www.suzukikenichi.com/blog/seo-weekly-update-september-2026-week2/)・WebFetchの要約）：ランキング要因の専門家アンケート（9/11に記録済み）／プログラマティックSEOへの再警告（9/11に記録済み）／**「従来の検索順位1〜10位は把握しにくい」というGoogleの発言**。⚠️ **最後の1件は原典を開いておらず、発言者・文脈とも未確認**。事実として書かない
- **【記録のみ・採らない】Googleアナリティクスの新ダッシュボード機能**（[鈴木謙一氏・9/14](https://www.suzukikenichi.com/blog/see-key-metrics-at-a-glance-with-the-new-google-analytics-dashboards/)）：このメディアの判断はGSCの数字で行っており、手元の作業は変わらない

### 調査会社のブログ

- **Semrush**（[semrush.com/blog](https://www.semrush.com/blog/)・WebFetchの要約）：9/11以降の新着は**9/11 `What is zero-click marketing? How to execute and measure it`**（Carlos Silva・ガイド）の1件。**採らない**（製品前提のガイドで一次データではない）
- **Ahrefs**（[ahrefs.com/blog](https://ahrefs.com/blog/)）：**8/28以降の新着0件（4回連続）**

### 自サイトのGSC（直近3か月・実Chromeで全件取得）

- **インデックス未登録系のクエリが増え続けている**：`インデックス未登録`109→**123**・`クロール済み – インデックス未登録`105→**114**・`検出 - インデックス未登録`98→**113**（9/11→9/14）。受け皿のno.57は0クリック／**401表示**／68.8位。**9/17の判定材料**
- **no.56が24→26クリック**（235表示・6.7位）。`chatgpt work claude code`は10表示・2クリック・3.5位

### 記事側への影響

- **訂正が必要な記事：なし**
- **M-12の保留は継続**（Peec AI・Nectivの原典は本日も未特定）

---

## [2026-09-11] 調査結果（定期リサーチ・12:00のフル版）

**③はGoogle側の順位変動なし。新しく記録するのは3件：①ファビコンの対応形式が公式に明記された（このサイトはPNGで影響なし）②GSCのデータ異常（生成AIレポート8/13〜8/17）の公式記録 ③プログラマティックSEOへの再警告。**

### Google / Search Console

- **【差分なし】コアアップデート・スパムアップデートの新規アナウンスなし**（[Google Search Status Dashboard](https://status.search.google.com/summary)を本日取得）。直近は**8/18開始の2026年8月スパムアップデート（2日16時間）**のままで、9月の新規は0件
- **【実質差分なし】Search Central Blog**：9月の新規は1件で`Search Central Live is coming to Bogota and Ciudad de México`（イベント告知）。採らない
- **【新規・影響なし】検索結果のファビコンの対応形式が明記された**（[Google公式ドキュメント](https://developers.google.com/search/docs/appearance/favicon-in-search)・`Last updated 2026-08-28 UTC`）
  - **verbatim**：`Google Search supports the following favicon file formats: BMP, GIF, ICO, PNG, JPEG, PPM, and TIFF.` ／ `Your favicon must be a square (1:1 aspect ratio) that's at least 8x8px.`
  - [鈴木謙一氏・9/8](https://www.suzukikenichi.com/blog/google-clarifies-7-supported-image-formats-for-favicons-in-search-results-svg-and-webp-are-not-supported/)の解説：**SVG・WebPは画像検索では使えるが、検索結果のファビコンとしては対象外**
  - **このサイトへの影響：なし。**本日`curl`でトップページの`<link rel="icon">`を確認し、**`cropped-icon-32x32.png`／`192x192.png`／`apple-touch-icon` 180x180のPNG**だった
- **【新規・数字の読み方に影響】GSCの公式「データ異常」に8月の記録が入っている**（[Data anomalies in Search Console](https://support.google.com/webmasters/answer/6211453?hl=en)）
  - **verbatim**：`A logging error caused a decrease in clicks and impressions on the Discover performance report for data on August 13, 2026.` ／ `A logging error caused a decrease in impressions on the Generative AI performance report in Search for data from August 13 - August 17, 2026.` ／ `Missing data for this period has been restored. The Performance report now shows complete metrics.`
  - ⚠️ **公式の記録は「Discover」と「生成AIパフォーマンスレポート」だけで、検索パフォーマンス（ウェブ）の記載は無い。**[Search Engine Roundtable](https://www.seroundtable.com/google-search-console-performance-reports-drop-41884.html)は「8/12ごろから検索でもクリック・表示が落ちた」という報告を集めているが、**公式に載っていない部分は未確認として扱う**
  - **このメディアでの使いどころ**：9/17のno.57・no.46・SWELLの判定で8月中旬の段差を見るときは、**生成AIレポートの谷（復元済み）とウェブの数字を分けて読む**。no.65（AI Overviewの確認方法）の追記候補
- **【新規・記録】Googleがプログラマティック SEOに再び警鐘**（[鈴木謙一氏・9/9](https://www.suzukikenichi.com/blog/google-warns-again-about-programmatic-seo-mass-producing-low-quality-pages-can-hurt-your-entire-site/)・原典は[John Mueller氏のBluesky](https://bsky.app/profile/johnmu.com/post/3muwiaq3mws22)）。自動生成した薄いページの大量公開がサイト全体の評価を下げる、という回答。**⚠️ 本日は原典を開いておらず、解説記事経由の要約。**このメディアは記事を1本ずつ人が判断して出しているので、**手元でやることは増えない**。単独記事にしない
- **【記録】Googleトレンドのカテゴリ細分化**（鈴木謙一氏・9/10）：採らない

### 調査会社のブログ

- **Semrush**（[semrush.com/blog](https://www.semrush.com/blog/)）：9/4以降の新着4件
  - 9/10 `How to do keyword research with Claude and Semrush`（Chris Hanna・ガイド）
  - 9/10 `Internal links: ultimate guide + strategies`（Alex Lindley・ガイド）
  - 9/9 `We rebuilt SEOquake, Semrush's free SEO Chrome extension`（製品）
  - 9/8 `AI search & manufacturing SEO: What the data shows [Study]`（Luke Harsel・調査）
  - **判定：採らない。**調査は製造業のデータで読者から遠く、残りは製品前提のガイド。`Internal links`は**no.46リライト（9/17判定）で参考にする候補**としてだけ持つ
- **Ahrefs**（[ahrefs.com/blog](https://ahrefs.com/blog/)）：**8/28以降の新着0件（3回連続）**
- **ランキング要因の専門家アンケート**（Cyrus Shepherd氏・SEO専門家131人・[原典](https://signal.zyppy.com/p/google-ranking-factors-expert-survey)／[鈴木謙一氏・9/11](https://www.suzukikenichi.com/blog/2026-google-ranking-factors-survey-relevance-backlinks-and-content-quality-take-the-top-3-spots/)）：「最も重要な3要素」の上位は関連性57.1%・被リンク54.8%・コンテンツの質47.6%。**実データではなく意見調査で、AI検索機能は対象外。**採らない

### 記事側への影響

- **no.65**：訂正は不要。**生成AIレポートの8/13〜8/17が一時欠けて8/21に復元された、は追記候補**
- **M-12の保留は継続**（Peec AI・Nectivの原典は本日も未特定）。関連する`ideas.md`の`research-20260821-03`は期限切れで閉じた

---

## [2026-09-07] 調査結果（定期リサーチ・12:00のフル版）

**③の新規は実質ゼロ。**Google側の順位変動なし・Search Central Blogも8月から動かず・調査会社の新着1件は一次データではない。
**そのうえで、追いかける先を1つ閉じた。**8/28に巡回先へ加えたSimilarwebのレポートのうち、`2026 Generative AI Brand Visibility Index`は**2026-03-03公開の古いもの**だった。

### Google / Search Console

- **【差分なし】コアアップデート・スパムアップデートの新規アナウンスなし**（[Google Search Status Dashboard](https://status.search.google.com/summary)を本日取得）。**直近の確定した順位変動は8/18開始の2026年8月スパムアップデート**（所要2日16時間）のままで、**9月の新規は0件**。8/31・9/4の記録から変化なし
- **【差分なし】Search Central Blog**：最新は**2026年8月の`Update to the Site Reputation Policy`**のままで、9月の新規投稿は0件（8/31に鈴木謙一氏経由で記録済みの件）
- **【本項目は9/4で終了】AI Overviewオプトアウト／生成AIパフォーマンスレポートの展開状況**：9/4のフル版で**「2026-08-31付で全世界の全ウェブサイトへ展開完了」とGoogle公式ヘルプ本文に明記されている**ことを確認し、保留理由が消えたため**省略禁止項目を終了した**。中身は**no.65（`ai-overview-check-method`・2026-09-04公開）**に統合済み。**今後は通常の③の項目として扱う**

### 調査会社のブログ（2026-08-28に巡回先へ追加）

- **Semrush**（[semrush.com/blog](https://www.semrush.com/blog/)）：前回フル版（9/4 12:00）以降の新着は**1件**
  - **9/3 `Long-tail keywords: the ultimate guide`**：ロングテールKWで検索とAIの両方から質の高い流入を取る、という入門ガイド
  - **判定：採らない。**一次データ（調査・実測）ではなく入門ガイド。**9/4に3本まとめて「Semrushの製品前提の運用ガイドは記事ネタにしない」と判定した基準をそのまま適用する**
- **Ahrefs**（[ahrefs.com/blog](https://ahrefs.com/blog/)）：**8/28以降の新着は0件**（最新は8/28 `How We Use AI for Every Article Without Making AI Slop`）。9/4の記録から変化なし
- **⚠️ Similarweb：`2026 Generative AI Brand Visibility Index`は新着ではなかった（本日確定）**
  - ブログのトップに大きく出ているため新しく見えるが、**公開は2026-03-03**（[Similarweb IRのプレスリリース](https://ir.similarweb.com/news-events/press-releases/detail/147/similarweb-report-benchmarks-ai-brand-visibility-winners-and-overachievers)・同日付の配信が複数媒体に残っている）。測定の基準点は2025年4月
  - **中身も当メディアの読者から遠い。**対象は金融・旅行・家電・美容・ファッション・ニュースの6業界の**ブランド言及シェア**で、個人・中小企業のブログ運用には落ちない
  - **次回以降、このレポートは「新着候補」から外す。**Similarwebで追うのは**`Is AI Replacing Search?`系の検索行動データ**（M-16の根拠になった2026-08-04の`2026 Generative AI Landscape`）に限定する

### 記事側への影響

- **no.65（AI Overviewの確認方法・9/4公開）に本日追加すべき訂正・追記はない。**Google側の仕様変更が0件のため
- **M-12（AIの回答に出るかは「最初の検索候補に入るか」で決まる）の保留は継続。**Peec AI・Nectivの原典は本日も特定できていない。**Semrushの新着1件では解決しない**（9/4の判定と同じ）

---

## [2026-09-04] 調査結果（定期リサーチ・12:00のフル版）

**③の収穫は1件。しかも「これまで観測ベースだったものが、Google公式の記述になった」という形。****生成AIパフォーマンスレポートと検索の生成AI設定（オプトアウト）は、2026-08-31付で全世界の全ウェブサイトへの展開が完了したとGoogleのヘルプ本文に明記された。**

### Google / Search Console

- **【最大の収穫】Google公式ヘルプが「2026年8月31日付で世界中のすべてのウェブサイトにリリース」と明記した**（2ページとも本日CCがブラウザで直接開いて確認）
  - [Search generative AI control（検索の生成 AI 設定）](https://support.google.com/webmasters/answer/16908024?hl=en)（verbatim）：`Note: As of August 31, 2026, we've rolled out this control to all websites worldwide.`
  - [Generative AI performance report（生成 AI パフォーマンス レポート）](https://support.google.com/webmasters/answer/16984139?hl=en)（verbatim）：`Note: As of August 31, 2026, we've rolled out these insights to all websites worldwide.`
  - **日本語版にも同じ注記が入っている**（[日本語版](https://support.google.com/webmasters/answer/16984139?hl=ja)・verbatim）：`注: これらの分析情報は、2026 年 8 月 31 日付けで世界中のすべてのウェブサイトにリリースされました。`
  - **二次報道**：[Search Engine Land・2026-08-31](https://searchengineland.com/google-search-console-ai-performance-reports-and-search-generative-ai-control-rolling-out-globally-486269) ／ [Search Engine Roundtable・2026-09-01 7:51am](https://www.seroundtable.com/google-search-console-generative-ai-tools-live-41984.html)。**どちらも根拠として上のヘルプ本文の1文を引いている**
  - **何が変わったか**：8/14以降このファイルに記録してきた「全開放は**観測ベースの報告**で、Googleは公式アナウンスしていない」という状態が、**Googleの公式ヘルプ本文に日付入りで書かれた状態**に変わった
- **⚠️ ただし同じページに、真逆の記述がまだ残っている（今日いちばん重要な注意）**
  - 同じ生成AIパフォーマンスレポートのヘルプの「レポートが表示されませんか？」欄（verbatim・日本語版）：`段階的にリリースされているため、一部のプロパティはこのレポートにアクセスできません。`
  - **つまり1ページの中で「全世界に展開完了」と「一部プロパティは未提供」が同居している。**どちらか片方だけを読むと、正反対の結論になる
  - **8/26（料金ページを見ていなかった）・9/1（発表本文とヘルプの国別表が食い違う）と同じ構造の3例目。****今回は"別のページ"ですらなく、同じページの上下。**「ページ上部の注記を読んだ」で閉じない
  - **✅ no.65の記述は正しいままだった**（2026-09-04公開・`ai-overview-check-method`）。本文に`同じ公式ヘルプには段階的にリリースしているため一部のプロパティは開けない、とも書かれています`とあり、**今日の実物と一致している。**訂正は不要。**追記できる材料が1つ増えただけ**（8/31付の全世界展開の注記）

### 保留中記事の再開判定（省略禁止項目・**本項目は今回で終了**）

- **`articles/search-console-ai-overview-optout.md`（旧no.52・2026-07-28保留）は、2026-09-02に保留解除・統合済み。**`operations/article-backlog.md`の記録どおり、**ドラフトは`archive/drafts/`へ移動し、52番は欠番。**中身は**M-17＝2026-09-04公開のno.65「AI Overviewの確認方法。管理画面と検索画面の2つで見る」**に統合され、**生成AIレポートの見方・オプトアウトの3択・出し続ける判断まで公開記事に入っている**
- **したがって、この「毎回検索して展開状況を確認する」項目は本日で終了する。**残す理由（記事が書けるかの判定材料）が消えたため。**今後、AI Overview／生成AIレポートの仕様変更を拾ったら、通常の③の項目として記録し、必要ならno.65のリライト材料として扱う**
- なお本日の確認結果自体は上記のとおり「**全世界展開完了が公式ヘルプに明記された**」で、**7/28の保留理由（日本未展開）は完全に消えている**

### 調査会社のブログ（2026-08-28に巡回先へ追加・月金のフル版で足りる）

- **Semrush**（[semrush.com/blog](https://www.semrush.com/blog/)）：前回フル版（8/31）以降の新着は3件
  - **9/2 `How to prepare your site for AI agents`**（Carlos Silva）：サイトをAIエージェントから見て`crawlable, readable, trustworthy, and easy to cite`にするという整理
  - **9/2 `Create an AI Brand Visibility Report [+ Template]`**（Luke Harsel）：AI可視性の指標とGA4のコンバージョンを1枚に載せる型
  - **9/1 `Where does AI get its information? And how to get cited`**（Zach Paruch）：AIの情報源を`training data, live online information, and licensing partnerships`の3つに分ける整理
  - **判定：いずれも記事ネタとしては採らない。**3本とも**Semrushの製品を前提にした運用ガイド**で、一次データ（調査・実測）ではない。**M-12（AIの回答に出るかは「最初の検索候補に入るか」で決まる）の未解決点＝Peec AI・Nectivの原典が未確認、はこの3本では解決しない**
- **Ahrefs**（[ahrefs.com/blog](https://ahrefs.com/blog/)）：前回フル版以降の新着は2件で、どちらも8/31より前
  - 8/28 `How We Use AI for Every Article Without Making AI Slop`（Si Quan Ong）
  - 8/27 `Analysis: Reddit Appears in 83.9% of Google's Discussions and Forums Results`（Glen Allsopp）**←未記録だったので記録する。**8/26のSemrush（RedditのChatGPT引用シェア3.8%→0.5%）と**同じRedditの話で向きが逆**（Googleのフォーラム枠では8割超を占める／ChatGPTの引用では激減）。**単独記事にはしない。**GEO記事群のリライト時に「引用元はプラットフォームごとに全然違う」の補強に使う

### コアアップデート

- **2026年9月のコアアップデート・スパムアップデートの新規アナウンスは確認できなかった。**直近の確定した順位変動は**8/18開始の2026年8月スパムアップデート**のままで、8/31から変化なし

---

## [2026-08-31] 調査結果（定期リサーチ・12:00のフル版）

**【本日の最重要】Googleが検索結果のリンクを`google.com/goto`経由に書き換えたことを、8/26に正式な仕様変更として認めた。**順位チェックツールのスクレイピング対策とみられ、**副作用としてリダイレクトURL自体がインデックスされている。**このメディアは順位チェックツールを使っていない（リポジトリ全体をgrepして0件）ため実務影響はなく、**そこが投稿の核になる**と判断して本日下書き化した（`GOTO-01`）。

**あわせて2件。**①Googleが**サイトの評判ポリシー**を刷新し、**EEA域内では手動対策のランキング適用をやめた**（8/30発効の欧州委の義務）②**RedditのChatGPT引用シェアが3.8%→0.5%（86%減）**に落ちた（8/14〜17観測・暫定値）。

**⚠️ 8/28に決めた「③の巡回先に調査会社のブログを加える」を実行した初回。**Ahrefs・Semrushのブログを直接開き、**Semrush側でRedditの件を拾えた**（検索では上位に出てこなかった）。方式は継続する。

### 検索トレンド・アルゴリズム変化

- **【最重要】Google検索結果のリンクが`google.com/goto`経由のリダイレクトに変わった。Googleが8/26に正式な仕様変更と認めた**
  - **一次に近い出典（本日CCがブラウザで直接開いて確認）**：[鈴木謙一氏・2026-08-28](https://www.suzukikenichi.com/blog/google-search-result-links-now-route-through-google-com-goto-an-anti-scraping-measure/)。verbatim：`Google 検索結果のリンクが、現在、google.com/goto 経由でリダイレクトされるようになっています。`
  - **展開時期（verbatim）**：`goto 経由のリダイレクトは、8 月第 1 週頃から大規模に展開が始まったようです。現在は、100% 近くに到達していると思われます。`
  - **Google広報のコメント**（Search Engine Roundtable宛。英語原文は[Search Engine Land・2026-08-26](https://searchengineland.com/google-confirms-deploying-goto-url-redirects-to-search-results-links-485926)で確認）：`We have a long history of deploying technical measures against evolving forms of abuse, and we regularly take steps to protect our services and users.`
  - **位置づけ（鈴木氏の見立て・verbatim）**：`検索結果での JavaScript 実行や &num=100 パラメータ廃止と同様に、ランキングチェックツールに代表される検索結果のスクレイピング対策の一環と思われます。`
  - **副作用（verbatim）**：`http://www.google.com/goto で始まる URL が Google 検索にインデックスされてしまっているのです。` → 現在は`/goto?`を含むURLをrobots.txtでブロック中。ただし**robots.txtはクロール制御でインデックス防止の仕組みではない**ため、外部リンクがあれば検索結果に出ることがある（スニペットは非表示）
  - **サイト運営者への影響**：**Search Consoleのデータには影響しない**（[Search Engine Land](https://searchengineland.com/google-confirms-deploying-goto-url-redirects-to-search-results-links-485926)）。影響が出るのは**検索結果をスクレイピングする順位チェックツール側**。一部ツールはすでに対応済み
  - **このメディアの実務影響：ゼロ。**リポジトリ全体を`順位チェック`／`GRC`／`ランクトラッカー`／`Rank Tracker`／`検索順位ツール`でgrepして**0件**＝順位チェックツールを一つも使っていない。順位はGSCの平均掲載順位を月次スナップショットで見る運用（tasks/README.md 近々一時タスク）
  - **判定：X向き＝採る。★★★★★（3条件：今出す理由◯／具体物◯）。本日下書き化した（`GOTO-01`）。**「大きな変更が起きたが、自分の運用では何も起きなかった」という形で、**煽らずに読者の判断材料になる**
  - **判定：記事向き＝採らない。**受注距離が遠く（順位チェックツールの話）、鈴木氏自身が`[レベル: 上級]`と付けているとおり検索需要も薄い
- **【新規】Googleがサイトの評判ポリシーを刷新。EEA域内では手動対策をランキングに反映しない**（[鈴木謙一氏・2026-08-31](https://www.suzukikenichi.com/blog/google-revamps-site-reputation-policy-with-different-enforcement-in-the-eea/)）
  - ポリシー名から`abuse`（悪用）が外れ、**第三者コンテンツが本当にサイトに統合されているかを見る評価枠組みが詳細化**された（デザインの一貫性・品質の水準・著者表記の明確さ・他サイトとの重複）
  - **EEA域内**：欧州委員会の義務（**2026-08-30発効**）により、**サイトの評判に関する手動対策をランキングに適用しない。**代わりに該当部分を主要ドメインと別扱いに分類して個別に評価する。**過去にEEAの検索結果へ影響していた手動対策も解除する**
  - **EEA域外**：従来どおり手動対策がランキングに影響する
  - ⚠️ **X向き＝採らない／記事向き＝採らない。**このメディアの読者（自社サイトに自社コンテンツを載せている個人・中小企業）は**そもそも対象外の話**（第三者コンテンツを貸しドメインで載せる行為が対象）
- **August 2026 spam update：8/28の記録から変化なし**（開始 2026-08-18・所要 2 days, 16 hours で完了済み。[Google公式ステータスダッシュボード](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history)を本日再確認）
  - **2026年8月にコアアップデートは実施されていない**（7月も実施なし）。**「8月のコアアップデートで順位が落ちた」と書いている記事は誤り**
  - **明日9/1のGSC月次スナップショットの読み方は8/24の結論のまま**：月次平均を前月と比べず、**日別で8/18前後の段差を見る**

### AI検索・GEO

- **【新規】RedditのChatGPT引用シェアが3.8%→0.5%へ。4日間で86%減**（[Semrush・2026-08-26](https://www.semrush.com/blog/reddits-citations-in-chatgpt-fall/)／[Search Engine Land](https://searchengineland.com/reddit-chatgpt-search-citations-fall-report-485473)／元データは[Promptwatch](https://promptwatch.com/data/reddit-citations-are-dropping-in-chatgpt)）
  - **観測**：7/18〜8/7はシェア3.8%で安定 → **8/14〜17の平均は0.5%**。8/8にChatGPT Searchのクエリの投げ方（fan-out）が変わったのを起点に下がり始め、8/14に急落した
  - ⚠️ **Promptwatch自身が「暫定値」と述べており、自社の計測不具合の可能性を排除していない。**確定した事実として書かない
  - ⚠️ **OpenAIは「個別サイトに固定の露出量は設定していない／ChatGPTは今もRedditを引用している」とコメントしている**（Yahoo Tech宛）
  - ⚠️ **同種の急落は1年前にもあった**（2025年8月初旬 約60% → 9月中旬 約10%）。**「初めて起きた異変」と書かない**
  - **このメディアへの意味**：GEO記事群（no.43・no.54・no.60）が前提にしている「引用元になる」は、**サイト側が何もしなくても数日で入れ替わる**。**M-16（ChatGPT利用者の95%はGoogleも使う）と組で使うと、「AI検索に賭けきらない」という結論の根拠になる**
  - **判定：X向き＝採らない**（軸②の採用基準は「使う側の何かが変わる」で、これは他社サイトの調査データ。実測でも「ゼロクリック83%」型は5ビュー）。**記事向き＝単独記事にはしない。**既存GEO記事のリライト用の補強データとして`article-backlog.md`に残す
- **Ahrefsブログの8月の掲載を確認**（[ahrefs.com/blog](https://ahrefs.com/blog/)を本日直接確認）。AI検索まわりは`What Is Information Gain in SEO?`（8/20）・`AI adjusted Volume`（8/17）・`Reddit Appears in 83.9% of Google's Discussions and Forums Results`（8/27）
  - ⚠️ **いずれも本日は深追いしない。**Redditの83.9%はGoogleの「ディスカッションとフォーラム」枠に限った話で、**上のChatGPT引用シェアの話とは別物。混同して並べない**

### Search Console 保留記事の再開判定（`operations/article-backlog.md`・省略禁止）

- **保留継続（6回連続）。**本日の検索でも**Googleの公式アナウンスは依然として無い。**外部の解説記事が言う「2026-06-03に発表→UK先行（6/17発効）→グローバル展開は時期未発表」という状態から動いていない
- **判断ルールは8/14に確定したとおり「報道を根拠に着手しない。実機で見えた日を起点にする」。**`aicontent-note.com`のプロパティでは7/28・8/03・8/14の3回とも未展開
- **次の実機確認は明日9/1のGSC月次スナップショット**（tasks/README.md 近々一時タスク）。**本日は実機確認をしていない**（ルーティンの範囲外・月次に統合済み）

---

## [2026-08-28] 調査結果（定期リサーチ・12:00のフル版）

**【本日の最重要】Similarweb の年次レポート（2026-08-04公開）に、このメディアが最も欲しかった数字があった。「ChatGPTを使っている人の95%は、今もGoogleを使っている」。しかも2025年9月から2026年5月まで95%のまま動いていない。**記事ネタ**M-16**として追加し、TOP10昇格候補に上げた。

**⚠️ この材料は8/4公開で、24日間見落としていた。**気づいたきっかけは[鈴木謙一氏の解説記事（2026-08-27）](https://www.suzukikenichi.com/blog/how-generative-ai-is-transforming-search-and-discovery-2026-usage-trends/)。**③の巡回先はGoogle公式・GSC・SEO系ブログに寄っていて、調査会社の年次レポートを見る面が無い。**（`research/README.md`に反映）

### AI検索・GEO

- **【最重要・記事ネタM-16の根拠】ChatGPT利用者の95%はGoogleも使っている。9ヶ月間まったく動いていない**（**一次情報を自分で開いて確認**：[Similarweb「Is AI Replacing Search?」2026-08-04公開](https://aisearch.similarweb.com/blog/is-ai-replacing-search/)。同社の年次レポート `2026 Generative AI Landscape` に基づく。**観測期間：2025年9月〜2026年5月**）
  - **原文（verbatim）**：`the share of ChatGPT users who also use Google sat at 95% in September 2025...in May 2026, it's still 95%`
  - **同社の解釈（verbatim）**：`adding a tool to an existing habit, not swapping one habit for another` ／ `converging into a shared discovery layer, not one replacing the other`
  - **規模（verbatim）**：`Worldwide visits to generative AI platforms hit 9.5 billion a month in May 2026, up 70% year over year.`（月間95億訪問・前年比70%増）
  - **シェアの変化**：生成AIのウェブトラフィックに占めるChatGPTの割合は`roughly 76% a year ago to around 53% today`（約76%→約53%）。Meta AI・Claude・Grok・Perplexityが伸びて分散が進んでいる（[Search Engine Journal](https://www.searchenginejournal.com/ai-search-isnt-replacing-google-its-layering-on-top-similarweb-data/583378/)／[TheNextWeb](https://thenextweb.com/news/similarweb-2026-generative-ai-landscape-ai-search-fragmentation)でも同じ数字を確認）
  - **鈴木謙一氏の記事から追加で確認できた数字**：アプリのダウンロードは44億件・58%増／`米国では、AI にすすめられたブランドは競合ブランドよりも、その後のサイト訪問が 2〜4 倍多かった`／`ChatGPT がウェブ上の情報を引用する割合は、2026 年 5 月に 6.8% まで上昇した`
  - **このメディアへの意味（受注導線に直結する）**：見込み客の「AIが答えるようになったから、もうブログは要らないのでは」に対して、**煽らずに一次データで返せる唯一の材料。**既存 no.42（「うちはブログいらない」と思っている会社に伝えたいこと）と直結し、GEO記事群（no.43・no.54・no.60）の前提を支える
  - ⚠️ **観測期間が2025年9月〜2026年5月である点を必ず明記する。**M-10（ゼロクリックの国別データ）とまったく同じ注意。**「2026年8月時点の実態」として書くと誤りになる**
  - ⚠️ **「AI検索は脅威ではない」と読み替えない。**同じレポートが**ChatGPTのシェアが76%→53%に落ちた**ことと**引用率が6.8%に上がった**ことを同時に示している。95%は「**Googleが消えない**」の根拠であって、「**流入が減らない**」の根拠ではない
  - **判定：記事向き＝採る（M-16）／X向き＝採らない。**軸②の採用基準は「使う側の何かが変わる」で、これは調査データ。**実測でも「ゼロクリック83%」の投稿は5ビュー**で、データ解説型は伸びていない

- **⚠️「AI Overviewsで1位のCTRが62.7%減」が、2026年8月の日本語ブログでまだ流通している**（本日の検索で[nextoria.jp](https://nextoria.jp/column/ai-search-seo-2026/)等を確認）
  - **この数字は当リポジトリで2026-08-11に訂正済み。**正しくは「**1位CTRへの影響37.8%／日本全体でCTR38%減（世界58%減）**」（詳細は本ファイルの2026-08-03エントリ・`knowledge/x/ideas.md`の`research-20260731-01`）
  - **記事・投稿で絶対に62.7%を使わない。**外部記事を引用するときも、この数字が入っていたら採用しない

### 検索トレンド・アルゴリズム変化

- **August 2026 spam update：8/24の記録から変化なし**（開始 18 Aug 2026・所要 2 days, 16 hours で完了済み）。**9/1のGSC月次スナップショットの読み方も8/24の結論のまま**（月次平均を前月と比べず、日別で8/18前後の段差を見る）
- **2026年8月のコアアップデートは実施されていない**（本日の検索でも8月はスパムアップデートのみ）。**「8月のコアアップデートで順位が落ちた」と書いている記事は誤り**

### Search Console 保留記事の再開判定（`operations/article-backlog.md`・省略禁止）

- **保留継続（5回連続）。判断ルールは8/14に確定したとおり「報道を根拠に着手しない。実機で見えた日を起点にする」。**
- 本日の検索で新しい展開ニュースはなし。**日本語の解説記事は「2026-06-24までに日本にも拡大」「8/11ごろに対象サイトが大きく広がった」と書いているが、いずれも観測ベースでGoogleの公式アナウンスは依然として無い**（[note.com/canon_non_no](https://note.com/canon_non_no/n/n2494f99eded0)／[jinrai.co.jp](https://jinrai.co.jp/blog/2026/08/09/search-console-generative-ai-report/)）。**この状況は8/14・8/17・8/21・8/24と同じ**
- **`aicontent-note.com`のプロパティでは7/28・8/03・8/14の3回とも未展開。次の実機確認は9/1のGSC月次スナップショット**（tasks/README.md 近々一時タスク#18）**にまとめる。本日は実機確認をしていない**（ルーティンの範囲外・月次に統合済み）

---

## [2026-08-24] 調査結果（定期リサーチ・12:00のフル版）

**本日の最重要は、8/21に「展開中」と記録したAugust 2026 spam updateが完了していたこと。所要2日16時間。**9/1のGSC月次スナップショットの読み方が変わる（下記）。
**あわせて、8/21に「本文未確認・次回持ち越し」とした2件（AI Modeボタンのテスト／パーソナライズ機能）を本日消化した。**

### 検索トレンド・アルゴリズム変化

- **【最重要・8/21の宿題を確定】August 2026 spam update は完了している。所要 2 days, 16 hours**（**一次情報を自分で開いて確認**：[Google Search Status Dashboard・ranking updates 履歴](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history)。開始`18 Aug 2026`・**duration欄が埋まり、完了扱いの履歴に入っている**）
  - 8/21のフル版の記録（`duration欄が空で"Information"表示のまま`）から進んだ。**開始8/18＋2日16時間＝8/20〜8/21のうちに終わっている**
  - 比較（同ダッシュボードの2026年）：3/24 spam ／ 3/27 core（12日4時間）／ **21 May 2026 core（11日21時間）** ／ 6/24 spam（2日1時間）／ 8/18 spam（**2日16時間**）。**スパムアップデートは2日前後、コアアップデートは11〜12日**という差がはっきりしている
  - **9/1のGSC月次スナップショットへの反映（近々一時タスク#18）**：8/21に書いた注記は「**展開期間と重なる可能性を織り込んで読む**」だったが、**展開は8月中に完了している。**したがって9/1に見る数字は「展開中で不安定」ではなく「**展開後の状態が10日分たまったもの**」。⚠️ ただし**8月の月次データには、更新前（8/1〜8/17）と更新後（8/21〜8/31）が混ざる**。月次の平均順位を前月と比べても、どちらの影響か切り分けられない。**日別で8/18前後の段差を見るのが正しい読み方**
  - ⚠️ **これはコアアップデートではない**（8/21の記録どおり）。新しいスパムポリシーの発表は伴わない執行で、**サイト側にやることは増えていない**

- **【8/21の宿題を消化】「Google検索」ボタンをAI Modeの3ボタンに置き換えるテスト**（[suzukikenichi.com 2026-08-20](https://www.suzukikenichi.com/blog/is-the-google-search-button-disappearing-google-tests-ai-mode-replacements/)・**本日本文を開いて確認**）
  - 内容：`Google 検索`ボタンが**`Create images` / `Ask about files` / `Brainstorm`の3つ**に置き換わる
  - **対象は米国・英語検索・デスクトップのみ。日本語検索では確認されていない**
  - **Google公式コメントあり**（検索プロダクト部門VP Robby Stein・2026-08-10のポスト）：`This is a small test on desktop to help people find new things they can do with Search.`。**検索ボックスの使い方は変わらず、質問を入力してEnterを押す従来の動線は維持される**と明言
  - ⚠️ **X投稿にも記事にも採らない。**理由は3つ：①**テストであって変更ではない** ②**日本語検索は対象外**で読者の手元では何も起きない ③Google自身が「小さなテスト」「コア機能に影響しない」と言っている。**「Google検索ボタンが消える」と書いたら煽りになる**
  - **記録として残す価値**：8/21に「テストの規模・対象国・出典が未確認のため使わない」と保留した判断が、本文を開いて**正しかったと確定した**（規模＝small test・対象＝米国デスクトップ）。**見出しだけで書いていたら誤った記事になっていた**

- **【8/21の宿題を消化】Googleが検索・Discover・Googleニュースにパーソナライズ機能を導入**（[suzukikenichi.com 2026-08-21](https://www.suzukikenichi.com/blog/google-introduces-new-personalization-features-for-search-discover-and-google-news/)・一次情報は[Google公式ブログ](https://blog.google/products-and-platforms/products/search/personalize-search-discover-news/)）
  - 3機能：①**優先ソースボタン**（お気に入りのパブリッシャーを優先表示できる）②**Discoverのおすすめを自然言語で調整**③**音声ブリーフィングのカスタマイズ**（Android）
  - **サイト運営者への影響は方向が定まっていない**（記事の記述）：`パーソナライズ機能がフィードでの露出を増やすかもしれない一方で、減らすかもしれません`
  - ⚠️ **X投稿には採らない**：影響の方向が「増えるかも／減るかも」で、**読者が何をすればいいかを書けない**（軸②の採用基準「実務に落として語れる」を満たさない）
  - **ただし①の優先ソースボタンは中期の論点になる**：読者が**特定の発信元を指名して優先表示できる**なら、指名される側になれるかどうかが分かれ目になる。**GEOの「引用されるか」とは別軸で、「思い出してもらえるか」の話。**次回以降、日本での提供状況を追う

- **GoogleのJSON-LD解析が変更、HTMLアンエスケープは1回だけに**（[suzukikenichi.com 2026-08-24](https://www.suzukikenichi.com/blog/google-changes-json-ld-parsing-to-a-single-html-unescaping-pass/)）。⚠️ **本文未確認。**構造化データを手書きしていないこのサイト（SWELL＋プラグイン任せ）では対応が要るとは考えにくいが、**次回本文を開いて「WordPressテーマ任せでも影響があるか」だけ確認する**

### GEO・AI検索の動向

- **【⚠️裏取り未完・要注意】「コンテンツ品質は文字数・制作時間では測れない、Googleが見るのは『ページに残る仕事の証拠』」**（[suzukikenichi.com・SEO Weekly Update 2026-08-24](https://www.suzukikenichi.com/blog/seo-weekly-update-august-2026-week3/)）
  - **本日本文を開いたが、記事本体に一次情報が書かれていない。**根拠（Googleの誰の発言か・公式ブログか動画か）が本文になく、**解説はミエルカチャンネルの動画側にある**構成だった
  - 周辺検索で確認できたのは、**Googleの品質評価ガイドライン（QRG）が定義する`Effort`**（`Consider the extent to which a human being actively worked to create satisfying content.`）と、2024年のGoogle API文書流出で知られた`contentEffort`という項目。**どちらも2026年8月の新事実ではない**
  - ⚠️ **この項目は現時点では使えない。**理由は`M-12`とまったく同じ（**数値・根拠の所在が動画側にあり、一次情報を特定できていない**）。**8/17の教訓「要約は数字だけでなく"出典の所在"も作り出す」がそのまま当てはまる**
  - **ただしテーマ自体はこのメディアの中心に刺さる**：このリポジトリは**一文70字・総量4,000字上限**という機械チェックを運用しており（2026-08-05〜）、**「文字数では測れない」はその運用の前提そのものへの問い**になる。**記事ネタ`M-14`としてバックログに置き、動画の元ネタ（Googleの一次発言）を特定できたときに着手する**

- **Search Consoleの生成AIパフォーマンスレポート／AI Overviewオプトアウト：状況変化なし**（保留中記事`articles/search-console-ai-overview-optout.md`＝no.52の再開判定・**省略禁止項目**）
  - 本日の検索で確認できた範囲：レポートの提供開始は**2026-06-03**、見られるのは**表示回数・ページ・国・デバイス・日付の5項目のみ**（クリック・CTR・クエリは含まれない）、データは**2026-05-18以降**で遡及なし。**オプトアウトのスイッチはGoogleが「テスト中」と説明している段階**——**すべて8/14・8/17の記録から変わっていない**
  - ⚠️ **「2026年7月には日本のサイトでも順次確認できるようになっている」と書く日本語解説記事があるが、このプロパティでは7/28・8/03・8/14の3回すべて未展開だった。****判断ルールは維持する：報道を根拠に着手せず、実機で見えた日を起点にする**
  - **次の確認は9/1のGSC月次スナップショット時**（近々一時タスク#18に統合済み）。**単独で見に行かない**

---

## [2026-08-21] 調査結果（定期リサーチ）

**本日の最大の収穫は2件。①Googleが「August 2026 spam update」を8/18から展開中で、本日時点でまだ完了していない（＝順位が動いている最中）。②ChatGPTが`site:`検索を0.3%→約23%まで急増させ、「まず信頼できる公式ドメインの中を探す」挙動に変わった。**

### 検索トレンド・アルゴリズム変化

- **【最重要】August 2026 spam update が2026-08-18から展開中。本日8/21時点でまだ「完了」になっていない**（**一次情報を自分で開いて確認**：[Google Search Status Dashboard・ranking updates 履歴](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history)。**開始 18 Aug 2026・duration欄が空で"Information"表示のまま**）
  - 告知は[Google Search Central のX投稿](https://x.com/googlesearchc/status/2089752491499938186)（verbatim）：`Today we released the August 2026 spam update. We'll update our ranking release history page when the rollout is complete:`
  - **2026年3本目のスパムアップデート**（ダッシュボードで確認できる2026年の履歴：3/24 spam・3/27 core・5/21 core・6/24 spam・8/18 spam）。**全言語・全地域が対象**で、展開には数日かかるとされる
  - **新しいスパムポリシーの発表は伴っていない**（既存ポリシー違反への執行）。**サイト側にやることが増えたわけではない**
  - ⚠️ **これはコアアップデートではない。**このリポジトリは8/17に「2026年の確認済みコアアップデートは3/27と5/22の2回」と記録したが、**ダッシュボードの表記は5月分が`21 May 2026`開始（11日21時間）**。**日付は5/22ではなく5/21が正**（記事に書くならダッシュボードの表記を使う）
  - ⚠️ **「8〜9月にコアアップデートが来る」という日本語解説記事の予想（8/17に記録済み）とは別件。**スパムアップデートが来たからといって予想が当たったことにはならない。**混ぜて書かない**
  - **このメディアへの意味**：**順位が動いている最中に自サイトのGSCを見ると、変動を実力の変化と誤読しやすい。**9/1のGSC月次スナップショット（近々一時タスク#21）は、**この展開期間と重なっている可能性を明記して読む**

- **Googleが「Google検索」ボタンをAI Modeボタンに置き換えるテストを実施**（[suzukikenichi.com, 2026-08-20](https://www.suzukikenichi.com/blog/)の当日記事タイトル：「「Google検索」ボタンが消える？ AI Modeボタンへの置き換えをテスト」）
  - ⚠️ **記事本文をまだ開けていない**（個別URLを特定できず、ブログ一覧の見出しでのみ確認）。**テストの規模・対象国・出典が未確認のため、この段階では記事にもX投稿にも使わない**。次回リサーチで本文を取り直す
- **Googleが検索・Discover・Googleニュースに新しいパーソナライズ機能を導入**（[suzukikenichi.com, 2026-08-21](https://www.suzukikenichi.com/blog/)の当日記事）。**同じく本文未確認**。次回持ち越し

### GEO・AI検索の動向

- **【M-12を強化する新事実】ChatGPTの`site:`検索が、ファンアウトクエリ全体の0.3%から約23%へ急増した**（[suzukikenichi.com「ChatGPTの「site: 検索」が急増、公式サイトや信頼できる情報源を優先」2026-08-18](https://www.suzukikenichi.com/blog/chatgpt-dramatically-increases-site-searches-prioritizing-official-and-trusted-sources/)／元データは**Peec AI と Nectiv**の2社）
  - 1プロンプトあたりの検索回数も増えた：**Peec AI が 12回→24回、Nectiv が平均 2.17回→7.61回**
  - **取得URLは倍になったのに、回答内で引用される固有ドメイン数は 19→15 に減った**。**広く読んで、狭く引く**という方向に動いている
  - 何を優先するか：**価格・スペックはメーカー公式サイトと製品ページ／医療・法律（YMYL）は.gov等の当局ドメイン／レビュー・評判はRedditと大手レビュープラットフォーム**
  - **このメディアへの意味**：**M-12（AIの回答に出るかは「最初の検索候補に入るか」で決まる）と同じ構造の、別ルートの裏付けが取れた。**M-12の根拠だった「約33倍」は詳細が動画側にあり裏取り未完だったが、**こちらは検索挙動の実測値として数字が具体的で、出典も2社ある**。**M-12の主根拠をこちらに差し替えられる**
  - ⚠️ **Peec AI・Nectiv の原典を直接は確認していない**（鈴木謙一氏の記事経由）。**記事に数値を書くなら原典を当たる。**8/11の教訓（二次情報の数値をそのまま書かない）をそのまま適用する
  - ⚠️ **記事の推奨アクション（公式サイトに価格・スペックを一貫して明記／フッターと会社ページでドメインの帰属を明示）は、当メディアのようなオウンドメディアより「製品を持つ企業」向け。**そのまま読者への提案にしない

### Search Console 生成AIパフォーマンスレポート／AI表示オプトアウトの再開判定（保留記事・省略禁止項目）

- **本日時点で状況の変化なし。保留を継続する**
- **オプトアウトのトグル**：**Googleの公式アナウンスは2026-06-03（英国限定でのテスト開始）から進んでいない**（[suzukikenichi.com, 2026-06-05](https://www.suzukikenichi.com/blog/google-introduces-search-console-controls-for-ai-overviews-and-ai-mode-visibility/)を本日開いて公開日と内容を確認。英国CMAとの協議を受けた措置で、対象は`a limited number of sites in the United Kingdom`）
  - **⚠️「英国以外にも波状で展開中（米国・インド・スイス等）」と書く英語ベンダーブログが出てきている**（[tryvizup.com](https://www.tryvizup.com/blog/search-console-generative-ai-controls-the-opt-out-toggle-is-rolling-out-beyond)等）。**ただしGoogleの公式発表はなく、日本の名前はどこにも挙がっていない。ベンダーブログを根拠に着手判断をしない**（8/14に決めた方針を維持）
- **生成AIパフォーマンスレポート**：日本のサイトへは2026年6月下旬から順次提供という説明のまま変化なし（[suzukikenichi.com](https://www.suzukikenichi.com/blog/google-search-consoles-ai-performance-report-is-now-available-in-japan/)／[Google公式ブログ 2026-06](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports)）。見られるのは**表示回数・ページ・国・デバイス・日付の5項目のみ**で、クリック・クエリは含まれないという内容も変わっていない
- **aicontent-note.comの実機確認は7/28・8/3・8/14の3回連続で未展開。本日も実機確認は行っていない**（次の確認は**9/1のGSC月次スナップショット時**にまとめて行う方針・tasks/README.md 近々一時タスク#21）

---

## [2026-08-17] 調査結果（定期リサーチ）

### GEO・AI検索の動向

- **ChatGPTがどのブランドを回答に出すかは、「最初の検索候補に入れるかどうか」で約33倍の差がつく**（[suzukikenichi.com「ChatGPTはどのブランドを回答に出す？ 最初の検索候補で約33倍の差【SEO Weekly Update】」2026-08-17](https://www.suzukikenichi.com/blog/seo-weekly-update-august-2026-week2/)）
  - **⚠️数値の裏取りは未完了**：記事本文には見出しの「約33倍」以外の内訳が書かれておらず、**詳細と出典はMieruca のYouTube動画側にある**構成になっている。**この数字を記事に書くなら、動画または元調査を当たって取り直す必要がある**。現時点では「そういう調査があるらしい」以上には使わない
  - **このメディアへの意味**：no.54（AI検索で引用される記事とされない記事の違い）の続き筋。**「AIの回答に出るかどうかは、最終出力の前段＝AIが最初に投げる検索クエリの候補に入れるかで決まっている」**という構造の話で、GEOを「文章の書き方」ではなく「検索候補に入る条件」として語り直せる材料になる
- **AI検索経由の流入は+197%、AI検索経由の購入はコンバージョン率が約80%高い（Shopifyのデータ）**（同上の[SEO Weekly Update, 2026-08-17](https://www.suzukikenichi.com/blog/seo-weekly-update-august-2026-week2/)内で紹介）
  - **⚠️ECの購買データであり、当メディア（BtoBのブログ運用代行）にそのまま当てはまらない**。「AI検索の流入は量は少ないが質が高い」という主張の傍証として使うにとどめる。**Shopifyの原典を確認していないため、数値を記事に書くなら一次を取り直す**
- **llms.txtにGEOの特別な効果はない（cats.txt実験）は、今週も同じ結論のまま**（8/14に記録済み・[suzukikenichi.com, 2026-08-10](https://www.suzukikenichi.com/blog/does-llms-txt-have-any-special-benefit-for-geo-tested-with-the-cats-txt-experiment/)）。新しい反証は出ていない。M-11の記事ネタは有効

### 検索トレンド・アルゴリズム変化

- **Googleが「検索プロフィール」のフォロワー要件を約3分の1に緩和**（[suzukikenichi.com, 2026-08-17](https://www.suzukikenichi.com/blog/google-lowers-follower-requirements-for-search-profiles-by-about-two-thirds/)／出典はGoogle検索のプロダクト担当VP **Robby Stein のX投稿・2026-08-12**）
  - 変更内容：**YouTube・Instagram・X は10万→3.5万フォロワー、TikTokは30万→10万**。対象国の拡大も予告されている
  - **⚠️当メディアには直接使えない**：3.5万フォロワーという水準は現状のX運用から遠い。**「AI検索で流入が減った批判への対応として、Googleがクリエイター側の露出枠を広げている」という文脈の材料**として記録するにとどめる。施策としては採用しない
- **2026年8月のコアアップデートは、本日時点でも公式アナウンスなし**。2026年の確認済みコアアップデートは**3/27と5/22の2回**のみ
  - ⚠️ **「8〜9月に3回目が来る可能性が高い」と書く日本語解説記事が複数あるが、これはGoogleの発表ではなく各社の予想**（[media-growth.co.jp](https://media-growth.co.jp/core-update/) / [stock-sun.com](https://stock-sun.com/column/google-core-update/) 等）。**予想を事実として記録しない**
- ⚠️ **【再混入注意】「AI Overviewsでクリック率が62.7%減」という表記が日本語メディアで流通し続けている**（[Web担当者Forum, 2026-07-29](https://webtan.impress.co.jp/n/2026/07/29/53036)等が上位に出てくる）。**このリポジトリでは2026-08-11に「1位CTRへの影響37.8%／日本全体でCTR38%減・世界58%減」と訂正済み**（`knowledge/x/ideas.md`の`research-20260731-01`）。**検索するたびに62.7%が目に入る状態なので、記事・投稿で使う前に必ず訂正後の数値を確認する**

### Search Console 生成AIパフォーマンスレポートの再開判定（保留記事・省略禁止項目）

- **本日時点で状況の変化なし。保留を継続する**
- 8/12前後の「全サイトに公開されたか？」という観測報告（[namaz.jp のSEOニュース一覧, 2026-08-12](https://namaz.jp/seo_news.php)にも掲載）以降、**Googleからの公式アナウンスは引き続き出ていない**
- 日本語の解説記事が伝えている内容も8/14から変化なし：**確認できるのは表示回数・ページ・国・デバイス・日付の5項目のみで、クリック数とクエリは含まれない**（[jinrai.co.jp, 2026-08-09](https://jinrai.co.jp/blog/2026/08/09/search-console-generative-ai-report/) / [note.com/canon_non_no](https://note.com/canon_non_no/n/n2494f99eded0) / [Search Console ヘルプ（日本語）](https://support.google.com/webmasters/answer/16984139?hl=ja)）。**全サイト一斉ではなく順次利用可能になる方式**という説明も変わっていない
- **aicontent-note.comの実機確認は7/28・8/3・8/14の3回連続で未展開。**本日は実機確認を行っていない（**次の確認は9/1のGSC月次スナップショット時にまとめて行う**方針・tasks/README.md 近々一時タスク#21）。**報道を根拠に着手判断をしないという8/14の決定を維持する**

---

## [2026-08-14] 調査結果（定期リサーチ）

### GEO・AI検索の動向

- **【今回最大の収穫・保留記事の再開条件に到達】Search Consoleの生成AIパフォーマンスレポートが、実質すべてのサイトで見られる状態になった（2026-08-11〜12に観測）**
  - 一次に近い出典：[Search Engine Roundtable「Google Search Console Generative AI Performance Report Live For All」](https://www.seroundtable.com/google-search-console-ai-report-live-41850.html)（**同サイトは直接取得が403のため、内容は日本語での紹介記事[scale-basics.com, 2026-08-12](https://scale-basics.com/news/gsc-generative-ai-report-all-users/)で確認**）。機能そのものの公式説明は[Google Search Central Blog, 2026-06-03](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports)・[Search Console ヘルプ](https://support.google.com/webmasters/answer/16984139)
  - **⚠️ Googleは全面展開を公式にアナウンスしていない。**「8/11時点で全員に対して有効になっているように見える」という**観測ベースの報告**である点を必ず添える。公式発表を待たずに「Googleが全展開を発表した」と書かない
  - 経緯：2026-06-03に発表 → UK先行 → 6/23に UK 以外へ拡大 → **8/11に事実上の全開放**、という流れ
  - **見られるのは5項目のみ**：表示回数・ページ・国・デバイス・日付。**クリック数・CTR・検索クエリは依然として含まれない**（この制約は6月の発表時から変わっていない）
  - **オプトアウトのトグルも同じ画面まわりにある**。自サイトを生成AI機能から除外している場合、このレポートには表示が出ない
  - **`operations/article-backlog.md`の保留記事（no.52ドラフト・`articles/search-console-ai-overview-optout.md`）の再開判定**：2026-07-28に「日本のSearch Consoleに実装され次第、実際に使ってみた実況記事として書き直す」という条件で保留していたため、実機で確認した
  - **【同日12:23・実機確認の結果 → aicontent-note.comには未展開。記事は保留継続】**CCがアプリ内ブラウザでaicontent-note.comのSearch Console（プロパティ`https://aicontent-note.com/`）を直接確認した。**4か所すべてで生成AI関連の項目は存在しなかった**
    1. **左ナビ**：サマリー／分析情報／**検索パフォーマンス（単独リンク）**／URL検査／インデックス作成／エクスペリエンス／拡張／セキュリティと手動による対策／リンク／実績／設定。**「検索パフォーマンス」が検索結果・Discover・生成AIに分岐していない**（全開放されたプロパティでは分岐する）
    2. **検索タイプのフィルタ**：**ウェブ／画像／動画／ニュースの4つのみ**。生成AI・AI機能の選択肢なし
    3. **設定ページ**：全般設定（所有権の確認・ユーザーと権限・協力者・アドレス変更・一括データエクスポート）／クロール（robots.txt・クロールの統計情報）／概要（プロパティ追加日・削除）のみ。**AIのオプトアウトのトグルなし**
    4. **「検索での見え方」タブ**：行が1件もない空のテーブル。AI Overview等の見え方タイプも出ていない
    - なお「**AI を使用してパフォーマンス レポートをカスタマイズする**」ボタンは存在するが、これは**2026-08-03に確認済みのレポート作成アシスタント**であって生成AIパフォーマンスレポートとは別物（8/3の判定どおり）
  - **これで実機確認は7/28・8/3・8/14の3回連続で未展開。**「グローバル展開が完了した」という報道と、このプロパティに実際に降りてくるタイミングには、**2週間以上のラグが繰り返し発生している**。**今後は報道を根拠に着手判断をしない。実機で見えた日を起点にする**
  - **次の確認タイミング**：9/1のGSC月次スナップショット取得時にまとめて見る（単独で頻繁に見に行く価値はない）。tasks/README.mdの近々一時タスク#21に記録済み
- **llms.txtにGEOの特別な効果はない、という検証結果が出た**（[suzukikenichi.com, 2026-08-10](https://www.suzukikenichi.com/blog/does-llms-txt-have-any-special-benefit-for-geo-tested-with-the-cats-txt-experiment/)）
  - Mark Williams-Cook氏が、架空の猫の情報を書いたジョーク規格「**cats.txt**」を公開して検証した。結果、**AIボットのクロール・Googleでのインデックス登録・AIによる引用・ChatGPTが内容を肯定的に回答することのすべてが、cats.txtでも同じように再現された**
  - 結論：クロール・インデックス・RAGの対象になること自体は**普通のウェブの挙動**であり、「llms.txtという形式が特別に認識・評価された証明にはならない」
  - **当メディアへの意味**：GEO記事群（no.43・no.54）の系列で「**やらなくていいこと**」を示せる材料。GEO対策として llms.txt の設置を勧める記事が国内にも増えているため、**検証で否定された側の情報**として価値がある。記事ネタとして`operations/article-backlog.md`に追加（M-11）

### 検索トレンド・アルゴリズム変化

- **2026年8月のコアアップデートは、本日時点で公式アナウンスなし**。直近の確認済みコアアップデートは3/27と5/22で、「小規模コアアップデートは常時ロールアウト」という方針の継続を再確認したのみ。**8/13〜8/14は主要SEOメディアの更新自体が薄く、この期間の大きな動きはない**
- 前回（8/11補足回）に記録したゼロクリック率の国別データ（グローバル平均46.96%・日本約41%）について、**新しい一次情報の追加はなし**

（定期リサーチで随時追記）

---

## [2026-08-11] 調査結果（定期リサーチ）

### 検索トレンド・アルゴリズム変化

- **Googleがクロールバジェットの技術ドキュメントを更新（2026-08-03）**：追記は2点（suzukikenichi.com / scale-basics.com / seo-frontline.com, 2026-08-04）
  1. **クロール処理能力は全クローラーで共有される**：Googlebotだけでなく**AI学習クローラーを含む各クローラーがサイトのクロール枠を共有**する。AIクローラーの取得が多いと、通常のインデックス用クロールが圧迫される構造になっている
  2. **サーバー資源の節約に`304 Not Modified`の利用を推奨**：更新のないページで304を返すことでクロール負荷を下げられる
  - **当メディアへの適用可否**：このドキュメントの対象は「100万ページ超の大規模サイト」「1万ページ以上で頻繁に更新される中規模サイト」と明記されている。**60記事規模の当メディアには直接の実務影響はない**ため、施策としては採用しない。ただし「AIクローラーの増加が従来のインデックスクロールを圧迫する」という構造そのものは、GEO記事群の背景説明として使える視点
- **AdSenseの関連検索（Related Search）が2026-08-06で終了**（参考情報として記録・当メディアはAdSense未導入のため影響なし）
- 大規模コアアップデートの公式アナウンスは引き続きなし（「小規模コアアップデートは常時ロールアウト」方針の継続を再確認）

### GEO・AI検索の動向

- **Search Console保留メモの再開判定（`operations/article-backlog.md`）**：2026年8月時点で、生成AI機能のレポートは**「検索パフォーマンス > 検索結果 > 生成AI」からベータ表記付きで確認できる**とする日本語解説記事が複数出ている。計測できるのは**AI機能内の表示回数・表示ページ・地域・デバイスの4項目でクリック数は含まれない**（funnel-ai.jp / aidaim.co.jp / pivo-te.co.jp, 2026-08時点）。ただし**2026-06-03の発表時点から「UK先行の段階的グローバル展開」という状況説明に変化はなく、日本の全サイトへの一斉展開を示す公式情報は今回も確認できず**。ユーザー自身のaicontent-note.comでは2026-08-03の実機確認時点で当該レポート・オプトアウトトグルとも未表示（表示されていたのはレポート作成アシスタントの別機能）。**結論：8/3時点から状況変化なし。記事の保留を継続する**
- 日本国内のAI Overview表示率データについて、前回記録（推計10〜20%〜独自調査76.9%と幅が大きい／全体表示率70.9〜73.3%は事業者独自集計）から新しい一次情報の追加はなし

#### 【10:15 補足回】同日2回目の自動実行による差分追記

- **【重要・今回最大の収穫】ゼロクリック率の国別データが出た。日本は世界で最も低い水準**（一次情報：[ipullrank.com, 2026 Q3](https://ipullrank.com/zero-click-behavior-analysis-q3-2026) ／日本語での紹介：[suzukikenichi.com, 2026-08-10](https://www.suzukikenichi.com/blog/seo-weekly-update-august-2026-week1/)）
  - 調査規模：**131億イベント（13.1 billion events）・102億セッション・910万ユーザー**。データ提供元は**Datosのクリックストリームパネル**（オプトイン参加者）。観測期間は**2024年10月〜2025年12月**
  - **グローバル平均のゼロクリック率は46.96%**（≒47%）
  - 国別：**日本 約41%（ベトナムと並び最低水準）／米国 49%／フィリピン 約54%（最高）**。最大と最小の差は約13ポイント
  - 定義：セッションIDに対してクリック行が存在しない場合をゼロクリックとする（オーガニック・広告いずれのクリックもなかった検索）
  - 日本とベトナムの利用者は**デバイス種別やGoogleドメイン（google.com／各国版）を問わず一貫してクリック率が高い**という分析
  - **⚠️ 引用時の注意**：観測期間が2024年10月〜2025年12月であり、**2026年に入ってからのAI Overview／AI Mode拡大は反映されていない**。「最新の日本の実態」としてではなく「AI検索が本格拡大する直前の基準値」として扱う
  - **当メディアへの意味**：`operations/article-backlog.md`のゼロクリック系ネタは「83%」「93%」「68%」といった数値を根拠にしているが、これらはいずれも**米国中心・定義の異なる集計**である。**日本市場では41%で世界最低水準**という一次情報が出たことで、「ゼロクリックで検索流入が壊滅する」という煽り方は日本の読者に対して誠実ではなくなった。既存ネタを書く場合は、この国別差を前提に「日本ではまだクリックされている。ただし猶予期間である」という構成に組み替える必要がある

（定期リサーチで随時追記）

---

## [2026-08-03] 調査結果（定期リサーチ）

### 検索トレンド・アルゴリズム変化

- **Google公式方針の再確認**：「GEO最適化＝検索体験の最適化であり、依然SEO」という立場を維持（searchenginejournal.com経由でGoogle公式ガイドを再確認）。AEO・GEOは独立分野ではなく、強いSEO基盤＋独自コンテンツがAI各サーフェスでの可視性を決めるという方針に変化なし
- **May 2026コアアップデート後の順位変動データを新規確認**：Redditのトップ3占有率が10.24%に上昇、YouTubeのトップ3占有率は2.14%に低下（yellowhead.com, 2026）。動画コンテンツよりUGC/コミュニティ型コンテンツが検索上位で優遇された可能性を示す新しい観測データ。GEO記事群への直接活用は現時点では見送り（当メディアのテーマと距離があるため）

### GEO・AI検索の動向

- **【重要・訂正】日本の検索1位CTR低下データを整理**：前回（7/31）記録した「Ahrefs調査・日本1位CTR62.7%低下」は一次情報未確認のまま要検証マークを付けていたが、今回の再検索でAhrefsの日本市場30万キーワード調査は**「1位CTRへの影響37.8%」「日本全体でCTR38%減（世界58%減）」**という数値で複数ソース（Web担当者Forum経由Yahoo!ニュース / devo.jp）が一致して確認できた。62.7%という数値は前回参照した二次情報源の誤りだった可能性が高い。**今後、日本の1位CTR低下データを引用する場合は「37.8%〜38%」を採用する**（M-02では未使用のためこの記事自体への影響はなし。今後の関連記事執筆時に要参照）
- **日本国内のAI Overview表示率は依然データにばらつきが大きい**：ある推計では「10〜20%程度」、別の独自調査では「76.9%」（2026年7月）という数値が並存。既存記録どおり集計方法・対象クエリ定義の違いが主因。一次情報として使う際は幅を明記する方針を継続

（定期リサーチで随時追記）

---

## [2026-07-31] 調査結果（定期リサーチ）

### 検索トレンド・アルゴリズム変化

- **2026年7月のコアアップデートは7/9完了・以降は大規模アップデートなし**：11日間の変動を経て完了、2026年4件目の確認済みアップデート。Googleは「小規模なコアアップデートは常時継続的にロールアウトする」と改めて公式確認済み（既存記録の再確認）。7月は「刷新」より「調整」の月だったとの評価（numinix.com / obsidianpinnacle.com, 2026-07）
- **EU、Googleに制裁金8.9億ユーロ（約10億ドル）（2026-07-23）**：デジタル市場法（DMA）違反（検索での自社サービス優遇・Google Play制限）を理由に、同法に基づくGoogle初の制裁。記事ネタとしての優先度は低いが規制動向として記録（ナレッジHD月刊AI検索業界レポート, 2026-07）

### GEO・AI検索の動向

- **Search Console保留メモの再開判定（`operations/article-backlog.md`）**：「生成AIパフォーマンスレポート」が日本にも地域として展開が進んでいるとする日本語メディアの報道（2026-06-24時点）を複数確認。Google公式ヘルプ（support.google.com/webmasters/answer/16984139）も日本語版ページで「一部サイトオーナー向けに順次リリース中」と記載しており、UK先行展開（2026-06-03・オプトアウト機能は6/17発効）から地域拡大が進んでいる状況は事実として確認できた。**ただし全サイト一斉展開ではなく段階的**で、ユーザー自身のaicontent-note.com Search Consoleでは2026-07-28時点でAI関連設定が未確認（該当プロパティが展開対象にまだ含まれていない可能性）。地域としての日本展開は進展ありと言えるが、個別サイトへの反映は未確認のまま。**再度ユーザー自身のSearch Consoleでの確認を推奨**（note.com/canon_non_no記事・2026-06時点情報／support.google.com、2026-07-31確認）
- **日本国内のAI Overview表示率・引用率データ（2026年7月、複数の日本語SEOメディア）**：全体表示率70.9%〜73.3%（情報収集型クエリは77.8%〜85.9%）。検索順位別引用率は3位以内48.3%〜52.0%・10位以内89.0%〜90.6%という近似データが複数ソースで報告。**ただし各ソースとも詳細な調査方法・母数の明記がなく事業者の独自集計の域を出ないため、参考値扱いとし記事の一次情報としては使わない**（intimatemerger.com / ritera, 2026-07-29時点）
- **日本の検索1位CTRが62.7%低下（Ahrefs調査・2026年6月時点、前回2025年12月時点−38%から悪化）**：既存の海外調査（1位CTR58%低下等）と方向性は一致するが、日本市場に特化した数値として新規性あり。M-02のエビデンス候補になり得るが一次情報（Ahrefs本体）は未確認のため、使用時は要検証（ナレッジHD月刊AI検索業界レポート経由, 2026-07）

（定期リサーチで随時追記）

---

## [2026-07-27] 調査結果

### 検索トレンド・アルゴリズム変化

- **前回（7/24）から大きな新展開なし**：「小規模コアアップデートが常時ロールアウト」方針の継続を再確認（Google公式発表は7/9時点のまま更新なし）。7月中に大規模コアアップデートの公式アナウンスはなし

### GEO・AI検索の動向

- **AI Overview表示率48%（前年30%から拡大）という水準を別調査でも再確認**：既存の「前年比58%増」データと近い方向性の数値が別ソース（BrightEdge, 2026-02時点データ）でも裏付けられた。今回は業種別の新規急拡大データの追加なし

（定期リサーチで随時追記）

---

## [2026-07-24] 調査結果

### 検索トレンド・アルゴリズム変化

- **前回（7/20）の「小規模コアアップデートが常時ロールアウト」方針から新展開なし**：7月中の大規模コアアップデートの公式発表は引き続きなし

### GEO・AI検索の動向

- **AI Overview表示率、業種別の急拡大データを確認**：全体では約48%（前年比58%増）だが、業種別では教育クエリが18%→83%・B2Bテックが36%→82%・飲食が10%→78%まで急伸。業種を問わず「表示されるのが当たり前」の状態に近づいている（複数調査集計, 2026-07）
- **検索1〜3位のページでもAI引用率はわずか7.3%**：Optyino.aiが2026年7月7〜10日に実施した調査（48プロンプト・186回答を分析）。「SEO上位＝AI引用」という前提の崩壊を裏付ける新しい実測値として既存データ群（89%が100位以下から引用等）に追加（Wallabee/Optyino.ai, 2026-07）【M-02執筆時ファクトチェック（2026-07-31）：WebSearchで該当調査を確認できず。一次情報未確認のため記事使用不可。今後の再利用時は要再検証】
- **GEO最適化手法でAI検索内の可視性が最大約40%向上**：GEO論文（arXiv:2311.09735、Princeton・Georgia Tech・Allen Institute for AI・IIT Delhi共同研究、2023年発表・2024年KDD発表）が報告。同論文は9施策を検証し、統計的に有意だったのはサイテーション獲得（引用元明示）・統計データ追加・引用文追加の3つ（GEO研究, 2026）【M-02執筆時ファクトチェック（2026-07-31）：一次情報（arXiv本文）で確認。旧記載の「E-E-A-T設計・結論ファースト＋Q&A構造・一次情報追加・構造化データ・サイテーション獲得の組み合わせ」は同論文に存在しない誤記だったため訂正】
- **AI経由トラフィックはまだ全体の0.2%だが前年比+632%成長**：Contentsquareの2026年グローバルデータ。絶対量は小さいが成長速度は継続して急加速（Contentsquare, 2026）

（定期リサーチで随時追記）

---

## [2026-07-17] 調査結果

### 検索トレンド・アルゴリズム変化

- **前回（7/15）から大きな新展開なし**：次期コアアップデート（8〜9月前後予想）に関する公式発表は引き続きなし。トピカルオーソリティ重視・実体験ベースの記事が汎用リライトを上回る傾向も継続

### GEO・AI検索の動向

- **AI Overviewsが月間2.5億人以上・200ヶ国40言語規模に拡大**：主要検索の約25.11%に表示・市場カバー率は平均34.5%（ピーク47%）という規模データを確認。既存の「AI Mode月間10億MAU」データと合わせ、AI経由の検索体験が主流化した規模感を補強する数字として使える（aeovision.ai, 2026-07）
- **別調査：AI Overview引用元とGoogle上位10位の重複率が37.9%まで低下**（2025年7月時点は約76%）：既出の「重複率20%以下」（Brandlight調査）とは測定方法が異なるが、「SEO上位＝AI引用」という前提が崩れているという方向性は複数の独立調査で一致（llmrefs.com調査ベース, 2026-07）【M-02執筆時ファクトチェック（2026-07-31）：出典訂正。llmrefs.comの調査としては確認できず、実際はAhrefsの調査（86.3万キーワード・AI Overview URL400万件分析、上位10位内引用38%・2025年7月時点76%から低下）が一次情報。数値も37.9%ではなく38%で引用する】

---

## [2026-07-15] 調査結果

### 検索トレンド・アルゴリズム変化

- **2026年Q3（8〜9月前後）に次のコアアップデートが予測される**：March 2026コアアップデート（3/27〜4/8完了）・May 2026コアアップデート（5/21〜6/2完了）の3ヶ月サイクルから次回は8〜9月前後が有力。現時点（7/15）でGoogleからの公式発表はなし。May 2026は全2026年で最大の変動幅だったと業界が評価（searchengineland.com / dataslayer.ai, 2026-07）
- **7月時点の未確認アップデート継続観測**：7月上旬も順位変動が観測されているが公式確認なし。seroundtableなど複数のSEOメディアが変動を記録。特定のnamed updateではなく、AI統合強化・スパム対応の継続的調整として解釈されている（seroundtable.com / seovendor.co, 2026-07）
- **2026年コアアップデートを通じた共通評価軸が鮮明化**：「トピカルオーソリティ（狭い主題を深掘りしたサイト）が高評価」傾向が継続。実体験・ケーススタディ・独自検証を含む記事が汎用リライト・AI量産コンテンツを上回る傾向が確認された。Googleの指針は「helpful・reliable・people-first」継続（targetriver.com / developers.google.com, 2026-07）

---

## [2026-07-13] 調査結果

### 検索トレンド・アルゴリズム変化

- **7/13時点：Google July 2026 未確認アップデート継続中**：Semrush Sensor・Sistrix・Advanced Web Ranking が7月上旬も高水準の変動を記録。Google からの公式アナウンスはなし。AI Overview および AI Mode の継続拡張テストが変動の主因とみられており、特定の named update ではなく AI 統合強化に連動した恒常的な変動として観測されている（josephcharnin.com / seroundtable.com, 2026-07）
- **Google AI Mode がグローバル約 200 カ国・98 言語に拡大（サブスク不要）**：Personal Intelligence が約 200 カ国・地域で展開開始。Gemini 3.5 Flash が AI Mode の新デフォルトモデルとして全ユーザー向けにグローバル展開（Google Blog / realinternetsales.com, 2026-07）
- **AI Mode が月間 10 億ユーザーを突破、クエリ数は四半期ごとに倍増**：デビューから 1 年で 10 億 MAU を超過。AI Overview（全検索の約 47〜48% に表示）との並存構造が定着し、ゼロクリック問題が AI Mode によってさらに深化（Bain / Semrush, 2026-07）
- **Google 検索ボックスが 25 年来最大の刷新**：AI 主導の提案型入力に対応し、動的に拡張する検索ボックスを実装。ユーザーの意図を先読みする AI サジェスト設計に変更。「検索する」行動様式自体が変わる段階に入った（CNN Business / Google Blog, 2026-05-19）

### GEO・AI検索の最新動向

- **ChatGPT 経由流入：Google オーガニックより滞在時間 2 倍・コンバージョン率 3 倍**：ChatGPT 経由ユーザーは平均滞在 15 分（Google 経由 8 分）・12 PV（Google 経由 9 PV）・コンバージョン率 7%（Google 経由 5%）。AI 経由トラフィックの「質の高さ」が複数エージェンシーのクライアントデータで確認（erlin.ai, 2026-07）
- **Google トップリンクと AI 引用ソースの重複が 20% 以下に低下**：2025 年中期の 70% から 2026 年に 20% 以下まで急落（Brandlight 調査）。BrightEdge の 17〜38% データと測定方法の差はあるが方向性は一致。「SEO 上位＝AI 引用」という前提の崩壊が別角度でも裏付けられた（clickforest.com / llmrefs.com, 2026-07）
- **GEO 専業サービス市場：15 社以上に拡大、独自データ・一次情報が引用獲得の最大要因に**：GEO 測定・AI 引用モニタリング専業サービスが急増。引用される最大の条件は「ほかにないデータ・研究・フレームワーク」であり、独自体験・一次情報ベースのコンテンツが評価される傾向が改めて確認（searchengineland.com / shopos.ai, 2026-07）

---

## [2026-07-10] 調査結果

### 検索トレンド・ゼロクリック最新データ

- **2026年1〜4月、米国Google検索の68%がゼロクリック**（Position Digital 集計, 2026）：前回記録（2025年推定60〜65%）を上回る水準。クリックが発生しないセッションの比率が更に拡大しており、「検索表示 ≠ 流入」という前提が標準設計になりつつある
- **AI Mode 内クリック率はわずか1%（Pew Research調査確認）**：AI Overview内のリンクをクリックするユーザーは全体の1%のみ。AI Mode（93%ゼロクリック）とAI Overview（43%ゼロクリック）の差が明確になっており、AI Modeへの移行に伴いゼロクリック問題がさらに深刻化する見通し（Pew Research / Position Digital, 2026）
- **Google July 2026 未確認アップデート：継続中**：7/10時点も公式アナウンスなしだが、EEATシグナル・情報源の明確さ・独自性を持つページが評価される観測報告が複数。「技術力・権威・信頼性」のうち「信頼性（Trustworthiness）」のシグナル重視が顕著（seovendor.co, 2026-07）

### GEO・このメディアへの示唆

- **68%ゼロクリック×AI Mode 93%ゼロクリックの構造確定**：検索経由の流入は「AIに引用されるか否か」でほぼ決まる状況に近づいている。既存GEO記事候補（M-02・各ゼロクリック系）の制作優先度を再確認するタイミング
- **Pew Research の「AI Overview内クリック1%」は具体的な根拠として使いやすいデータ**：読者が「なぜGEO対応が必要か」を直感的に理解できる数字。記事の冒頭近くで使う価値が高い

---

## [2026-07-06] 調査結果

### 検索トレンド・アルゴリズム変化

- **Google July 2026 未確認アップデート（7/6時点）**：Google公式発表はないが、SEO業界で「July 2026 Unconfirmed Update」として観測中。オリジナルソース・意図マッチしたコンテンツ・長期的権威性を持つページが優遇される傾向が報告されており、薄い・派生的・大量生成コンテンツへの圧力は継続。「情報元の明示」と「専門性シグナル」が重視される方向へ変化（seovendor.co / seroundtable.com, 2026-07）
- **June 2026 スパムアップデート（6/24〜6/26）完了確認**：ロールアウト期間は約2日間。AI Mode・AI Overview内での引用誘導・購入操作が明示的なスパムポリシーの対象に追加されたことを改めて確認（searchenginejournal.com, 2026-06）
- **次回コアアップデートは7〜9月前後が有力**：May 2026コアアップデート（5/21〜6/2完了）から90日サイクルで次回予測は8〜9月前後。7/6時点での公式発表はなし（searchengineland.com, 2026-07）

### GEO・AI検索の最新動向

- **GEO専門プラットフォームが2026年に15社以上に拡大**：GEO測定・最適化・AI引用モニタリングを専門とするサービス市場が急成長。GEOが独立した専門分野として業界に定着し、測定指標・ツール群の整備が進行中（evertune.ai, 2026）
- **コンテンツの「オリジナルソース性」がAI引用・検索評価の共通軸に**：Google未確認アップデートの観測結果とGEO研究の知見が一致。独自観点・一次情報・実体験が掲載されたコンテンツが引用と検索の両方で評価される傾向が強まっている（seovendor.co / enrichlabs.ai, 2026-07）

---

## [2026-07-01] 調査結果

### 検索トレンド・アルゴリズム変化

- **Google I/O 2026：25年ぶりの検索大改設計**：検索ボックス自体を含む検索体験を全面刷新。AI-first検索体験・Gemini 3.5 Flash搭載AI Mode・バックグラウンドでトピックを監視し続ける「検索エージェント」を発表。ユーザーが検索しなくても情報が届く設計が本格化（Google Blog, 2026-05）
- **AI Overview表示率：約48%で安定期**：全検索の47〜48%にAI生成コンポーネントが含まれる。ヘルスケア・B2B領域では80%超のクエリで表示（statuslabs.com, 2026）
- **March 2026 コアアップデートが近年最大の変動**：トップ3の約80%が入れ替わる激しい変動を記録。May 2026コアアップデートは6/2に完了（searchengineland.com, digitalapplied.com, 2026）
- **June/July 2026 コアアップデート：7/1時点で未発動**：3ヶ月サイクルから6〜7月発動が予測されていたが、本日（7/1）時点では公式確認なし。7〜8月の可能性が高い（almcorp.com, 2026）

### GEO・このメディアへの示唆

- **Google 公式：llms.txt・コンテンツチャンキング・AI向け書き直しは不要**：Googleが公式に「これらの特別対応はGoogle AI機能に不要」と明言。本質SEO（E-E-A-T・独自性・専門家シグナル）が唯一の正攻法と再確認（searchengineland.com, seopress.org, 2026）
- **「検索エージェント」でゼロクリック構造がさらに加速する可能性**：ユーザーが能動的に検索しなくても答えが届く設計が本格化。「引用される設計」の重要性がさらに増す局面

---

## [2026-06-12] 調査結果

### SEO・GEO最新動向

- **Google公式がGEO・AEOをSEOサービスとして正式認定（2026-06-05）**：新ドキュメント「サードパーティSEOツール・サービス・アドバイスに関するGoogleの指針」でGEO・AEOを明示。5/15初版ガイドの方針を公式文書として確定（Search Engine Journal, digitalapplied.com, 2026-06-05）
- **やるべきでないGEO施策が明確化**：「インチキなブランド言及」「Google公認を謳う主張」はGoogleが明示的に警告。市場で売られているGEO施策の大半は「やる必要なし」とGoogleが否定
- **GEO対策の本質は変わらず**：独自性・一次情報・専門家シグナルを持つコンテンツのみ引用対象。このメディアの方針（実体験・検証ベース）と一致

---

## [2026-06-08] 調査結果

### 検索トレンド・アルゴリズム変化

- **June/July 2026 コアアップデート予測**：次回は6〜7月に予想。**トピカルコヒーレンス（主題の一貫性）の比重がさらに増加**見込み。明確な主題軸を持つサイトが優遇され、無関係テーマへの乱投稿はランキング低下リスクが高まる（ALM Corp, 2026-06）
- **Google 公式AIガイド（5月15日発表）のポイント整理**：AEO・GEOは「別戦略ではなくSEOの延長」と公式確認。**「ユニークで非コモディティなコンテンツのみAI引用の対象になる」**とGoogleが明言。AIが自分で要約できる汎用コンテンツは引用されない（Search Engine Journal, 2026-05-15）
- **AI Modeと通常検索の使い分けが定着化**：AI Modeでは従来型順位が存在せず「引用か無か」の2値構造。AI Overview表示率はほぼ横ばい（全検索の47〜48%）で安定期へ

### GEO・このメディアへの示唆

- **トピカルコヒーレンス強化はこのメディアの現状方針（Rシリーズ・Sシリーズの深掘り展開）と合致**。シリーズ記事を継続するほど引用される構造が強まる
- **「非コモディティ性」の強化が急務**：検証ベース・実体験ベースの一次情報比率を意識的に高める。RシリーズはAI解説の汎用記事と見られないよう「実務での使い方」視点を徹底する

---

## [2026-06-01] 調査結果

### 検索トレンド・アルゴリズム変化

- **May–June 2026 コアアップデート完了**（5月21日〜6月4日）：Helpful Content SystemはCoreランキングへの統合が完了済みで、薄いAIコンテンツへのペナルティが継続。コアアップデートの3ヶ月サイクルが定着し、次回は2026年9月前後を想定（Search Engine Land / emfluence.com, 2026）
- **AI Overview内引用の価値が再確認**：AI Overview掲載クエリで1位オーガニックCTRが平均34.5%低下。一方、AI Overview内で引用されたブランドは非引用競合より35%多くのクリックを獲得（前回91%から数値修正）【M-02執筆時ファクトチェック（2026-07-31）：「91%→35%への数値修正」という時系列の話ではなく誤り。Seer Interactive調査（2024年6月〜2025年9月・42組織・オーガニック2510万/有料110万インプレッション分析）による同一調査内の別指標で、オーガニッククリックは35%増・有料クリックは91%増】
- **GEO・AEO・SEOは別軸ではないとGoogle公式が確認（5月ガイド）**：「強いSEO基盤の上にGEO・AEOを重ねる」が全AI検索サーフェスでの可視性獲得に最も効果的
- **トピカルコヒーレンスへの比重が増加**：明確な主題軸を持つサイトが優遇される傾向。無関係テーマへの乱発投稿は評価低下リスク（ALM Corp / ClickRank.ai, 2026-06）

### GEO・AI検索の最新状況（2026年6月）

- **全検索インタラクションの60%以上にAI生成コンポーネントが含まれる**（2026年6月時点）。GEOが「最も重要なデジタルマーケティング施策」として位置づけられる段階に到達（eSEOspace, dojoai.com, 2026）
- **AI経由トラフィックのコンバージョン率がGoogleオーガニックを大幅上回る**：ChatGPT 14.2〜15.9%・Perplexity 10.5%・Claude 最大16.8%（対しGoogleオーガニック 1.76%）。AI流入は「量は少なくても質が高い」構造（LLMrefs.com, 2026）
- **特定のGEO最適化手法でAI検索可視性が最大115%向上**：Georgia Tech・Princeton・Allen Institute for AI の共同研究で、構造・権威・具体性の最適化が引用頻度を大幅に増加させることが実証された（aithinkerlab.com, 2026）【M-02執筆時ファクトチェック（2026-07-31）：上記31行目の「GEO研究、最大40%向上」と同一研究（Princeton/Georgia Tech/Allen Institute for AI/IIT Delhi共同、GEO論文2023年発表・KDD2024、arXiv:2311.09735）。2026-08-03に一次情報（arXiv本文）で再確認：40%は9施策検証の総括値、115%はサイテーション獲得（Cite Sources）という1施策を検索順位5位のページに適用した場合の特定条件下の数値。「5施策平均」という表現は誤りだったため訂正済み。別々の研究ではないため、記事内で混同しないよう注意】
- Google AI Overviewsは全Google検索の47%超に表示（前回3月実測48%からほぼ横ばい）

---

## [2026-05-25] 調査結果

### Google I/O 2026（5月19〜20日）SEO・GEOへの影響

- **AI Modeが10億月間ユーザーを突破**：クエリ数は四半期ごとに倍増。Gemini 3.5 Flashが新デフォルトモデルとしてグローバル展開（Google I/O 2026）
- **AI Mode = 「引用か無か」の2値構造に確定**：AI Modeでは従来型のリンク順位が存在せず、引用されなければ可視性ゼロ。従来型SEOの順位戦略は通用しない（Launchcodex / Search Engine Journal, 2026-05）
- **検索ボックスの25年来最大リニューアル**：マルチモーダル入力（画像・ファイル）対応・AIサジェスト高度化。ユーザーの検索行動が根本から変わる可能性あり
- **GEO・AEO・SEOは別々の最適化ではないとGoogle公式が明言**：「強いSEO基盤の上にGEO・AEOを重ねる」ことが全AIサーフェスでの可視性獲得に最も効果的

### May 2026 コアアップデート詳細

- **2026年2回目のコアアップデート**（年間4回目の確認済みランキングアップデート）：ロールアウトは最大2週間
- **薄いAIコンテンツへの打撃が数値化**：実際の編集監修・専門性シグナルが弱いAI生成コンテンツが多いサイトで、競合ニッチにおいて平均**25〜35%のランキング低下**を記録（QCFixer / Quantifimedia, 2026-05）
- **E-E-A-Tシグナルがさらに強化**：エキスパートシグナルが強いサイトはロールアウト数週間以内に可視的な順位改善を記録（5月前回調査と継続一致）

---

## [2026-05-22] 調査結果

### AI Overview・GEOの最新データ

- **AI Overview表示率が48%に到達**（2026年3月・前回調査40〜60%推計から実測値で確認）：2億ユーザー・200カ国以上・40言語対応
- **オーガニックCTRが61%低下**：AI Overview掲載クエリで1.76%→0.61%（前回調査58%低下からさらに悪化）
- **引用されると逆転**：AI Overview内で引用されたブランドは未引用競合より**91%多くのクリック**を獲得（有料・オーガニック両方）
- **ECは例外**：ECサイトへのAI Overview表示率は4%（ローンチ時29%から大幅低下）。Googleが購入行動には表示を抑制していると見られる
- **AI引用に効くのはコンテンツの深さと読みやすさ**：被リンク・従来の順位シグナルはほぼ無関係。コンテンツ品質と構造が決め手

### このメディアへの応用

- CTR61%低下・引用で91%増のデータは記事内引用データとして強い（34番ポストの深堀り記事に使える）
- AI Overviewに引用されるための条件（深さ・読みやすさ・構造）は現行の記事制作方針と合致している
- 実体験・ニッチ特化・継続投稿という現状の方向性が引用されやすいコンテンツ条件を満たしている

---

## [2026-05-15] 調査結果

### Google 5月アルゴリズム動向・SEO変化

- **May 2026 Googleアップデート**：キーワード依存の評価からコンテンツ品質・ユーザー意図との一致度評価へのシフトを継続強化。コンテンツの深さとユーザー信頼性が焦点
- **E-E-A-Tと専門家主導コンテンツが顕著なランキング改善**：エキスパート信号・E-E-A-Tが強いサイトがロールアウト数週間以内に可視的な順位改善を記録
- **Core Web Vitals 複合スコア評価が定着**：LCP・INP・CLSを個別ではなく合算スコアで評価する方式（3月アップデート以降）が引き続き適用
- **AI生成コンテンツへの精査が強化**：May 2026更新でAI生成素材に対するスパム審査レイヤーが追加。量産型AIコンテンツへの圧力が継続
- **UXシグナルの重要性が上昇**：コンテンツの質と並んでユーザー体験シグナルが順位決定の主要因に
- **3月コアアップデートの余波データ確認**：トップ3の約80%が順位変動、トップ10の90%超がURL交代。変動幅は近年最大級

---

## [2026-05-01] 調査結果

### 検索トレンド・アルゴリズム変化

- **Google 3月2026コアアップデート**：2026-03-27に展開開始。完了まで約2週間。ユーザーにとって関連性が高く満足度の高いコンテンツを適切に表示することが目的
- **3月スパムアップデート**（コアアップデート完了の5日後にリリース）：以下3カテゴリへの取り締まりを強化
  - スケールされたAIコンテンツの乱用
  - 失効ドメインの操作
  - サイトレピュテーション悪用（パラサイトSEO）
- **4月2026コアアップデート**：2026-04-08に展開完了
- **Core Web Vitals統合スコアリング**（3月アップデートで導入）：LCP・INP・CLSを個別評価から**複合スコア**に変更。3指標すべてをクリアするとランキングブーストを獲得。1つでも失敗すると複合的なペナルティ
- コアアップデートの頻度が**年2回から四半期ごと（約3ヶ月おき）**に加速
- **GEO（Generative Engine Optimization）**の台頭：生成AIによる検索結果（AI Overviews等）で自社コンテンツが引用・参照されやすくする最適化手法として注目
- **E-E-A-T**の中でも「Experience（経験）」の重要性が強調。一次情報・著者性・被リンクなどの信頼性構成要素がAI・アルゴリズム双方に評価される
- SEOの目標が「順位を上げる」から「どこで・どのように見つけられるかを設計する」に進化

---

## [2026-05-08] 調査結果

### AI Overviewの普及とCTRへの影響

- **AI Overviewの表示頻度**（2026年1月時点・米国）：全検索の25.8%に表示。月間約20億ユーザーに到達
- **クエリ種別の表示率**：インフォメーショナル39.4%（7語以上のロングクエリは65.9%）、コマーシャル22.2%、トランザクショナル16.5%、ナビゲーショナル12.0%
- **AI OverviewによるオーガニックCTR低下**：最も厳密な調査（6.8万クエリ対象）では相対的に46.7%の低下。ただし2025年12月の1.3%から2026年2月には2.4%へ回復傾向あり
- **1位ページのCTR低下が特に深刻**：AI Overview掲載検索で1位ページのCTRが34.5%減。2位はさらに悪く最大39%減（ユーザーがAI要約で完結するため）
- **AI Overviewに引用されると逆転する**：引用されたサイトは引用されていない競合より35%高いオーガニックCTRを記録
- **AI Overviewの引用構造**：1回答あたり3〜5ソースから引用する形式が定着（特定サイトが独占しない分散型）

### Preferred Sources・GEO・構造的変化

- **Preferred Sources機能が展開開始**：Googleが新たに導入しているユーザー信頼機能。ブランドコンテンツ・ニュースレター・繰り返し訪問がランキング評価に影響
- **Googleが引用しやすいドメイン**：Wikipedia・YouTube・Reddit・Quoraからの引用が多い。プロフェッショナル向けクエリではLinkedInが最多引用
- **GEO vs SEO**：2026年時点でも「強いSEO基盤の上にGEOを重ねる」戦略が最も効果的とされる
- **引用パターンの安定化**：特定のトピックで継続的に権威を示しているサイトほど安定して引用される傾向が定着
- **Gartner予測**：2026年末までにオーガニック検索トラフィックの25%がAIチャットボット・音声アシスタントへシフト

---

## [2026-05-15] 調査結果

### AI Overview・ゼロクリック検索の深刻化

- **AI Overviewの表示頻度が急拡大**：全検索の40〜60%に自動表示（2026年1月時点の25.8%から大幅増）
- **1位ページCTRが58%低下**（前回調査46.7%からさらに悪化）
- **ゼロクリック検索が83%**に到達：検索結果を見てもサイトを訪問しないケースが大多数
- **AI Overview閲覧後に通常結果をクリックするのはわずか8%**
- 逆転現象として、AI Overviewに引用されたサイトは引用されていない競合より35%高いCTRを記録（前回調査と一致・傾向が定着）

---

## [2026-05-18] 調査結果

### AI Mode・ゼロクリック最新データ

- **Google AI Modeでは93%がゼロクリック**（Semrush調査）：AI Overview表示時の83%よりさらに深刻。AI Modeに切り替えたユーザーはほぼ外部サイトに遷移しない
- **全検索の58%がゼロクリックで終了**（推計値）：AI Overview表示時は83%・AI Mode時は93%という段階的な悪化構造
- **AI Overview が200カ国・40言語に展開**：グローバルでゼロクリック問題が普遍化

### GEO戦略・引用される記事の設計

- **GEO未着手のブランドが47%**（2026年時点）：早期参入者が引用ポジションを獲得しやすい段階が続く
- **記事冒頭200語が引用評価の主戦場**：Perplexity・Google AI Overviewなどリアルタイム検索を行うAIエンジンは冒頭コンテンツで引用判断を行う。主要クエリへの直接回答を冒頭200語に配置することがGEOの基本戦略
- **独自データ・一次情報が引用率を高める**：ベンチマーク調査・独自データ・専門家のフレームワークはAIエンジンが引用する理由を持つ。類似コンテンツが多い汎用記事は引用されにくい
- **コンテンツの鮮度が引用評価に影響**：更新なしの古い記事は同テーマの新記事に引用枠を奪われる傾向

### 業種別 AI Overview 表示率

- **B2Bテクノロジー：70%**（最も高い）
- Eコマース：4%（最も低い）
- B2B領域のSEO担当者はGEO対応が特に急務

## [2026-06-08] 調査結果

### 検索トレンド・アルゴリズム変化

- **May 2026コアアップデート正式完了日：2026-06-02 5:40 AM PDT**：ロールアウト期間は11日21時間（5月21日 8:40 AM PDT 〜6月2日）。Search Engine Journalが完了を公式確認（Search Engine Journal, 2026-06）
- **AI Overview引用とオーガニック上位の重複率が17〜38%に急落**：2025年中期は75〜76%だったが2026年初頭に17〜38%まで低下。「SEO上位＝AI引用」という前提が数値で崩れた（ALM Corp, 2026-06）
- **BrightEdge調査：AI引用の89%がオーガニック100位以下から発生**：21〜30位からの引用が400%増加。従来のオーガニック順位シグナルとは独立したAI引用の評価軸が定着（BrightEdge, 2026）【M-02執筆時ファクトチェック（2026-07-31）：brightedge.comの該当ページを直接確認したが同データを発見できず。WebSearch要約も「トップ10位以下89%」「トップ100位以下89%」で内容が矛盾しており信頼できる一次情報に未到達。記事使用不可。今後の再利用時は要再検証】
- **Semrush予測：LLMトラフィックが2027年末までに従来型Googleトラフィックを上回る**：AI経由流入はすでにGoogleオーガニックの8〜9倍のコンバージョン率を記録しており、「量は少なくても質が高い」構造が継続（Semrush / LLMrefs, 2026）

---

## [2026-06-15] 調査結果

### 検索トレンド・AI検索最新データ

- **Google AI Overview月間ユーザーが15億人に到達**（SQ Magazine / Superlines, 2026-06）：インフォメーショナル検索での表示率は30〜45%。従前の47〜48%（全検索対象）との差は測定クエリ範囲の定義の違いによる
- **Ahrefs調査：ChatGPT引用ページの28.3%がGoogleオーガニック検索で可視性ゼロ**（Superlines, 2026-06）：ChatGPT・Gemini・Copilotで引用されているソースの10%未満が同クエリのGoogleオーガニックトップ10入り。BrightEdge調査（89%が100位以下から引用）と別角度で「SEO上位＝AI引用」の前提崩壊を裏付けるデータ
- **LLMトラフィックが2024年初〜2025年半ばに527%急増**（Superlines / Evolv Agency, 2026-06）：月間増加ペースは約1%で継続中。全Webトラフィックに占める割合はまだ0.1%程度だが成長速度は急加速
- **ChatGPT週間アクティブユーザーが2026年初頭に9億人突破**（LLMrefs / 各GEO調査, 2026-06）：AI経由での購買リサーチが従来の検索エンジンを経由しないケースが拡大中。Googleを介さない情報収集行動が定着しつつある
- **AI Overview存在時の全体クリック数が約50%低下**（Superlines複数社調査中央値, 2026-06）：位置1のCTRは15〜35%低下。既存の58〜61%という数値は別調査・別クエリセットの測定値であり、測定手法により数値に幅がある

---

## [2026-06-22] 調査結果

### 検索トレンド・アルゴリズム変化

- **Google公式GEO最適化ガイド公開（Google Search Central）**：「llms.txt・コンテンツチャンキング・特別なスキーマはGEO最適化に不要」とGoogleが明示。標準的なSEOのベストプラクティスと高品質・一次情報ベースのコンテンツが引き続き最も有効なパスであると公式文書で確認（developers.google.com, 2026）
- **AI引用なしでも「ブランド言及」自体に価値**：クリックなしのブランド言及・AI Overview内での引用頻度がセカンダリ成功指標として定着しつつある。引用されても流入がない状況でも権威・認知向上効果があるとの見方が複数の調査会社で確認（authoritytech.io / stackmatix.com, 2026-06）
- **Brandlight調査：AI引用ソースとGoogleトップリンクの重複が70%→20%以下に低下**：AIエンジンが引用するソースとGoogleオーガニック上位の乖離が2025年中期の70%から2026年に20%以下に急落（BrightEdge調査の17〜38%と測定対象・手法の違いはあるが方向性は一致）（Brandlight / LLMrefs.com, 2026-06）
- **June/July 2026コアアップデートが近日実施見込み**：May 2026コアアップデート（5/21〜6/4）完了後、次回は6〜7月に予測。「トピカルコヒーレンス（主題の一貫性）の比重増加」傾向が続いており、無関係テーマへの乱投稿はランキング低下リスクが継続（authoritytech.io / Search Engine Land, 2026-06）

---

## [2026-06-19] 調査結果

### GEO・AI検索の最新動向

- **GEO Conference 2026 開催（6月・チェンマイ）**（geo-conference.com / createwith.com, 2026-06）：GEO が専門カンファレンスを持つ独立した分野として確立。SEO の延長ではなく「AI検索引用最適化」という独自の領域として業界が認識を共有し始めている
- **Google が公式 AI 検索最適化ガイドを公開**（developers.google.com, 2026-06）：「Optimizing for Generative AI Features on Google Search」として Google Search Central に掲載。公式にGEO/AI Overview向けの最適化指針を開発者向けに提供開始
- **LLM はベクトル（関係性）でコンテンツを読む**（enrichlabs.ai / llmrefs.com, 2026-06）：AI検索エンジンは単語ではなく「エンティティ間の関係性」でコンテンツを評価。ブランド・固有名詞・概念の関係性の明示化（エンティティ最適化）が重要になってきた
- **GEO = SEO の追加レイヤー（置き換えではない）**（enrichlabs.ai, 2026-06）：2026年時点で GEO に強いメディアは、従来の SEO 基盤も強い。SEO なしで GEO 単独で戦う戦略は非推奨。「両方やる」が前提
- **Perplexity・Google AI Overview はページの冒頭 200 語で評価**（enrichlabs.ai / rizzoyoung.com, 2026-06）：リアルタイム検索型 AI（Perplexity・AI Overview）はページの冒頭コンテンツを主要評価対象とする。最初の 200 語でメインクエリに直接回答することが引用獲得の主条件

---

## [2026-06-29] 調査結果

### 検索トレンド・アルゴリズム変化

- **Google June/July 2026 コアアップデート：6月末時点で未公式・発表なし**（Search Engine Land / SEJ, 2026-06）：May 2026 コアアップデート（5/21〜6/2完了）から約 90 日サイクルに基づくと、次回は 7〜8 月前後が予測される段階。特別な発表は現時点でなし
- **LLMベース検索の米国デスクトップ検索シェアが約 5.6% に到達**（WSJ, 2025年6月時点）：前年比約 2 倍のペースで成長中。絶対量はまだ小さいが、Google からの流入代替として現実化しつつある

### GEO・AI引用の最新データ

- **LLM 引用の 44.2% がページ冒頭 30% のコンテンツから発生**（position.digital / omnibound.ai, 2026-06）：AI 検索エンジンが冒頭部分（約 600〜800 語相当）を主評価対象とする傾向を新たなデータが裏付け。「冒頭 200 語で直接回答」方針のさらなる根拠
- **コンテンツ形式別の LLM 引用率**（ChatGPT・AI Mode・Perplexity 共通・omnibound.ai, 2026-06）：
  - リスト記事（まとめ・ランキング形式）：21.9%
  - 一般記事：16.7%
  - 製品ページ：13.7%
  - 箇条書き・チェックリスト構造が引用されやすい傾向を複数 LLM で確認
- **特定トピックの ChatGPT 引用：上位 10 ドメインで 46%・上位 30 ドメインで 67% を占有**（omnibound.ai, 2026-06）：引用ポジションの集中化が進んでおり、早期に引用実績を積んだドメインが固定化されやすい構造

---
---

## [2026-06-26] 調査結果

### Google アルゴリズム・スパムアップデート

- **Google June 2026 スパムアップデート（6/24 開始）**（launchcodex.com / digitalapplied.com, 2026-06）：AI Mode・AI Overview での引用操作・購入もスパムポリシーの対象に。「GEO施策」として売られているインチキな引用誘導が明示的に取り締まり対象へ
- **FAQ リッチリザルト、5/7 で終了済み**（searchenginejournal.com, 2026-06）：Search Console には以前の表示が残る場合あり。新規での最適化は不要
- **Search Console に AI パフォーマンスセクション追加（展開中）**：AI Overview・AI Mode 経由のトラフィックを個別に可視化できるレポートが順次公開

### GEO・AI検索の最新指針

- **Google VP「Good SEO is Good GEO」**（digitalapplied.com, 2026-06）：AI Mode・AI Overview は通常の検索と同じコアランキングシステムで動作。GEO 専用の別チャンネルは存在しない。「SEO をやれば GEO も上がる」が公式見解
- **Google 公式：llms.txt・コンテンツチャンキング・AI 専用スキーマは不要**（searchenginejournal.com, 2026-06）：「GEO 施策」として売られている技術的対策の大半を Google が明示的に否定。残る有効な施策は「独自性のあるコンテンツをクロール可能な状態で公開する」のみ

---

---

## [2026-07-03] 調査結果

### GEO・AI 検索の動向

- **前回（6/26）からの新情報なし**：Google「GEO=SEO」・llms.txt 不要・スパムアップデートの方針は継続
- **Google が「非コモディティコンテンツ」の重要性を具体例で強調**（developers.google.com, 2026）：「7 Tips for First-Time Homebuyers」（コモディティ）vs「なぜ検査を省いて節約できたか：下水管の中を見た話」（非コモディティ）という対比例を公式ガイドに掲載。「独自の体験・視点がないコンテンツは AI に引用されない」がより明確に
- **Google 検索エージェントの登場**（Google I/O 2026）：ユーザーが検索しなくてもバックグラウンドでトピックを監視する機能。従来の「検索して訪問する」導線がさらに変化する可能性

---

## 検索トレンド・アルゴリズム変化

## [2026-07-20] 調査結果

### 検索トレンド・アルゴリズム変化
- **Google公式（2026-07-09）：小規模コアアップデートが事前発表なしで継続的にロールアウトする方針を確認**：特定の named update なしに常時変動する形態が2026年の標準設計として定着。ランキング変動の原因を「何かのアップデート」と特定することが困難になった（authoritytech.io, 2026-07-09）
- **Google July 11-12 未確認ランキング変動**：Semrush Sensor・Sistrixが7月11〜12日に高水準の変動を記録。Google公式発表なし。AI Overviewおよび AI Mode の継続的な拡張テストに連動した変動として観測（seroundtable.com / josephcharnin.com, 2026-07）
- **Search Console「ジェネレーティブAIパフォーマンスレポート」が追加地域に展開（2026-07-09）**：2026-06-03に英国先行公開されていたAI専用パフォーマンスレポートが、インドおよび追加地域へ展開を拡大。AI Overview・AI Mode・Discoverの生成AI機能内URLのインプレッション（クリックデータは未実装）を個別計測可能（seroundtable.com / developers.google.com, 2026-07）
- **Search Consoleに「AI検索機能への掲載オプトアウト」トグルを追加**：サイトオーナーがAI Overview・AI Mode・DiscoverのAI機能への掲載有無を選択制御できる新機能（developers.google.com, 2026）

### GEO・AI検索の動向
- **米国GEO市場：2026年に3億6540万ドル規模・CAGR 42.9%**：GEO専業サービス市場が独立した高成長市場として数値計測可能な規模に到達（市場調査複数社, 2026）
- **AI引用率を高めるコンテンツ手法が数値化**：引用・出典付きの文章（+27.8%）・統計データの追加（+25.9%）・ソースの明示（+24.9%）がAIエンジンの引用率を高める最も効果的な施策として実証された（GEO研究データ / omnibound.ai, 2026）
- **GEO向けスキーママークアップ有効5タイプが整理**：Article・Organization・FAQ・HowTo・Breadcrumbがアルゴリズムのコンテンツ構造解析に有効。GEO実装チェックリストの標準項目として業界に定着しつつある（searchengineland.com, 2026）

（定期リサーチで随時追記）

---

## 注目キーワード・検索意図の変化

（定期リサーチで随時追記）

---

## 競合メディアの動き

（定期リサーチで随時追記）

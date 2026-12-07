# 材料シート：新規no.100 AIからの流入はどれくらい？GA4とSearch Consoleで見る（ai-traffic-ga4-search-console）

> 2026-12-05 22〜23時台に作成。1位の決め直しは`operations/theme-candidates-2026-12-05-copy-growing.md`（バックログD-65）。
> **執筆側はこのシートの事実だけを使う。ここに無い数字・仕様は書かない。**足りない数字は「未計測」と書き、推測で埋めない。
> 本文に出すのは読者の役に立つ実物だけ。日付・ファイル名・コミットは本文に出さない。

## 1. 記事の芯（仮）

- 問い：自分のブログ・サイトに、AIからどれくらい人が来ているか。どこで見ればよいか
- 答え（仮）：**AIからの流入は2つに分かれ、見る場所が違う。**ChatGPT・Gemini・PerplexityなどのAIから来た人はGA4のチャネル「AI Assistant」で見る。GoogleのAI検索（AIによる概要・AIモード）から来た人はGA4では通常の検索（google / organic）に混ざるので、Search Consoleの生成AIレポートで見る。**小さなブログでは、Google側のほうがずっと多いこともある**（このサイトは同じ3か月でGA4のAI Assistant 2回・Search Consoleの生成AIレポート14クリック）
- 読者：個人ブログ・会社サイトの担当で、「AI検索から人が来ているのか」「GA4のどこを見ればいいのか」を知りたい人。GA4の基本画面は開いたことがある
- 種類：AI動向（SEO記事）。題にClaude・ChatGPTの名前を入れない

## 2. この環境の実物（2026-12-05 22時台・CCが実ChromeでGA4を開いて確認）

### 2-1. GA4「トラフィック獲得」（プロパティ：AIコンテンツ運用ノート）

- 画面の場所：左メニュー「レポート」→このプロパティでは「ビジネス目標」＞「見込み顧客の発掘」＞「トラフィック獲得」（コレクションの構成でメニュー名が変わる。標準は「ライフサイクル」＞「集客」＞「トラフィック獲得」＝**本文に書く前に、どちらの表記で書くか決める**）
- 表の左上の項目（ディメンション）の切り替え：「セッションのメインのチャネル グループ（デフォルト チャネル グループ）」「セッションの参照元 / メディア」「セッションの参照元」ほか
- **チャネル名は日本語の画面でも英語のまま「AI Assistant」と出る**（公式ヘルプの日本語版は「AI アシスタント」と訳している）

| 期間 | セッション合計 | チャネル別 |
|---|---|---|
| 年初から（2026/01/01〜12/04） | 941 | Organic Search 632／Direct 257／Organic Social 49／**AI Assistant 2**／Referral 1／Unassigned 1 |
| 過去28日（11/07〜12/04） | 248 | Organic Search・Direct・Organic Social・Referral・Unassigned（**AI Assistantの行は出ない＝0**） |

- AI Assistantの2回の中身（参照元 / メディア）：**`gemini.google.com / ai-assistant` 1**（11月上旬）・**`perplexity.ai / ai-assistant` 1**（9月下旬）。2回ともエンゲージメントあり・平均エンゲージメント時間1分07秒
- `chatgpt`・`copilot`で表を絞り込むと0件（年初から）
- ⚠️ 一部の解説記事は「PerplexityはAI Assistantに入らない」と書いているが、**このサイトでは`perplexity.ai / ai-assistant`に分類されていた**。ヘルプの本文に挙がっているAIは例だけ（2026-12-07 別のレビュー役の指摘：同じページに「デフォルト チャネル グループの参照元とカテゴリ」のスプレッドシートへのリンクがあり、AIの分類が入っているかは未確認＝「全リストを公開していない」とは書かない）＝本文では「このサイトではPerplexityも入っていた」と観測として書く
- 参照元の上位（年初から）：google / organic 528・(direct) / (none) 257・yahoo / organic 71・t.co / referral 49・bing / organic 29

### 2-2. Search Consoleの生成AIレポート（no.65改稿の材料・`ai-overview-check-method-facts.md` 2-1）

- 3か月（2026/09/03〜12/02）：**合計クリック数14／合計表示回数705／平均CTR 2%**
- 画像は`images/img_0065_03.png`（no.65に掲載済み・WPメディア1345）
- 通常の検索結果のパフォーマンス（同じ3か月）：クリック292／表示8,410
- ⚠️ 生成AIレポートのクリックが通常の検索のクリック（292）に含まれるかは、公式の原文で確かめていない＝「292のうち14」とは書かない

### 2-3. 同じ3か月で並べる（この記事の一手）

| 来た道 | 見る場所 | このサイトの3か月 |
|---|---|---|
| ChatGPT・Gemini・PerplexityなどのAI | GA4のAI Assistant | **2セッション** |
| GoogleのAIによる概要・AIモード | Search Consoleの生成AIレポート | **14クリック** |

- ⚠️ 単位が違う（GA4はセッション＝訪問の回数、Search Consoleはクリック）。並べて「どちらが多いか」の目安にするだけで、足し算はしない
- GA4の2回は9月下旬と11月上旬で、2回とも上の3か月に入る

## 3. 公式の一次情報

### 3-1. Googleアナリティクス ヘルプ「デフォルト チャネル グループ」（2026-12-05 22時台に実Chromeで確認）

- 英語：https://support.google.com/analytics/answer/9756891?hl=en ／日本語：https://support.google.com/analytics/answer/9756891?hl=ja （**本文のリンクは日本語版**）
- 説明（日本語版・原文）：「AI アシスタントは、ChatGPT、Gemini、Deepseek、Copilot、Grok などのソースからユーザーがサイトにアクセスする際のチャネルです。Google の AI による概要と AI モードは除外されます。」
- 英語の原文：`AI Assistant is the channel by which users arrive at your site from sources like ChatGPT, Gemini, Deepseek, Copilot, or Grok. It excludes Google’s AI Overviews and AI Mode.`
- 条件（日本語版・原文）：「メディアが「ai-assistant」と完全に一致」「参照 URL が AI アシスタントのリストと一致する場合、メディアは「ai-assistant」に設定され、キャンペーンは「（ai-assistant）」に設定されます。」
- **オーガニック検索の説明（日本語版・原文・2026-12-07にCCが実Chromeで確認・GPTレビューの指摘から）：「ユーザーがオーガニック検索結果で広告以外のリンクを介してサイト / アプリにアクセスする際のチャネルです。Google の AI による概要と AI モードも含まれます。」**＝GoogleのAI検索から来た人はGA4のオーガニック検索に入る（公式の明記）
- 「メインのチャネル グループ」はプロパティごとに変えられる（原文：「メインのチャネル グループはいつでも変更できます。これは、プロパティの編集可能なデフォルト チャネル グループとして機能しています。」）。デフォルト チャネル グループは編集できない＝手順は「セッションのデフォルト チャネル グループ」で書く（GA4の項目の一覧にあることは12/05に画面で確認）
- オーガニック検索の条件：「参照元 - 一致 - [SOURCE_CATEGORY_SEARCH] に記載されている検索サイトのリスト または メディア - 完全一致 - organic」
- ⚠️ **AI Assistantのチャネルがいつ加わったかは、Googleの原文で確かめていない**（解説記事は2026年5月13日・6月7日と割れている）＝本文に日付を書かない。「いまは標準で入っている」とだけ書く
- ⚠️ 過去のデータにさかのぼって分類されるかも未確認＝書かない

### 3-2. Search Console（no.65の材料シート3節から）

- 生成AIレポートに入るのは、Google検索のAIによる概要とAIモード。Geminiアプリ・Search Labs・Google検索以外は入らない
- 公式ブログ（2026年12月）：生成AIレポートにクリック数と平均CTRが加わった（https://developers.google.com/search/blog/2026/12/search-generative-ai-insights?hl=ja）
- 入口（no.65の本文37〜45行目・12/4のスクリーンショットで確認済みの表記）：①検索パフォーマンスのグラフの下にあるバナーの「レポートを開く」②左メニューの「検索パフォーマンス」を開いて出てくる「生成 AI」。検索パフォーマンスの上に並ぶタブの中には無い

### 3-3. 使わないもの

- OpenAIの「ChatGPTの検索結果のリンクには`utm_source=chatgpt.com`が付く」：パブリッシャー向けFAQ（help.openai.com/en/articles/12627856）が12/05時点で「ChatGPT Atlas retirement」のページへ転送され、原文を確かめられなかった＝書かない

## 4. 検索の上位（2026-12-05 22時台・Google「AI 流入 GA4」・実Chrome）

| 順位 | 題 | ドメイン |
|---|---|---|
| 1 | GA4で生成AIからの流入数を確認する方法 | blog.siteanatomy.com（12/04） |
| 2 | AI検索からのサイト流入推移は？GA4で2025年までのデータを… | kwm.co.jp |
| 3 | 生成AIツールからの流入計測が自動に！GA4に「AI Assistant」… | seohacks.net |
| 4 | GA4でAIからのサイト流入を見る方法｜探索＆Looker Studio | border-haze.co.jp |
| 5 | ChatGPT・AI検索からの流入を GA4 で測る方法｜参照元の… | pref.co.jp |

- 1位の見出しの並び（読まれている型）：AIからの流入には2種類（チャットツールから／検索エンジンのAI機能）→GA4で確かめる手順（標準レポート／探索）→注意点（(not set)・referralへの分散）→自社ツールの紹介
- 1位は「検索エンジンのAI機能からの流入は、GA4では通常の検索と区別がつかず計測できない」で止まる。**Search Consoleの生成AIレポートで見られること（12月からクリック数も）を書いていない**
- 上位に無い一手：①Google側はSearch Consoleで見る、まで手順をつなぐ ②小さなブログの実数で、2つを並べる（GA4 2回／Search Console 14クリック）③このサイトではPerplexityもAI Assistantに入っていた

## 5. 既存記事との重なり

| 記事 | 扱っていること | この記事との違い |
|---|---|---|
| no.65「AI Overviewの確認方法。管理画面と検索画面の2つで見る」（12/05改稿） | Search Consoleの生成AIレポートの開き方・分からないこと・検索画面で引用元を見る・出さない設定 | **Search Consoleの開き方はno.65へリンクで渡す**。この記事の主役はGA4で何が見えて何が見えないか |
| `ai-search-homepage-check`「AI検索対策はホームページの何を直す？」 | AIが読みに来るときの支障の点検 | 流入の数え方ではない |
| `geo-ai-citation-difference`・`chatgpt-ads-ai-search-geo`・`blog-owakon-ai-search` | GEO・ChatGPT広告・ブログの需要 | GA4の見方は無い（grep：GA4・アナリティクスの語は0件） |

## 6. 需要（Googleサジェスト・2語まで）

- 11/25：`ai 流入`10（ga4／サーチコンソール／google アナリティクス）・`ga4 ai`10（からの流入／分析）・`chatgpt 流入`1・`ai検索 流入`0
- 題とKWは「AI 流入」「GA4」の語彙で決める（言い換えない）

## 7. まだ無いもの（本人にしか答えられない・未計測）

- 本人がGA4を普段どれくらい見ているか（記事の体験の量に関わる。無ければ体験は「確かめた結果」だけにする）
- 画像：GA4のチャネル表（AI Assistant 2の行）を撮るか＝構成案の確定後にCCがChrome拡張の`zoom`で撮る（no.65と同じ方法）

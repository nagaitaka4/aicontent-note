---
no: 100
series:
series_no:
title: AI流入をGA4で見る方法。GoogleのAI検索はサーチコンソールで
date: 2026-12-07
url: https://aicontent-note.com/ai-traffic-ga4-search-console/
slug: ai-traffic-ga4-search-console
status: draft
description: AI流入は、どこから来たかで見る場所が違います。ChatGPTやGeminiなどから来た人はGA4の「AI Assistant」、GoogleのAI検索から来た人はSearch Consoleの生成AIレポートで見ます。GA4の手順と、私のブログの3か月の数字もまとめました。
eyecatch: eyecatch_0100.png
eyecatch_alt: 青緑の地に「GA4＋サーチコンソール」のリボンと「AI流入は2か所で見る」の大きな2行、「手順つき」の丸いバッジを置き、左に吹き出しと検索欄からの矢印、右にグラフの窓と虫めがねを描いたイラスト
category: AIとコンテンツの実務
tags: AI検索,GA4,Search Console,AI Overview,アクセス解析
ui_labels: AI Assistant,トラフィック獲得
---

# AI流入をGA4で見る方法。GoogleのAI検索はサーチコンソールで

AI流入は、どのAIから来たかで見る場所が違います。
==ChatGPTやGeminiからはGA4の「AI Assistant」、GoogleのAI検索からはSearch Console==で見ます。
私のブログでは、同じ3か月でAIのサービスからの訪問が2回、GoogleのAI検索のクリックが14回でした。

【インフォ】<br>
GoogleのAI検索：AIによる概要（AI Overview）とAIモード<br>
Search Console（サーチコンソール）：検索での表示とクリックを見る画面

---

## AI流入は、どこから来たかで見る場所が違う

==GoogleのAI検索から来た人は、GA4ではふつうの検索（オーガニック検索）に含まれます==。
そのため、GA4の「AI Assistant」だけでは全部を数えられません。

| 来た道 | 例 | 見る場所 |
|---|---|---|
| **AIのサービス** | ChatGPT・Gemini・Copilotなど | ==GA4の「AI Assistant」== |
| **GoogleのAI検索** | AIによる概要・AIモード | ==Search Consoleの生成AIレポート== |

[Googleアナリティクスのヘルプ](https://support.google.com/analytics/answer/9756891?hl=ja)には、AI Assistantの例が挙がっています。
ChatGPT・Gemini・Deepseek・Copilot・Grokです。
そのうえで、GoogleのAI検索から来た人はAI Assistantに入らない、と書かれています。

【本】<br>
「Google の AI による概要と AI モードは除外されます。」

同じGoogleでも、Geminiから来た人はGA4のAI Assistantで数えます。

---

＼　ブログ更新が止まっている・記事運用を任せたい方へ　／
企画から執筆・公開まで、まるごとお任せください。お気軽にご相談を。

[お問い合わせフォームはこちら](https://aicontent-note.com/contact/)

---

## GA4でAI流入を見る手順

GA4には、AIのサービスからの訪問をまとめた「AI Assistant」という分類（チャネル）があります。
日本語の画面でも、名前は英語のまま出ます（ヘルプの訳は「AI アシスタント」）。

1. 左のメニューの「レポート」から「トラフィック獲得」を開く（標準は「ライフサイクル」＞「集客」の中。サイトによっては「ビジネス目標」＞「見込み顧客の発掘」の中）<br>
2. 右上で、期間を長めにする（例：過去90日）<br>
3. 表の左上の項目を「セッションのデフォルト チャネル グループ」にする<br>
4. 表の上の検索欄に「AI Assistant」と入れ、「セッション」（訪問の回数）を見る

【メモ】<br>
最初に出る「メインのチャネル グループ」は、サイトごとに組み替えられます。<br>
Googleの標準の分け方は「デフォルト」のほうです。

![GA4のトラフィック獲得の表で、項目を「セッションのデフォルト チャネル グループ」にし、検索欄に「AI Assistant」と入れて、AI Assistantの行のセッションが2と出ているスクリーンショット](https://aicontent-note.com/wp-content/uploads/2026/12/img_0100_01.png "手順3と4で見る場所。私のブログの2026年9月3日〜12月2日は、AI Assistantのセッションが2回")

### どのAIから来たかを見る

1. 表の左上の項目を「セッションの参照元 / メディア」（どこから、どんな経路で来たか）に変える<br>
2. 検索欄で「ai-assistant」に絞り込む

`gemini.google.com / ai-assistant`のように、前半の名前でどのAIか分かります。

### 「AI Assistant」の行が見つからないとき

AI Assistantに分類された訪問がなければ、行そのものが出ません。
私のブログも、過去28日では行がなく、期間を広げると2回出てきました。

ただし、==行がないことは、AIから誰も来ていないという意味ではありません==。
ヘルプによると、AI Assistantに入るのは、来る前のページのURLがAIのサービスのリストに合う訪問です。
リストに無いAIから来た訪問は、AI Assistantには入りません。

---

## GoogleのAI検索から来た人は、Search Consoleで見る

生成AIレポートでは、GoogleのAI検索からのクリック数・表示回数・クリック率が見られます。

1. 左メニューの「検索パフォーマンス」を開き、出てくる「生成 AI」を押す<br>
2. 期間をGA4と同じにする<br>
3. グラフの上に出る「合計クリック数」を見る

検索パフォーマンスのグラフの下にあるバナーの「レポートを開く」からも入れます。

どのキーワードで出たかは、このレポートでは分かりません。
検索画面での確かめ方は、「[AI Overviewの確認方法。管理画面と検索画面の2つで見る](https://aicontent-note.com/ai-overview-check-method/)」にまとめました。

---

## 私のブログで2つを並べた結果

同じ3か月（2026年9月3日〜12月2日）で、次の数字が出ました。

| 来た道 | 見た場所 | 3か月の結果 |
|---|---|---|
| **AIのサービス** | GA4の「AI Assistant」 | **2回**（セッション） |
| **GoogleのAI検索** | Search Consoleの生成AIレポート | ==14回==（クリック） |

【メモ】<br>
GA4は訪問の回数、Search Consoleはクリックの回数で、数え方が違います。<br>
足し合わせず、別々に見ます。

GA4のAI Assistantだけを見ていたら、==GoogleのAI検索からの14回のクリックには気づけませんでした==。
GA4の2回の中身は、GeminiとPerplexityが1回ずつです。

AI検索に向けてホームページの何を直すかは、こちらにまとめました。
「[AI検索対策はホームページの何を直す？無料の診断ツール2つで測った](https://aicontent-note.com/ai-search-homepage-check/)」

---

＼　ブログ更新が止まっている・記事運用を任せたい方へ　／
企画から執筆・公開まで、まるごとお任せください。お気軽にご相談を。

[お問い合わせフォームはこちら](https://aicontent-note.com/contact/)

---

**関連記事**
・[AI Overviewの確認方法。管理画面と検索画面の2つで見る](https://aicontent-note.com/ai-overview-check-method/)<br>
・[AI検索対策はホームページの何を直す？無料の診断ツール2つで測った](https://aicontent-note.com/ai-search-homepage-check/)<br>
・[AI検索で引用される記事とされない記事の違いをGEOで読み解く](https://aicontent-note.com/geo-ai-citation-difference/)

# 記事MDファイル作成ワークフロー

## 概要

公開済み記事をMarkdownファイルとしてリポジトリに保存するための手順。
このファイルに基づいてClaudeが記事MDファイルを作成する。

---

## 保存先

```
articles/
```

---

## ファイル命名規則

- 記事のURLスラッグをそのまま使用する
- 例：`https://aicontent-note.com/ai-content-cost-effectiveness/` → `ai-content-cost-effectiveness.md`

---

## フロントマター構造

```
---
no: [メディア全体での記事番号（公開順）]
series: [シリーズ名。なければ省略]
series_no: [シリーズ内の番号。なければ省略]
title: [記事タイトル]
date: [公開日 YYYY-MM-DD形式]
url: [記事URL]
slug: [URLスラッグ（url末尾のパス部分）]
status: [published / draft]
meta_description: [検索結果に表示されるディスクリプション（120〜140文字、メインキーワード含む）]
eyecatch_alt: [アイキャッチ画像の代替テキスト（画像の内容を説明、キーワードを含む）]
category: [カテゴリー名（日本語）]
tags: [タグ1, タグ2, タグ3]
eyecatch: [eyecatch_XXXX.png]
---
```

### カテゴリー一覧

| カテゴリー名 | スラッグ | 対象記事 |
|---|---|---|
| AIとコンテンツの実務 | `ai-content-practice` | AIツール・実務ノウハウ系 |
| AIコンテンツ運用検証 | `ai-content-verification` | 副業検証シリーズ・検証記事 |
| 継続できる運用設計 | `sustainable-operation` | 運用の仕組み・継続方法系 |
| 費用対効果と現実 | `cost-effectiveness` | コスト・費用対効果系 |

### タグについて
- タグ名（日本語）で記述する
- WordPress投稿時にそのまま使用する
- スラッグはWordPress側で自動生成される（手動設定も可）

### シリーズ一覧

| series値 | 内容 | 設計方針 |
|---|---|---|
| side-business | 副業検証シリーズ | 実況型（計画型ではない） |

※ 新シリーズが追加されたらこの表に追記する。
※ side-businessシリーズは「実況型」で設計。計画の変更・失敗・方針修正もそのまま記録する。

---

## 本文構造

- H1 → `#`
- H2 → `##`
- H3 → `###`
- 記事本文のみ。サイドバー・ナビ・フッターは含めない。

---

## WordPressへの投稿手順

VSCodeのMarkdownファイルをそのままWordPressに貼り付けても見出しや改行が反映されない。以下の手順でコピーする。

```
① VSCodeでmdファイルを開く
② 右上のプレビューアイコンをクリック（または Cmd + Shift + V）
③ プレビュー画面で Cmd + A → Cmd + C
④ WordPressの新規投稿画面にペースト
```

プレビュー画面はMarkdownをHTMLとして表示しているため、H1/H2/H3・改行がそのまま反映される。プラグイン不要。

---

## WordPress入稿時の追加作業

貼り付け後、以下を必ず行う。

### メタディスクリプションの入力
編集画面を下にスクロール →「SEO SIMPLE PACK設定」→「このページのディスクリプション」に入力する。
MDファイルの `meta_description` の内容をそのままコピーして貼り付ける。

- タイトルタグ：空欄でOK（記事タイトルが自動で使われる）
- og:image：空欄でOK（アイキャッチ画像が自動で使われる）

### アイキャッチ画像のalt属性入力
アイキャッチ画像をメディアライブラリから選択する際、「代替テキスト」欄に入力する。
MDファイルの `eyecatch_alt` の内容をそのままコピーして貼り付ける。

### フロントマターへの追記ルール
記事MDファイルには以下を必ず記載する。

| フィールド | 内容 |
|---|---|
| `meta_description` | 検索結果に表示されるディスクリプション（120〜140文字） |
| `eyecatch_alt` | アイキャッチ画像の代替テキスト（キーワードを含む説明） |

---

## 作成手順

1. ユーザーから記事URLを受け取る
2. URLから記事全文・公開日を取得する
3. メディア全体の記事番号（`no`）を確認する（直前に作成したファイルの `no` + 1）
4. シリーズに該当する場合は `series` と `series_no` を付与する
5. フロントマターを作成する
6. 本文をMarkdown形式に変換する（H1/H2/H3構造を維持）
7. `articles/` 配下にファイルを保存する

---

## 記事公開時のチェックリスト

記事を公開したら、以下を必ず実行する。

1. **MDファイルのフロントマター更新**：`status: draft` → `status: published`
2. **作成済み記事一覧に追記**：下のテーブルに追加
3. ~~GitHub issue #2（記事テーマ設計）を更新~~（2026-11-12 廃止・issueはクローズ＝もう見ていない〔ユーザー〕。公開本数はこのファイルの一覧が正）

---

## 作成済み記事一覧

※ このテーブルは「公開した事実」の記録。未公開・予定は記載しない。

| no | series | series_no | ファイル名 | 公開日 |
|---|---|---|---|---|
| 1 | - | - | ai-content-cost-effectiveness.md | 2026-02-06 |
| 2 | side-business | 1 | ai-webwriting-verification-01.md | 2026-02-17 |
| 3 | side-business | 2 | ai-webwriting-verification-02.md | 2026-03-02 |
| 4 | side-business | 3 | ai-webwriting-verification-03.md | 2026-03-16 |
| 5 | - | - | ai-writing-claude-setup.md | 2026-03-17 |
| 6 | side-business | 4 | ai-webwriting-verification-04.md | 2026-03-22 |
| 7 | - | - | content-operation-system.md | 2026-04-02 |
| 8 | side-business | 5 | ai-webwriting-verification-05.md | 2026-04-03 |
| 9 | - | - | claude-code-introduction.md | 2026-04-07 |
| 10 | - | - | swell-seo-settings.md | 2026-04-09 |
| 11 | - | - | ai-writing-tool-comparison.md | 2026-04-15 |
| 12 | side-business | 6 | ai-webwriting-verification-06.md | 2026-04-16 |
| 13 | - | - | ai-article-quality-check.md | 2026-04-22 |
| 14 | cc-writer | 1 | claude-code-compatible-jobs.md | 2026-04-23 |
| 15 | side-business | 7 | ai-webwriting-verification-07.md | 2026-04-24 |
| 16 | cc-writer | 2 | claude-code-article-structure.md | 2026-04-27 |
| 17 | cc-writer | 3 | claude-code-writing-rewrite.md | 2026-04-27 |
| 18 | cc-writer | 4 | claude-code-entry-publish.md | 2026-04-28 |
| 19 | cc-writer | 5 | claude-code-limitations.md | 2026-05-04 |
| 20 | - | - | blog-update-outsource-timing.md | 2026-05-07 |
| 21 | - | - | claude-code-glossary-beginners.md | 2026-05-11 |
| 22 | - | - | claude-code-rate-limit-update.md | 2026-05-13 |
| 23 | - | - | ai-content-operation-results-timeline.md | 2026-05-14 |
| 24 | - | - | blog-not-needed-message.md | 2026-05-18 |
| 25 | - | - | claude-code-desktop-renewal.md | 2026-05-23 |
| 26 | - | - | content-operation-outsource-what-is.md | 2026-05-27 |
| 27 | - | - | claude-subscription-change-june-2026.md | 2026-05-28 |
| 28 | ai-ops-basics | 1 | prompt-design-basics.md | 2026-05-29 |
| 29 | - | - | claude-opus-4-8-honesty.md | 2026-06-01 |
| 30 | ai-ops-basics | 2 | context-design-basics.md | 2026-06-02 |
| 31 | ai-ops-basics | 3 | token-design-basics.md | 2026-06-04 |
| 32 | - | - | in-house-vs-outsource-cost.md | 2026-06-04 |
| 33 | side-business | 8 | ai-webwriting-verification-08.md | 2026-06-08 |
| 34 | - | - | ai-content-operation-experience.md | 2026-06-09 |
| 35 | ai-ops-basics | 4 | markdown-basics.md | 2026-06-10 |
| 36 | - | - | claude-fable-5.md | 2026-06-12 |
| 37 | - | - | ai-article-structure-h1.md | 2026-06-17 |
| 38 | - | - | ai-composition-operation-flow.md | 2026-06-19 |
| 40 | - | - | blog-outsource-pricing-guide.md | 2026-06-23 |
| 41 | ai-ops-basics | 5 | directory-structure-basics.md | 2026-06-25 |
| 42 | - | - | mercari-ai-listing.md | 2026-06-29 |
| 43 | - | - | geo-ng-practices.md | 2026-06-30 |
| 44 | ai-ops-basics | 6 | git-basics.md | 2026-07-01 |
| 45 | ai-ops-basics | 7 | readme-basics.md | 2026-07-07 |
| 46 | - | - | internal-link-guide.md | 2026-07-09 |
| 47 | ai-ops-basics | 8 | template-basics.md | 2026-07-14 |
| 48 | task-fit | 1 | claude-code-task-fit.md | 2026-07-17 |
| 49 | task-fit | 2 | claude-code-lawyer-case-management.md | 2026-07-22 |
| 50 | - | - | content-outsource-price-polarization.md | 2026-07-23 |
| 51 | - | - | ai-webwriting-50-honest-review.md | 2026-07-25 |
| 53 | task-fit | 3 | claude-code-labor-consultant-rules-agreement.md | 2026-07-30 |
| 54 | - | - | geo-ai-citation-difference.md | 2026-08-03 |
| 55 | ai-ops-basics | 9 | rule-file-basics.md | 2026-08-04 |
| 56 | - | - | chatgpt-work-claude-code-comparison.md | 2026-08-06 |
| 57 | - | - | search-console-crawled-not-indexed.md | 2026-08-14 |
| 58 | - | - | claude-cowork-usage-data.md | 2026-08-14 |
| 59 | - | - | chatgpt-free-paid-difference.md | 2026-08-19（2026-11-12 全面改稿・URL維持） |
| 60 | - | - | llms-txt-geo-effect.md | 2026-08-20 |
| 61 | ai-ops-basics | 10 | ai-information-organization.md | 2026-08-25 |
| 62 | ai-ops-basics | 11 | ai-work-environment-setup.md | 2026-08-26 |
| 63 | - | - | chatgpt-ads-ai-search-geo.md | 2026-08-28 |
| 64 | - | - | blog-operation-automation-limit.md | 2026-09-02 |
| 65 | - | - | ai-overview-check-method.md | 2026-09-04 |
| 66 | - | - | claude-code-dynamic-workflows-article-check.md | 2026-09-10 |
| 67 | - | - | blog-half-year-ai-article-results.md | 2026-09-15 |
| 68 | - | - | logo-plagiarism-how-far-ai-copyright-font.md | 2026-09-17 |
| 69 | - | - | ai-how-to-use-10-questions.md | 2026-09-18 |
| 70 | - | - | claude-company-data-training.md | 2026-09-22 |
| 71 | - | - | claude-code-permission-modes.md | 2026-09-30 |
| 72 | - | - | chatgpt-claude-division-of-work.md | 2026-10-01 |
| 73 | - | - | claude-chat-cowork-code-difference.md | 2026-10-06 |
| 74 | - | - | claude-code-company-introduction-no-it-staff.md | 2026-10-13 |
| 75 | - | - | ai-hallucination-where-it-happens.md | 2026-10-20 |
| 76 | - | - | claude-code-conversation-history.md | 2026-10-23 |
| 77 | - | - | claude-code-wordpress-posting.md | 2026-10-28 |
| 78 | - | - | ai-like-writing-features-fix.md | 2026-11-02 |
| 79 | - | - | agent-skills-how-to-create.md | 2026-11-06 |
| 80 | - | - | ai-sns-posting-continue.md | 2026-11-10 |
| 81 | - | - | chatgpt-training-opt-out.md | 2026-11-11 |
| 82 | - | - | blog-eyecatch-ai-how-to.md | 2026-11-12 |
| 83 | - | - | blog-owakon-ai-search.md | 2026-11-13 |
| 84 | - | - | ai-search-homepage-check.md | 2026-11-13 |
| 85 | - | - | ai-article-review-how-to.md | 2026-11-17 |
| 86 | - | - | ai-voice-input-instructions.md | 2026-11-17 |
| 87 | - | - | prompt-markdown.md | 2026-11-18 |
| 88 | - | - | ai-thinking-ability-decline.md | 2026-11-18 |
| 89 | - | - | ai-image-remove-ai-look.md | 2026-11-19 |
| 90 | - | - | ai-writer-job-future.md | 2026-11-19 |
| 91 | - | - | ai-productivity-bottleneck.md | 2026-11-24 |
| 92 | - | - | ai-yesman-sycophancy.md | 2026-11-24 |
| 93 | - | - | ai-scheduled-tasks-overnight.md | 2026-11-25 |
| 94 | - | - | blog-rewrite-ai.md | 2026-11-27 |
| 95 | - | - | vibe-coding-risks.md | 2026-12-01 |
| 96 | - | - | ai-character-count.md | 2026-12-01 |
| 97 | - | - | ai-writing-draft-edit.md | 2026-12-02 |
| 98 | - | - | blog-title-ai.md | 2026-12-03 |
| 99 | - | - | ai-repeat-same-mistake.md | 2026-12-04 |
| 100 | - | - | ai-traffic-ga4-search-console.md | 2026-12-08 |
| 101 | - | - | claude-usage-limit-reset.md | 2026-12-08 |
| 102 | - | - | claude-code-handoff-file.md | 2026-12-10 |
| 103 | - | - | ai-rules-too-long.md | 2026-12-11 |
| 105 | - | - | ai-completion-report-check.md | 2026-12-14 |
| 106 | - | - | ai-answer-too-long.md | 2026-12-14 |
| 107 | - | - | ai-blog-topic-check.md | 2026-12-16 |
| 108 | - | - | ai-habits-not-fixed.md | 2026-12-21 |
| 109 | - | - | ai-back-and-forth.md | 2026-12-22 |
| 110 | - | - | chatgpt-image-text-fix.md | 2026-12-25 |
| 111 | - | - | ai-design-prompt-styles.md | 2026-12-25 |

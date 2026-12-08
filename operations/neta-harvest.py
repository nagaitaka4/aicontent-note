#!/usr/bin/env python3
"""ネタの拾い出し：Claude Codeの会話ログから、ユーザー本人の発言だけを日付順に出す。

記事のネタ（突っ込み・悩み・手が止まった所・時間がかかった所・何度も言っていること・
ルールが守れないこと・AIの癖）を、インタビューなしで集めるための道具。
ここでは「拾い出し」だけを行い、ネタとしての判断と`operations/neta-stock.md`への記入はCCが行う。

使い方:
  python3 operations/neta-harvest.py                 # 直近2日
  python3 operations/neta-harvest.py --since 2026-12-01
  python3 operations/neta-harvest.py --since 2026-11-01 --until 2026-11-30 --hits-only

出力: 日時 | セッションの先頭8字 | ★（引っかかりの語を含む） | 発言（先頭300字）
※ 会話ログは手元のファイル（~/.claude/projects/<このリポジトリ>/*.jsonl）。外へは送らない。
"""
import argparse
import datetime as dt
import glob
import json
import os
import re

LOG_DIR = os.path.expanduser(
    "~/.claude/projects/-Users-nagaitakashi-Documents-GitHub-aicontent-note")
JST = dt.timezone(dt.timedelta(hours=9))

# ユーザーが書いたものではない（システム・他のセッション・フックが入れた）発言
SKIP_PREFIXES = (
    "<", "Another Claude session", "Stop hook feedback", "[SYSTEM", "[Request interrupted",
    "Background (from the session", "This session is being continued", "Caveat:",
    "Base directory for this skill", "Tool loaded", "The user hasn't heard",
)

# 引っかかり（突っ込み・やり直し・繰り返し・止まった・癖）の手がかりになる語
HIT_WORDS = [
    "また", "何度", "毎回", "前も", "前にも", "違う", "違い", "なんで", "なぜ", "守れ", "守って",
    "できてない", "できていない", "してない", "していない", "やり直", "おかしい", "変", "堅い",
    "AIっぽ", "AI丸出し", "長い", "長すぎ", "わかりにく", "分かりにく", "意味な", "薄い", "止ま",
    "時間がかか", "遅い", "忘れ", "勝手", "聞かないで", "まじ", "ひどい", "微妙", "面白くな",
    "読みにく", "わからない", "分からない", "ずれ", "ズレ", "抜け", "漏れ", "外れ", "指摘", "？？",
]


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(x.get("text", "") for x in content
                         if isinstance(x, dict) and x.get("type") == "text")
    return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", help="YYYY-MM-DD（JST・既定は2日前）")
    ap.add_argument("--until", help="YYYY-MM-DD（JST・この日を含む）")
    ap.add_argument("--hits-only", action="store_true", help="★の行だけ出す")
    ap.add_argument("--width", type=int, default=300)
    a = ap.parse_args()

    today = dt.datetime.now(JST).date()
    since = dt.date.fromisoformat(a.since) if a.since else today - dt.timedelta(days=2)
    until = dt.date.fromisoformat(a.until) if a.until else today
    since_ts = dt.datetime.combine(since, dt.time(), JST).timestamp()

    rows, seen = [], set()
    for path in glob.glob(os.path.join(LOG_DIR, "*.jsonl")):
        if os.path.getmtime(path) < since_ts:
            continue
        sid = os.path.basename(path)[:8]
        with open(path, encoding="utf-8", errors="ignore") as f:
            for line in f:
                if '"type":"user"' not in line and '"type": "user"' not in line:
                    continue
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                if d.get("type") != "user" or d.get("isSidechain"):
                    continue
                t = text_of(d.get("message", {}).get("content")).strip()
                if not t or t.startswith(SKIP_PREFIXES):
                    continue
                ts = d.get("timestamp")
                if not ts:
                    continue
                when = dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(JST)
                if not (since <= when.date() <= until):
                    continue
                key = (t[:200])
                if key in seen:  # 再開・フォークで同じ発言が複数のログに入る
                    continue
                seen.add(key)
                hit = any(w in t for w in HIT_WORDS)
                if a.hits_only and not hit:
                    continue
                one = re.sub(r"\s+", " ", t)[: a.width]
                rows.append((when, sid, "★" if hit else " ", one))

    rows.sort()
    for when, sid, hit, one in rows:
        print(f"{when:%Y-%m-%d %H:%M} | {sid} | {hit} | {one}")
    print(f"# {len(rows)}件（{since}〜{until}・★={sum(1 for r in rows if r[2] == '★')}）")


if __name__ == "__main__":
    main()

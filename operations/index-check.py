#!/usr/bin/env python3
"""公開した記事が「インデックス登録をリクエストしなくても Google に見つけてもらえる状態か」を外から確かめる（2026-12-03新設）。

背景：記事を公開するたびに Search Console で「インデックス登録をリクエスト」していた（2026-06-29からのルール）。
2026-12-03に測ったところ、サイトマップ（XML Sitemap & Google News）は Search Console に 2026-05-11 から送信済み・
最終読み込み 2026-12-01・更新日（lastmod）付き・新しい記事も自動で載っていた。つまり仕組みはもうある。
毎回のリクエストの代わりに、このスクリプトで「見つけてもらう条件」がそろっているかを確かめる。

使い方:
    python3 operations/index-check.py                 # サイトマップで更新日（lastmod）が一番新しい記事を調べる（公開直後ならその記事）
    python3 operations/index-check.py <slug> [<slug>...]
    python3 operations/index-check.py --sitemap       # サイトマップ全体に noindex のページが混ざっていないか（全URLを取りに行く・1分ほど）

調べること（記事ごと）:
    1 robots.txt   Sitemap の行がある／記事のパスを Disallow していない
    2 サイトマップ  記事の URL が載っている・lastmod が付いている
    3 ページ        200 を返す
    4 noindex      meta robots・X-Robots-Tag に noindex が無い
    5 canonical    自分自身を指している
    6 内部リンク    TOP（1ページ目）から記事へのリンクがある
    7 RSS          /feed/ に載っている
NG が0件なら「リクエストは不要」。1週間たっても Search Console の「ページ」に出てこないときだけ URL 検査から送る。
"""
import re
import sys
import urllib.parse
import urllib.request

SITE = "https://aicontent-note.com"
UA = "Mozilla/5.0 (index-check)"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as res:
            return res.status, dict(res.headers), res.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode("utf-8", "replace")


def locs(xml):
    return re.findall(r"<loc>([^<]+)</loc>", xml)


def sitemap_entries():
    """{URL: lastmod or ''} を投稿・固定ページ・分類のサイトマップから集める。"""
    _, _, index = fetch(SITE + "/sitemap.xml")
    entries = {}
    for child in locs(index):
        _, _, xml = fetch(child)
        for block in re.findall(r"<url>(.*?)</url>", xml, re.S):
            loc = re.search(r"<loc>([^<]+)</loc>", block)
            mod = re.search(r"<lastmod>([^<]+)</lastmod>", block)
            if loc:
                entries[loc.group(1)] = mod.group(1) if mod else ""
    return entries


def robots_noindex(headers, html):
    tag = re.search(r'<meta name="robots" content="([^"]*)"', html, re.I)
    header = next((v for k, v in headers.items() if k.lower() == "x-robots-tag"), "")
    return ("noindex" in (tag.group(1) if tag else "").lower()) or ("noindex" in header.lower())


def check_article(url, entries, robots, top_html, feed):
    results = []
    path = urllib.parse.urlparse(url).path
    disallows = re.findall(r"^Disallow:\s*(\S+)", robots, re.M)
    blocked = [d for d in disallows if path.startswith(d)]
    has_sitemap_line = bool(re.search(r"^Sitemap:\s*\S+", robots, re.M))
    results.append(("1 robots.txt", has_sitemap_line and not blocked,
                    "Sitemap の行あり・Disallow に当たらない" if has_sitemap_line and not blocked
                    else f"Sitemap の行={'あり' if has_sitemap_line else '無し'}・当たる Disallow={blocked}"))
    lastmod = entries.get(url)
    results.append(("2 サイトマップ", bool(lastmod),
                    f"載っている（lastmod {lastmod}）" if lastmod
                    else ("載っているが lastmod が無い" if url in entries else "載っていない")))
    status, headers, html = fetch(url)
    results.append(("3 ページ", status == 200, f"HTTP {status}"))
    noindex = robots_noindex(headers, html)
    results.append(("4 noindex", not noindex, "無し" if not noindex else "noindex が付いている"))
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    canon_url = canon.group(1) if canon else ""
    results.append(("5 canonical", canon_url == url, canon_url or "無し"))
    linked = url in top_html
    results.append(("6 内部リンク", linked, "TOPからリンクあり" if linked else "TOP（1ページ目）にリンクが無い"))
    in_feed = f"<link>{url}</link>" in feed
    results.append(("7 RSS", in_feed, "載っている" if in_feed else "載っていない（古い記事なら問題なし）"))
    return results


def check_sitemap_noindex(entries):
    bad = []
    for url in entries:
        status, headers, html = fetch(url)
        if status != 200 or robots_noindex(headers, html):
            bad.append((url, status, "noindex" if robots_noindex(headers, html) else ""))
    return bad


def main(argv):
    entries = sitemap_entries()
    if "--sitemap" in argv:
        bad = check_sitemap_noindex(entries)
        print(f"サイトマップの URL：{len(entries)}件")
        if not bad:
            print("[OK] noindex・200以外のページは混ざっていない")
            return 0
        print(f"[NG] 検索に出さないページがサイトマップに {len(bad)}件 載っている（Search Console で「送信された URL に noindex」になる）")
        for url, status, why in bad:
            print(f"  - {urllib.parse.unquote(url)}  HTTP {status} {why}")
        return 1

    slugs = [a for a in argv if not a.startswith("--")]
    if slugs:
        urls = [f"{SITE}/{s.strip('/')}/" for s in slugs]
    else:
        posts = {u: m for u, m in entries.items() if "/category/" not in u and u.rstrip("/") != SITE}
        urls = [max(posts, key=lambda u: posts[u])]

    _, _, robots = fetch(SITE + "/robots.txt")
    _, _, top_html = fetch(SITE + "/")
    _, _, feed = fetch(SITE + "/feed/")
    ng_total = 0
    for url in urls:
        print(f"■ {url}")
        for name, ok, detail in check_article(url, entries, robots, top_html, feed):
            if not ok and not name.startswith("7"):
                ng_total += 1
            print(f"  [{'OK' if ok else 'NG'}] {name}：{detail}")
    print()
    if ng_total:
        print(f"NG {ng_total}件：直すまで Google が見つけにくい。直してから、急ぐなら URL 検査で1回だけリクエストする")
        return 1
    print("NG 0件：リクエストは不要（Google がサイトマップから見つける）。1週間後に Search Console の「ページ」で登録を確かめる")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

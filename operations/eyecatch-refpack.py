#!/usr/bin/env python3
"""アイキャッチの参考画像を測り、GPTに添付する画像を作り、プロンプトの抜けを確かめる（2026-12-23・no.56）。

なぜ作ったか：「絵のタッチは参考画像と同じ」とだけ書くと、GPTの描き慣れた絵（約5〜6頭身・太い輪郭線・丸い手）になる。
拡大して測った値をプロンプトに書き、拡大した切り抜きも添付したら、狙いどおりのタッチで出た。

使い方（座標は元画像のpx。x0,y0,x1,y1）
  0) 候補を見る（まだ使っていない参考画像だけが並ぶ。ここから選ぶ）
     python3 operations/eyecatch-refpack.py list
     → operations/review-packs/eyecatch-unused-1.jpg 〜 をReadで全部開く
     → 使った画像は operations/eyecatch-ref-usage.tsv に残り、一覧に出ない。make もほかの記事で使った画像を止める（2026-12-23・ユーザー指示）
  1) 測る＋添付を作る
     python3 operations/eyecatch-refpack.py make 56 --art <絵の参考画像> --crop 540,145,760,515 --crop 985,205,1185,570 \\
         [--title <文字の参考画像。絵と同じ画像なら書かない>] [--title-crop 40,170,540,510] [--head 170,207 --body 170,507] [--line 728,395,740,405]
     → ~/Desktop/アイキャッチ添付/no56_1枚目_….png 〜 と、operations/review-packs/no56-eyecatch-prompt.to を書く
     → 拡大画像はReadで開き、頭身・輪郭線・体と服・顔・手・靴・色を目で見て、型の「■手本のタッチ」に書く
  2) プロンプトの抜けを確かめる（NGが0件になるまで直す）
     python3 operations/eyecatch-refpack.py check 56
  3) できた画像を測って、参考画像と比べる
     python3 operations/eyecatch-refpack.py measure <画像> --crop ... [--head ... --body ...] [--line ...]
型：operations/eyecatch-prompt-template.md
"""
import argparse, datetime, glob, os, re, sys
from collections import Counter
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DESK = os.path.expanduser('~/Desktop/アイキャッチ添付')
PACK = os.path.join(ROOT, 'operations', 'review-packs')
REFS = os.path.join(ROOT, 'eyecatch-refs')
LEDGER = os.path.join(ROOT, 'operations', 'eyecatch-ref-usage.tsv')


def refs():
    ok = ('.png', '.jpg', '.jpeg', '.webp')
    return sorted(os.path.relpath(f, REFS) for f in glob.glob(REFS + '/*/*') if f.lower().endswith(ok))


def ledger():
    """{参考画像: [使った記事, …]}"""
    d = {}
    for l in open(LEDGER, encoding='utf-8').read().splitlines()[1:]:
        c = l.split('\t')
        d.setdefault(c[0], []).append(c[1])
    return d


def sig(f):
    with Image.open(f) as im:
        return np.asarray(im.convert('RGB').resize((32, 17))).astype(int)


def find_ref(f):
    """名前を変えたコピーでも、元の参考画像を見つける。eyecatch-refs/に無い画像ならNone"""
    r = os.path.relpath(os.path.realpath(f), os.path.realpath(REFS))
    if not r.startswith('..'):
        return r
    s = sig(f)
    return next((x for x in refs() if np.abs(sig(os.path.join(REFS, x)) - s).mean() < 0.5), None)


def guard(no, files):
    """ほかの記事で使った参考画像なら、添付を作らずに止める"""
    used, found = ledger(), []
    for role, f in files:
        r = find_ref(f)
        if r is None:
            print(f'注意：{f} は eyecatch-refs/ に無い画像（台帳には残さない）'); continue
        other = [n for n in used.get(r, []) if n != str(no)]
        if other:
            sys.exit(f'NG 使用済み：{r}（{"・".join("no." + n if n.isdigit() else n for n in other)}で使った）\n'
                     '→ python3 operations/eyecatch-refpack.py list で、まだ使っていない画像から選び直す')
        found.append((role, r))
    return found


def record(no, found):
    used = ledger()
    with open(LEDGER, 'a', encoding='utf-8') as o:
        for role, r in found:
            if str(no) not in used.get(r, []):
                o.write(f'{r}\t{no}\t{datetime.date.today()}\t{role}\n'); print('台帳に記録：' + r)


def listing():
    used, al = ledger(), refs()
    un = [r for r in al if r not in used]
    for f in glob.glob(os.path.join(PACK, 'eyecatch-unused-*.jpg')):
        os.remove(f)
    W, H, C, N = 330, 200, 5, 40
    for k in range(0, len(un), N):
        part = un[k:k + N]
        o = Image.new('RGB', (W * C, H * -(-len(part) // C)), 'white'); d = ImageDraw.Draw(o)
        for i, r in enumerate(part):
            im = Image.open(os.path.join(REFS, r)).convert('RGB'); im.thumbnail((W - 6, H - 20))
            x, y = i % C * W + 3, i // C * H
            o.paste(im, (x, y + 16)); d.text((x, y + 2), str(k + i + 1), fill='red')
        f = os.path.join(PACK, f'eyecatch-unused-{k // N + 1}.jpg'); o.save(f, quality=85); print(f)
    for i, r in enumerate(un, 1):
        print(i, r)
    print(f'全{len(al)}枚／使用済み{len(al) - len(un)}枚／未使用{len(un)}枚')
    if len(un) < 30:
        print('⚠️ 未使用が30枚を切った：operations/eyecatch-sampler.py で新しく集め、ユーザーに間引いてもらう')


def box(s):
    v = [int(x) for x in s.split(',')]
    if len(v) != 4 or v[0] >= v[2] or v[1] >= v[3]:
        raise argparse.ArgumentTypeError('x0,y0,x1,y1 の順で書く：' + s)
    return v


def span(s):
    a, b = [float(x) for x in s.split(',')]
    return b - a


def line_px(im, b):
    """線を1本だけ横切る小さな枠の、線の太さ（幅1200pxに直した値）。にじんだ画素も濃さの割合で足す"""
    g = np.asarray(im.crop(b).convert('L')).astype(float)
    bg = np.median(np.concatenate([g[0], g[-1], g[:, 0], g[:, -1]]))
    d = np.clip((bg - g) / max(bg - 35, 1), 0, 1)
    # 太さの方向に足した値は、線に沿ってほぼ一定になる。ばらつきの小さい向きを太さの方向とする
    v = min((d.sum(1), d.sum(0)), key=lambda x: x.std() / max(x.mean(), 1e-6))
    return v.mean() * 1200 / im.width


def measure(im, crops, head=None, body=None, lines=None):
    colors = Counter()
    for c in crops or [[0, 0, im.width, im.height]]:
        p = im.crop(c)
        q = p.quantize(24, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')
        colors.update(q.getdata())
    tot = sum(colors.values())
    near = Counter()  # 見分けのつかない近い色は、いちばん多い色にまとめる
    for c, n in colors.most_common():
        near[next((d for d in near if sum((x - y) ** 2 for x, y in zip(c, d)) < 900), c)] += n
    colors = near
    for b in lines or []:
        print(f'線の太さ（{",".join(map(str, b))}）：約{line_px(im, b):.1f}px')
    print('多い色：' + ' '.join('#%02X%02X%02X(%d%%)' % (*c, n * 100 / tot) for c, n in colors.most_common(10) if n * 100 / tot >= 1))
    if head and body:
        print(f'頭身：約{body / head:.1f}頭身')


def sheet(im, crops, h=1400):
    ps = []
    for c in crops:
        p = im.crop(c)
        s = min(h / p.height, 1600 / p.width)
        ps.append(p.resize((round(p.width * s), round(p.height * s)), Image.LANCZOS))
    W, H = sum(p.width for p in ps) + 40 * (len(ps) - 1), max(p.height for p in ps)
    o = Image.new('RGB', (W, H), (255, 255, 255))
    x = 0
    for p in ps:
        o.paste(p, (x, 0)); x += p.width + 40
    return o


def make(a):
    found = guard(a.no, [('文字と組み方', a.title), ('絵', a.art)] if a.title else [('全部', a.art)])
    art = Image.open(a.art).convert('RGB')
    print(f'絵の参考画像：{art.size}')
    measure(art, a.crop, a.head, a.body, a.line)
    os.makedirs(DESK, exist_ok=True)
    title = Image.open(a.title).convert('RGB') if a.title else None
    files = []
    if title:
        files += [('文字と組み方の手本', title), ('絵の手本_全体', art)]
    else:
        files += [('手本_全体', art)]
    files.append(('絵の手本_拡大', sheet(art, a.crop)))
    if a.title_crop:
        files.append(('文字の手本_拡大', sheet(title or art, a.title_crop, 700)))
    names = []
    for i, (n, im) in enumerate(files, 1):
        f = f'no{a.no}_{i}枚目_{n}.png'
        im.save(os.path.join(DESK, f)); names.append(f); print('添付：' + os.path.join(DESK, f))
    with open(os.path.join(PACK, f'no{a.no}-eyecatch-prompt.to'), 'w') as o:
        o.write(f'新しいチャット（添付する画像は{len(names)}枚・この順に：' + '／'.join(names) + '）\n')
    record(a.no, found)


NEED = [
    ('サイズ', r'1200px×縦630px'), ('添付画像の役割', r'■添付画像の役割'), ('拡大画像の指定', r'拡大'),
    ('手本のタッチの節', r'■手本のタッチ'), ('タッチ：形の作り方', r'・形の作り方：'), ('タッチ：線の太さ（px）', r'・線：.*px'),
    ('タッチ：塗り', r'・塗り：'), ('タッチ：色', r'・色：'), ('場面', r'■描く場面'), ('余白と配置', r'■余白と配置'),
    ('文字', r'■文字'), ('配色のHEX', r'#[0-9A-Fa-f]{6}'), ('最後の1行', r'画像内の日本語テキストは、.*だけにしてください'),
]
PERSON = [('頭身の数字', r'・頭身：.*\d'), ('体の形', r'・体の形：'), ('顔', r'・顔：'), ('手', r'・手：'), ('服の形', r'・服の形：'), ('靴', r'・靴：')]
BAD = [
    ('白を背景に使っている', r'背景.*#FFFFFF'), ('16:9の語がある', r'16[:：]9'), ('空欄が残っている', r'【[^】]*】'),
    ('手を描き込まない指定（丸い手になる）', r'指は.{0,8}描き込ま'),
    ('「参考画像と同じ」だけで済ませている', r'・(頭身|線|顔|手|靴|体の形)：(参考画像|手本)と同じ。?$'),
]


def check(a):
    f = os.path.join(PACK, f'no{a.no}-eyecatch-prompt.txt') if a.no.isdigit() else a.no
    s = open(f).read()
    need = NEED + ([] if '人物は描かない' in s else PERSON)
    ng = [f'足りない：{n}' for n, r in need if not re.search(r, s)]
    ng += [f'直す：{n}' for n, r in BAD if re.search(r, s, re.M)]
    print('\n'.join('NG ' + x for x in ng) if ng else 'NG 0件')
    sys.exit(bool(ng))


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sp = p.add_subparsers(dest='cmd', required=True)
m = sp.add_parser('make'); m.add_argument('no'); m.add_argument('--art', required=True); m.add_argument('--title')
m.add_argument('--crop', type=box, action='append', required=True); m.add_argument('--title-crop', type=box, action='append')
sp.add_parser('list')
c = sp.add_parser('check'); c.add_argument('no', help='記事番号か、プロンプトのファイル')
r = sp.add_parser('measure'); r.add_argument('image'); r.add_argument('--crop', type=box, action='append')
for x in (m, r):
    x.add_argument('--line', type=box, action='append', help='線を1本だけ横切る小さな枠（例：728,395,740,405）')
    x.add_argument('--head', type=span, help='頭のてっぺんとあごのy（例：157,207）'); x.add_argument('--body', type=span, help='頭のてっぺんと足の裏のy')
a = p.parse_args()
if a.cmd == 'make': make(a)
elif a.cmd == 'list': listing()
elif a.cmd == 'check': check(a)
else: measure(Image.open(a.image).convert('RGB'), a.crop, a.head, a.body, a.line)

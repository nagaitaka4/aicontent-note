# 記事の「本文 第1稿」のコミットと公開版を比べ、公開版の文を「そのまま／手直し（似た度合い0.5以上）／新しく」に分けて字数の割合を出す（2026-12-01 no.97の材料）
# 使い方: python3 operations/draft-survival-count.py ai-character-count:e4171372 vibe-coding-risks:fd2b1056 ...
import subprocess,re,difflib,sys
def body(t):
    t=re.sub(r'^---.*?\n---','',t,count=1,flags=re.S)
    out=[]
    for l in t.splitlines():
        l=l.strip()
        if not l or l.startswith('#') or l.startswith('|---') or l.startswith('---'): continue
        if '＼' in l or 'お問い合わせフォーム' in l or l.startswith('**関連記事') or l.startswith('・[') : continue
        l=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',l); l=re.sub(r'[*=`]|<br>|【[^】]*】','',l)
        out.append(l)
    return '\n'.join(out)
def sents(t):
    r=[]
    for line in t.split('\n'):
        for s in re.split(r'(?<=[。！？])',line):
            for c in s.split('|'):
                c=c.strip()
                if len(c)>=4: r.append(c)
    return r
tot={'same':0,'edit':0,'new':0}
for spec in sys.argv[1:]:
    slug,rev=spec.split(':')
    p=f'articles/{slug}.md'
    first=subprocess.run(['git','show',f'{rev}:{p}'],capture_output=True,text=True).stdout
    last=open(p).read()
    A=sents(body(first)); B=sents(body(last)); Aset=set(A)
    c={'same':0,'edit':0,'new':0}
    for s in B:
        if s in Aset: c['same']+=len(s); continue
        best=max((difflib.SequenceMatcher(None,s,a,autojunk=False).ratio() for a in A),default=0)
        c['edit' if best>=0.5 else 'new']+=len(s)
    n=sum(c.values())
    for k in c: tot[k]+=c[k]
    fa=sum(len(a) for a in A)
    print(f"{slug:32s} 第1稿{fa:5d}字 公開{n:5d}字  そのまま{c['same']/n:4.0%} 手直し{c['edit']/n:4.0%} 新しく{c['new']/n:4.0%}")
n=sum(tot.values()); print('合計', {k:f'{v/n:.0%}' for k,v in tot.items()}, n)

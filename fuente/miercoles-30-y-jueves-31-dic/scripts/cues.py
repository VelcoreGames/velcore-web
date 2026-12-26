"""Revisa todos los q('palabra', n) de cada video y avisa si no existen; con 'tabla' lista las palabras repetidas."""
import json,re,unicodedata,sys,glob,os
n=lambda w:re.sub(r'[^a-z0-9%]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
def tab(i):
    D={}
    for l in json.load(open(f'src/data/{i}.json')):
        for x in l: D.setdefault(n(x['w']),[]).append(x['s'])
    return D
if sys.argv[1]=='tabla':
    for i in sys.argv[2:]: print('##',i,' · '.join(f"{k}:"+'/'.join(f'{s:.1f}' for s in v) for k,v in tab(i).items() if len(v)>1))
else:
    for i in sys.argv[1:]:
        D=tab(i); s=open(f'src/{i}.tsx').read(); bad=0
        for w,k in re.findall(r"q\('([^']+)'(?:, (\d+))?\)",s):
            if len(D.get(n(w),[]))<int(k or 1): print(i,'NO ESTÁ',w,k); bad=1
        A=[max(D[n(w)][int(k or 1)-1],0) for w,k in re.findall(r"\[q\('([^']+)'(?:, (\d+))?\)[^,\]]*, [A-Z]",s)]
        if A!=sorted(A): print(i,'escenas fuera de orden',A)
        if not bad: print(i,'cues OK')

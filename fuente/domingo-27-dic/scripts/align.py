import json,re,unicodedata,difflib
d=json.load(open('asr.json')); toks=d['tokens']; ts=d['ts']
# palabras ASR con su inicio
words=[]
for t,s in zip(toks,ts):
    if t.startswith(' ') or t.startswith('▁') or not words: words.append([t.strip(' ▁'),s,s])
    else: words[-1][0]+=t; words[-1][2]=s
script="""¡En Japón, la cena de Navidad es… pollo frito! Y todo por una campaña de marketing. En 1970 abrió el primer Kentucky de Japón. Allá no había pavo, ni una cena típica de Navidad. Cuentan que una clienta extranjera llegó buscando pavo… y como no encontró, se llevó pollo. Ahí vieron la oportunidad: si no hay tradición… ¡la inventamos! En 1974 lanzaron una frase en todo el país: "En Navidad, ¡Kentucky!". ¡Y pegó! Hoy hay familias que apartan su cubeta con semanas de anticipación, y el 24 venden hasta 10 veces más que un día normal. En 2018, en solo 5 días, hicieron cerca del 10% de sus ventas del año. No cambiaron el pollo: le pusieron una fecha. La lección: cuando tu producto tiene un momento, la gente se acuerda sola. En Velcore planeamos tus campañas de temporada: contenido, anuncios y promociones. ¡Porque el que se adueña de la fecha… se queda con la venta!""".split()
n=lambda w:re.sub(r'[^a-z0-9%]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
A=[n(w[0]) for w in words]; B=[n(w) for w in script]
print(len(A),len(B)); 
sm=difflib.SequenceMatcher(None,A,B,autojunk=False); out=[None]*len(B)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal' or i2-i1==j2-j1:
        for k in range(j2-j1): out[j1+k]=words[i1+k][1]
    if op!='equal': print(op,A[i1:i2],B[j1:j2])
res=[{'w':w,'s':round(float(s),3) if s is not None else None} for w,s in zip(script,out)]
json.dump(res,open('words.json','w'),ensure_ascii=False)
print(' '.join(f"{r['w']}[{r['s']}]" for r in res))

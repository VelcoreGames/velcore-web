# junta.py salida.mp3 parte1.txt parte2.txt ... (partes = resultados guardados con base64)
import sys,json,re,base64
out=sys.argv[1]; b=''
for p in sys.argv[2:]:
    t=json.load(open(p))[0]['text']
    m=re.match(r'\s*"([A-Za-z0-9+/=]+)"',t)
    b+=m.group(1)
d=base64.b64decode(b,validate=True); open(out,'wb').write(d); print(out,len(b),len(d))

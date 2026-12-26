"""Música y efectos originales (sintetizados) + voz, amarrados a las palabras.  python3 scripts/audio.py <id> [voz.wav] -> out/<id>.wav"""
import numpy as np, json, re, unicodedata, subprocess, sys, soundfile as sf
ID=sys.argv[1]; VOZ=sys.argv[2] if len(sys.argv)>2 else None
nz=lambda w:re.sub(r'[^a-z0-9%]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
W=[x for l in json.load(open(f'src/data/{ID}.json')) for x in l]
def q(w,n=1):
    c=0
    for x in W:
        if nz(x['w'])==nz(w):
            c+=1
            if c==n: return x['s']
    raise SystemExit(f'No está {w} #{n}')
END={'zurdos':lambda:q('inocente')+1.25,'uvas':lambda:q('deseos')+1.15,'langosta':lambda:q('años')+1.15,'gimnasio':lambda:q('febrero')+1.15,'bola':lambda:q('año',2)+1.2}[ID](); DUR=END+3.6
SR=48000; N=int(SR*DUR); rng=np.random.default_rng(24)
def tt(d): return np.arange(int(SR*d))/SR
def env(n,a=.005,r=.05):
    e=np.ones(n); A=max(1,int(a*SR)); R=max(1,int(r*SR)); e[:A]=np.linspace(0,1,A); e[-R:]*=np.linspace(1,0,R); return e
def fil(x,fc,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); k=(f/fc)**4; return np.fft.irfft(X*(k/(1+k) if hi else 1/(1+k)),len(x))
lp=lambda x,fc:fil(x,fc,0); hp=lambda x,fc:fil(x,fc,1)
def put(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i>=N or i<0: return
    x=x[:N-i]; b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.2; b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
m=lambda n:440*2**((n-69)/12)
def bell(f,d=1.4): t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in ((1,1,3.2),(2.0,.45,4.5),(3.01,.28,7),(5.4,.12,12)))*env(len(t),.002,.1)
def pluck(f,d=.5): t=tt(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.exp(-t*8)*env(len(t),.003,.05)
def marimba(f,d=.45): t=tt(d); return (np.sin(2*np.pi*f*t)*np.exp(-t*9)+.45*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*26)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*50))*env(len(t),.002,.04)
def pizz(f,d=.34): t=tt(d); return sum(np.sin(2*np.pi*f*k*t)/k**1.2*np.exp(-t*(11+4*k)) for k in range(1,8))*env(len(t),.002,.04)
def saw(f,d): t=tt(d); return lp(sum(np.sin(2*np.pi*f*k*t+k)/k for k in range(1,9)),2600)*env(len(t),.01,.08)
def bass(f,d=.42): t=tt(d); return np.tanh(1.6*(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)))*np.exp(-t*4)*env(len(t),.006,.06)
def pad(fs,d): t=tt(d); return sum(np.sin(2*np.pi*f*t+p)+.5*np.sin(2*np.pi*f*1.004*t)+.25*np.sin(4*np.pi*f*t) for p,f in enumerate(fs))/len(fs)*env(len(t),.25,.35)
def hat(d=.06,k=60): return hp(rng.standard_normal(int(SR*d)),7000)*np.exp(-tt(d)*k)
def kick(): t=tt(.22); return np.sin(2*np.pi*(48*t+60*(1-np.exp(-t*30))/30*1.6))*np.exp(-t*15)
def clap(): t=tt(.16); return lp(hp(rng.standard_normal(len(t)),900),6000)*np.exp(-t*26)
def wood(f=900): t=tt(.07); return np.sin(2*np.pi*f*t)*np.exp(-t*60)
# ---- música: una por video ----
mus=np.zeros((N,2)); e0=END-.05
# estilo: 'mar' marimba y campanas · 'ele' electrónico · 'piz' pizzicato travieso
CFG={'zurdos':('piz',110,[(43,(55,59,62)),(48,(55,60,64)),(45,(57,60,64)),(50,(54,57,62))],pizz,[[74,None,71,None,74,76,74,None],[76,None,72,None,76,79,76,None],[72,None,76,None,72,71,69,None],[74,None,78,None,81,78,74,None]]),
 'uvas':('ele',112,[(45,(57,60,64)),(43,(55,59,62)),(41,(53,57,60)),(40,(56,59,64))],pluck,[[76,None,77,76,None,74,72,None],[74,None,76,74,None,72,71,None],[72,None,74,72,None,71,69,None],[71,None,68,71,None,74,76,None]]),
 'langosta':('ele',118,[(50,(57,62,65)),(46,(58,62,65)),(41,(57,60,65)),(48,(55,60,64))],marimba,[[74,None,77,None,81,None,77,None],[82,None,81,None,77,None,74,None],[77,None,81,None,84,None,81,None],[79,None,76,None,72,None,76,79]]),
 'gimnasio':('ele',126,[(40,(55,59,64)),(48,(55,60,64)),(43,(55,59,62)),(50,(57,62,66))],pluck,[[76,None,None,79,None,None,83,None],[84,None,None,79,None,None,76,None],[74,None,None,79,None,None,83,None],[81,None,None,78,None,None,74,78]]),
 'bola':('mar',112,[(48,(60,64,67)),(45,(57,60,64)),(50,(57,62,65)),(43,(55,59,65))],marimba,[[79,None,76,79,None,84,None,83],[84,None,81,None,76,None,72,None],[74,None,77,None,81,None,79,77],[79,None,77,None,74,None,71,74]])}
ST,bpm,CH,LEAD,MEL=CFG[ID]; B=60/bpm; k=0; drop=W[8]['s']
while k*4*B<DUR:
    s=k*4*B; r,c=CH[k%4]
    if s<e0:
        put(mus,pad([m(n) for n in c],min(4*B+.3,e0-s+.4)),s,.085)
        for b in range(8):
            u=s+b*B/2; sw=u+(B*.11 if b%2 and ST!='ele' else 0)
            if sw>=e0: break
            full=u>2.2
            put(mus,hat(),sw,.055 if b%2 else .03,.35)
            if full: put(mus,LEAD(m(c[b%3]+(12 if ST!='piz' else 0))),sw,.07 if ST!='ele' else .055,-.4 if b%2 else .4)
            n=MEL[k%4][b]
            if n and full and (k//4)%2==1: put(mus,(bell if ST=='mar' else LEAD)(m(n+(0 if ST!='piz' else 0))),sw,.055 if ST=='mar' else .10,.15)
            if ST=='piz' and full and b%4==3: put(mus,wood(1150),sw,.07,-.5)
            if ST=='ele' and full and b%2: put(mus,saw(m(c[(b//2)%3]),B*.42),u,.022,.5 if b%4==1 else -.5)
        for b in range(4):
            u=s+b*B
            if u>=e0: break
            if u>2.2:
                put(mus,bass(m(r-12+(12 if b==3 else 0)),.42 if ST!='piz' else .26),u,.17)
                if ST=='ele' or b%2==0: put(mus,kick(),u,.2)
                if b%2: put(mus,clap(),u,.055)
    k+=1
FIN={'zurdos':(43,55,59,62,67,71,74,79),'uvas':(45,57,61,64,69,73,76,81),'langosta':(41,53,57,60,65,69,72,77),'gimnasio':(43,55,59,62,67,71,74,79),'bola':(48,55,60,64,67,72,76,84)}[ID]
for i,n in enumerate(FIN): put(mus,bell(m(n),3.2),END+.05+i*.045,.10,(i-4)/8)
put(mus,pad([m(n) for n in FIN[2:5]],3.5),END,.13)
# ---- efectos ----
fx=np.zeros((N,2))
def whoosh(d=.42,up=True):
    n=int(SR*d); x=rng.standard_normal(n); out=np.zeros(n); K=6; e=np.sin(np.linspace(0,np.pi,n))**1.6
    for i in range(K):
        a,b=i*n//K,(i+1)*n//K; fc=(500+i*900) if up else (5200-i*800); out+=lp(x,fc)*np.interp(np.arange(n),[a-n//K,(a+b)//2,b+n//K],[0,1,0])
    return out*e
def pop_(f=520): t=tt(.12); return np.sin(2*np.pi*(f*t+f*1.4*t*t*3))*np.exp(-t*34)*env(len(t),.002,.02)
def ding(f=1318): return bell(f,1.1)
def thud(): t=tt(.35); return np.sin(2*np.pi*(55*t+8*(1-np.exp(-t*25))))*np.exp(-t*11)+.35*lp(rng.standard_normal(len(t)),900)*np.exp(-t*30)
def tick(): t=tt(.035); return hp(rng.standard_normal(len(t)),2500)*np.exp(-t*130)
def buzz(): t=tt(.26); return np.tanh(2.4*np.sin(2*np.pi*155*t)+1.2*np.sin(2*np.pi*233*t))*env(len(t),.004,.08)*.5
def rise(d=.5): t=tt(d); return np.sin(2*np.pi*(280*t+520*t*t))*np.linspace(0,1,len(t))**1.5*env(len(t),.01,.03)
def fall(d=.8): t=tt(d); return np.sin(2*np.pi*(900*t-420*t*t))*np.linspace(1,.3,len(t))*env(len(t),.01,.1)
def spark():
    x=np.zeros(int(SR*.9))
    for i,n in enumerate((84,88,91,96,100)): y=bell(m(n),.5); j=int(i*.055*SR); x[j:j+len(y)]+=y[:len(x)-j]*.6
    return x
def rub(d=.3): n=int(SR*d); return lp(hp(rng.standard_normal(n),700),3400)*np.sin(np.linspace(0,np.pi,n))
def ring(): t=tt(.55); return (np.sin(2*np.pi*1250*t)+np.sin(2*np.pi*1480*t))*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*env(len(t),.004,.08)*.5
def steps(a,b,n,f0,f1,g):
    for i in range(n): put(fx,pop_(f0+(f1-f0)*i/max(1,n-1)),a+(b-a)*i/max(1,n-1),g)
def P(s,f=540,g=.24): put(fx,pop_(f),s,g)
def Dg(s,f=1318,g=.17): put(fx,ding(f),s,g)
def Th(s,g=.45): put(fx,thud(),s,g)
def Bz(s,g=.2): put(fx,buzz(),s,g)
def Sp(s,g=.18): put(fx,spark(),s,g)
def Tk(s,g=.5): put(fx,tick(),s,g)
def cut(L):
    for s in L: put(fx,whoosh(up=bool(int(s*10)%2)),s-.2,.20)
def crowd(d=1.6): n=int(SR*d); return lp(hp(rng.standard_normal(n),500),2600)*np.sin(np.linspace(0,np.pi,n))**.7
def boom(): t=tt(.9); return np.sin(2*np.pi*(62*t+10*(1-np.exp(-t*18))))*np.exp(-t*5.5)+.6*lp(rng.standard_normal(len(t)),700)*np.exp(-t*7)
def crack(): t=tt(.7); x=hp(rng.standard_normal(len(t)),3500)*np.exp(-t*4); return x*(rng.random(len(t))>.93)
def gong(f=392): t=tt(2.2); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in ((1,1,1.8),(2.4,.5,2.6),(3.9,.25,4),(.5,.5,1.4)))*env(len(t),.003,.3)
def Fw(s,g=.3): put(fx,rise(.4),s-.42,.05); put(fx,boom(),s,g); put(fx,crack(),s+.06,.16)
def Row(L): [ (P(q(*w) if isinstance(w,tuple) else q(w),520+i*70),Dg((q(*w) if isinstance(w,tuple) else q(w))+.3,1174+i*200,.12)) for i,w in enumerate(L)]
if ID=='zurdos':
    cut([q('primero'),q('día')-.2,q('Burger'),q('los',2),q('según')-.2,q('al'),q('una',4)-.2,q('pero',2),q('por',2),q('lección')-.18,q('elige'),q('en',4),q('porque',2)])
    steps(.1,1.3,7,380,640,.12); put(fx,fall(.5),q('no')-.05,.14); Bz(q('no')+.05,.18); Th(q('existía'),.4)
    Th(q('primero')-.1,.35); steps(q('1998'),q('1998')+.55,10,480,900,.1); Dg(q('1998')+.6,1046); [put(fx,pop_(700+80*(i%2)),q('Inocentes')-.1+i*.12,.18) for i in range(5)]; Sp(q('Inocentes')+.1,.14)
    put(fx,whoosh(.5),q('Burger')-.3,.22); Th(q('página'),.4); P(q('anuncio'),440,.3); Dg(q('hamburguesa',2)-.15,1318); Sp(q('zurdos'),.2); Th(q('zurdos'),.4)
    steps(q('ingredientes')-.2,q('ingredientes')+.4,6,420,900,.2); put(fx,whoosh(.9),q('girados')+.1,.24); steps(q('girados')+.1,q('girados')+1.1,12,500,900,.09); Dg(q('180')+.25,1568,.2)
    put(fx,rub(.6),q('lechuga')-.1,.2); Bz(q('equivocado'),.2); Dg(q('equivocado')+.18,1568,.14); put(fx,whoosh(.4),q('día',2)-.2,.2); Th(q('broma')-.02,.8); Bz(q('broma')+.05,.12)
    P(q('una',4),520); put(fx,rise(.6),q('redonda')-.1,.07); P(q('redonda')+.25,560); P(q('redonda')+.4,620); Bz(q('lado',2)-.05,.22); Th(q('lado',2),.35)
    steps(q('miles',2)-.1,q('miles',2)+1.1,14,400,1000,.12); put(fx,crowd(1.8),q('miles',2)-.2,.07); P(q('habían')-.1,600,.28); P(q('exigieron')-.1,460,.34); Th(q('exigieron')+.05,.3)
    P(q('qué'),380,.3); put(fx,rise(.5),q('fin')-.5,.09); Dg(q('fin'),1318,.2); Sp(q('ellos',2),.18); Dg(q('lección')); put(fx,buzz(),q('para',3),.09); put(fx,fall(.6),q('nadie'),.09); Dg(q('para',4),1568,.22); Sp(q('sí'),.2)
    steps(q('elige')-.2,q('elige')+.15,6,480,820,.15); Tk(q('quién'),.7); Dg(q('quién')+.05,1318); P(q('háblale'),560,.26); Sp(q('solo'),.14)
    put(fx,rise(.6),q('Velcore')-.1,.07); Row(['páginas','anuncios','contenido']); Dg(q('ideal'),1760,.18)
    P(q('porque',2)+.05,420,.3); [P(q('todos',2)-.3+i*.12,400+i*30,.18) for i in range(4)]; put(fx,fall(.3),q('inocente')-.05,.08); Th(q('inocente'),.5); Sp(q('inocente')+.05,.22); [put(fx,pop_(760+80*(i%2)),q('inocente')+.2+i*.12,.13) for i in range(5)]
if ID=='uvas':
    cut([q('en'),q('primero')-.2,q('luego')-.15,q('pero'),q('y'),q('una'),q('una',2)-.2,q('doce')-.2,q('más',2),q('millones')-.2,q('no'),q('lección')-.2,q('cuál'),q('café')-.2,q('en',4),q('porque',2)])
    steps(.05,.65,12,480,980,.13); put(fx,fall(.5),q('porque')-.1,.1); steps(q('porque'),q('sobraban')+.7,22,300,620,.13); Th(q('sobraban'),.6)
    put(fx,gong(330),q('Madrid')-.1,.16); P(q('ricos')-.2,520); Dg(q('champaña'),1760,.16); Dg(q('champaña')+.12,2093,.12); P(q('imitó')-.1,440,.28); [put(fx,pop_(600+90*(i%2)),q('burlarse')-.1+i*.12,.2) for i in range(5)]
    steps(q('pero')+.1,q('1909')+.1,14,400,950,.1); Dg(q('1909')+.1,1318,.18); P(q('Alicante')); [Th(q('cosecha')+i*.13,.26) for i in range(10)]; Sp(q('más'),.1); Th(q('más'),.6)
    P(q('productores')-.2,380,.3); put(fx,rise(.6),q('motivo')-.6,.12); Dg(q('motivo')-.05,1568,.24); Sp(q('motivo'),.2); P(q('campaña')-.2,480); P(q('campaña')+.0,560); P(q('campaña')+.12,640)
    a=q('una',2); b=q('doce')-.25; [ (put(fx,gong(523),a+i*(b-a)/12,.075),P(a+i*(b-a)/12+.03,500+i*35,.14)) for i in range(12)]
    steps(q('doce')-.1,q('doce')+.5,12,500,1000,.12); Sp(q('suerte'),.22); Dg(q('suerte')+.1,1568,.16)
    steps(q('más',2),q('cien')+.7,16,380,1000,.12); Th(q('cien')+.7,.4); [Tk(q('millones')+i*.25,.35) for i in range(7)]; [P(q('boca')-.1+i*.12,320+i*20,.32) for i in range(3)]; put(fx,gong(523),q('medianoche'),.2)
    Bz(q('fruta'),.24); put(fx,whoosh(.4),q('vendieron',2)-.1,.2); Sp(q('suerte',2),.24); Th(q('suerte',2),.45); Dg(q('lección')); P(q('un',2),460,.28); P(q('ritual')-.1,540,.28); Dg(q('tradición')-.05,1568,.22); Sp(q('tradición'),.16)
    Th(q('tuyo'),.4); Dg(q('tuyo'),1046); Row(['café','pastel','corte']); P(q('Velcore')+.1,420); P(q('historia'),560); P(q('fecha'),640); Row(['campañas','redes','diseño'])
    steps(q('porque',2),q('porque',2)+.35,12,480,980,.1); Bz(q('hambre')+.25,.12); steps(q('deseos')-.55,q('deseos'),12,600,1300,.14); Th(q('deseos'),.45); Sp(q('deseos')+.05,.24)
if ID=='langosta':
    cut([q('una',2),q('pena')-.2,q('Internet'),q('unos')-.2,q('y',2),q('subió'),q('y',4),q('solo')-.2,q('en',4),q('lección')-.2,q('no',2)-.15,q('rápido'),q('en',5),q('porque'),q('pero')-.15])
    P(.1,420); steps(q('54')-.2,q('54')+.6,12,420,1050,.13); Dg(q('54')+.65,1760,.2); [P(q('chisme')-.1+i*.14,560+i*60,.24) for i in range(3)]; Th(q('mes'),.5)
    P(q('podcast')-.05,480); put(fx,hp(rng.standard_normal(int(SR*.4)),2500)*np.linspace(1,0,int(SR*.4)),q('heredera')-.2,.04); P(q('pena')-.1,700,.26); Dg(q('pidió')-.05,1318,.16); Th(q('langosta'),.45); Dg(q('langosta')+.05,1760,.14)
    put(fx,rise(.6),q('explotó')-.6,.12); put(fx,boom(),q('explotó')-.05,.5); [put(fx,pop_(480+rng.integers(0,600)),q('explotó')+i*.05,.12) for i in range(18)]; Th(q('unos')-.1,.3); P(q('abusada'),440,.3); Th(q('otros')-.1,.3); P(q('coda'),520,.3)
    put(fx,crowd(3.2),q('unos'),.06); P(q('restaurante'),460); Bz(q('regañó'),.2); Dg(q('nadie'),1046,.14); Tk(q('video')-.2,.7); Dg(q('video'),1568,.1); P(q('mesero'),500); put(fx,whoosh(.35),q('plato')-.2,.16); Dg(q('plato'),1318,.16); P(q('alguien')-.05,620,.32); Sp(q('langosta',2)-.1,.18)
    r=q('llenaron')-.2
    while r<q('solo')-.5: put(fx,ring(),r,.17); r+=.62
    P(q('fin'),560); P(q('fin')+.12,620); steps(q('diario')-.4,q('diario')+.05,5,520,920,.2); Sp(q('diario'),.18); steps(q('sirvieron')-.3,q('cien')+.2,26,360,1100,.11); Dg(q('cien')+.25,1760,.2); Th(q('cien')+.2,.4)
    Dg(q('lección')); put(fx,crowd(1.8),q('todos')-.2,.08); [P(q('hablan')-.25+i*.1,480+i*60,.2) for i in range(4)]; steps(q('discurso')-.4,q('discurso')-.05,8,300,340,.08); Bz(q('discurso')+.05,.24); put(fx,whoosh(.45),q('sirve')+.02,.24); Dg(q('sirve')+.1,1568,.22); Sp(q('sirve')+.2,.22); Th(q('plato',2),.4)
    Row(['rápido','humor','atacar']); P(q('cuidamos')-.2,640,.26); Dg(q('contestes'),1318,.18); Dg(q('tiempo'),1760,.16); Row(['contenido','diseño','anuncios'])
    P(q('chisme',2)-.1,460,.3); [Tk(q('semana',2)-.4+i*.09,.55) for i in range(7)]; put(fx,fall(.6),q('semana',2)-.2,.08); P(q('cliente')-.2,560,.28); steps(q('años')-.4,q('años')-.05,4,600,900,.2); Th(q('años'),.5); Sp(q('años')+.05,.24)
if ID=='gimnasio':
    cut([q('una'),q('visitó')-.2,q('ahí'),q('sabes')-.2,q('si'),q('necesitaría')-.2,q('pero'),q('nunca')-.2,q('y'),q('porque'),q('compra',2)-.2,q('es'),q('hasta')-.2,q('lección')-.2,q('un',2),q('eso')-.15,q('en',3),q('porque',2),q('difícil')-.2])
    [Dg(q('gana')-.1+i*.17,1400+90*(i%4),.09) for i in range(13)]; P(q('cuando')-.05,420,.28); Th(q('no'),.5)
    put(fx,hp(rng.standard_normal(int(SR*.5)),2500)*np.linspace(1,0,int(SR*.5)),q('una')-.1,.05); P(q('radio'),520); P(q('visitó'),460); steps(q('caben')-.1,q('300')+.1,20,360,800,.08); Th(q('300'),.5); P(q('cuántos'),400,.28)
    steps(q('seis')-.15,q('mil')+.6,20,420,1150,.13); Dg(q('mil')+.6,1760,.2); Th(q('seis'),.35); steps(q('llegaran')-.1,q('juntos'),12,300,520,.12); put(fx,crowd(1.6),q('llegaran')-.1,.1); Th(q('juntos'),.7); Bz(q('juntos')+.05,.14)
    steps(q('necesitaría'),q('veinte')+.4,16,420,950,.12); Dg(q('veinte'),1568,.2); P(q('llegan')-.3,480); put(fx,fall(.8),q('mitad')-.05,.13); Th(q('nunca')-.1,.4); put(fx,rub(.5),q('nunca')+.1,.12); Bz(q('ahí',2),.12)
    P(q('y')+.05,380,.3); [Dg(q('siguen')-.4+i*.13,1318+i*150,.13) for i in range(3)]; P(q('porque'),440); Dg(q('enero'),1046,.14); P(q('compra'),520); Bz(q('gimnasio',2),.24); P(q('compra',2)-.1,460); put(fx,rise(.5),q('nuevo')-.5,.12); Sp(q('nuevo'),.24); Th(q('nuevo'),.4); Dg(q('yo'),1568,.16)
    [ (P(q('tres')-.05+i*.16,560+i*70,.24),Dg(q('tres')+.05+i*.16,1174+i*200,.1)) for i in range(3)]; steps(q('es'),q('negocio'),14,420,900,.1); Sp(q('negocio'),.16); P(q('hasta')-.1,440); Dg(q('acuerda'),1318,.2); Tk(q('cancela'),.8); Bz(q('cancela')+.14,.24); Th(q('cancela')+.14,.35)
    Dg(q('lección')); steps(q('vende')-.2,q('vende')+.2,5,420,700,.16); P(q('mejor'),600); steps(q('ayúdale')-.2,q('llegar')+.1,5,500,900,.22); Sp(q('llegar')+.15,.24); Row(['recordatorio','ya','premio']); steps(q('mitad',2)-.1,q('mitad',2)+.4,6,600,900,.08)
    Dg(q('cobro'),988,.2); put(fx,whoosh(.4),q('cliente',3)-.3,.22); Sp(q('fiel')-.05,.24); Th(q('fiel'),.4); [P(q('automatizamos')+.15+i*.16,560+i*60,.2) for i in range(5)]; Row(['mensajes','recordatorios','promociones'])
    P(q('porque',2)+.05,420,.3); Dg(q('fácil'),1318,.2); P(q('difícil')-.1,360,.3); steps(q('vuelvan')-.4,q('vuelvan')+.4,10,320,560,.14); Th(q('febrero'),.5); Sp(q('febrero')+.05,.24); put(fx,crowd(1.6),q('febrero')-.1,.1)
if ID=='bola':
    cut([q('nueva'),q('new')-.2,q('que')-.2,q('pero'),q('su',3),q('tres'),q('a')-.15,q('otro',2),q('mandó'),q('y',3)-.2,q('el',4),q('plaza',2)-.2,q('lección')-.2,q('regala')-.2,q('si')-.2,q('en',2),q('porque'),q('pero',2)-.15])
    put(fx,crowd(3.2),.05,.10); [Fw(.55+i*.5,.2) for i in range(5)]; put(fx,whoosh(.5),q('empezó')-.35,.24); Th(q('publicidad'),.7); Bz(q('publicidad')+.03,.1)
    steps(q('1904')-.7,q('1904')+.15,14,400,950,.1); Dg(q('1904')+.2,1046,.18); put(fx,rise(.8),q('estrena')-.35,.09); [Th(q('estrena')-.3+i*.12,.2) for i in range(6)]; P(q('dueño'),460); Th(q('Times',2)-.1,.55); Dg(q('Times',2),1568,.2); Sp(q('square'),.14)
    P(q('pero')-.05,420,.28); put(fx,crowd(1.7),q('festejaban')-.3,.12); Sp(q('festejaban'),.16); P(q('otro'),620,.28); put(fx,rise(.3),q('idea')-.35,.1); Dg(q('idea')-.05,1568,.2)
    [Fw(q('fuegos')+i*.36,.3) for i in range(11)]; put(fx,crowd(3.0),q('llegaron')-.4,.14); steps(q('200')-.3,q('200')+.6,16,420,1100,.12); Dg(q('200')+.65,1760,.18)
    steps(q('tres')+.1,q('tres')+.9,4,500,800,.2); Th(q('prohibió')-.02,.85); Bz(q('prohibió')+.03,.2); Fw(q('gente')-.1,.24); Fw(q('gente')+.6,.22); put(fx,crack(),q('ceniza'),.14); put(fx,crack(),q('ceniza')+.5,.14); P(q('caliente')-.1,760,.28); P(q('caliente')+.05,840,.28)
    P(q('otro',2),420); Th(q('cancelado')-.02,.8); put(fx,whoosh(.45),q('no')-.2,.26); Dg(q('no'),1318,.2); Th(q('no')+.02,.4)
    put(fx,rub(.9),q('bola')-.4,.12); Th(q('bola')-.1,.7); Th(q('300')-.05,.55); steps(q('cien')-.1,q('focos')+.3,12,700,1300,.12); Dg(q('focos'),1760,.2); a=q('bajó'); b=q('medianoche'); [Dg(a+i*(b-a)/4,880,.13) for i in range(4)]; put(fx,gong(523),b,.24); Sp(b+.05,.24); [Fw(b+.1+i*.35,.28) for i in range(4)]; put(fx,crowd(2.6),b-.1,.18); Th(q('1907')-.1,.4)
    P(q('periódico',2)-.1,440); put(fx,lp(rng.standard_normal(int(SR*1.4)),260)*np.sin(np.linspace(0,np.pi,int(SR*1.4))),q('mudó')-.3,.5); Th(q('plaza',2)-.1,.45); Dg(q('nombre',2),1568,.22); Sp(q('nombre',2)+.05,.16)
    Dg(q('lección')); [P(q('no',2)-.2+i*.12,400+i*40,.22) for i in range(3)]; Bz(q('anuncies'),.24); put(fx,rise(.35),q('momento')-.45,.1); Sp(q('momento'),.24); put(fx,crowd(1.4),q('gente',2),.1); Th(q('puerta')-.02,.8); put(fx,rise(.35),q('show')-.4,.1); Dg(q('show'),1568,.22); P(q('fecha')-.25,540); Dg(q('fecha')+.05,1318,.18)
    put(fx,rise(.7),q('campañas')-.4,.07); Fw(q('recuerdan')-.3,.12); Fw(q('recuerdan')+.1,.12); Row(['ideas','diseño','redes']); P(q('porque')+.05,420,.3); put(fx,fall(.8),q('olvida')-.1,.13); put(fx,rise(.8),q('tradición')-.2,.08)
    steps(q('tradición')-.1,q('año',2),5,560,900,.22); put(fx,gong(523),q('año',2),.2); Th(q('año',2),.5); Sp(q('año',2)+.05,.24); put(fx,crowd(2),q('año',2)-.1,.16)
Sp(END+.05,.2); P(END+.75,620,.26)
# ---- voz ----
vo=np.zeros(N); duck=np.ones(N)
if VOZ:
    raw=subprocess.run(['ffmpeg','-v','error','-i',VOZ,'-af','highpass=f=75,equalizer=f=3200:t=q:w=1.1:g=1.5,acompressor=threshold=-20dB:ratio=2.6:attack=8:release=120:makeup=2','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout
    v=np.frombuffer(raw,np.float32).astype(float)[:N]; vo[:len(v)]=v
    w=int(.05*SR); cs=np.cumsum(np.concatenate([np.zeros(w),vo**2])); e=np.sqrt(np.maximum(0,(cs[w:]-cs[:-w])/w)); g=np.clip(e/.06,0,1); h=int(.28*SR); K=np.hanning(h)/np.hanning(h).sum(); L=2**int(np.ceil(np.log2(N+h))); g=np.fft.irfft(np.fft.rfft(g,L)*np.fft.rfft(K,L),L)[h//2:h//2+N]; duck=1-.55*np.clip(g,0,1)
mus/=np.abs(mus).max(); fx/=np.abs(fx).max()
# gancho limpio: efectos y música más bajos mientras se dice la primera frase
hk=np.interp(np.arange(N)/SR,[0,.06,1.35,1.8],[.8,.32,.32,1])[:,None]
if VOZ: fx*=hk; mus*=np.maximum(hk,.6)
mix=vo[:,None]*.95+mus*duck[:,None]*.34+fx*.36
fade=np.ones(N); f=int(.9*SR); fade[-f:]=np.linspace(1,0,f); mix*=fade[:,None]; mix/=max(1,np.abs(mix).max()/.97); sf.write(f'out/{ID}.wav',mix,SR,subtype='PCM_24'); print(ID,round(DUR,2),'s')

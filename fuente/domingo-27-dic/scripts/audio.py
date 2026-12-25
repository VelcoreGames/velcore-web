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
END={'plastilina':lambda:q('alguien')+.95,'resumen':lambda:q('clientes',2)+1.05,'broma':lambda:q('inocentada')+1.35}[ID](); DUR=END+3.6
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
CFG={'plastilina':(108,[(48,(60,64,67)),(53,(57,60,65)),(45,(57,60,64)),(43,(55,59,62))],marimba,[[72,None,76,None,79,None,76,74],[77,None,72,None,69,None,72,None],[76,None,72,None,76,None,81,79],[74,None,71,None,74,76,79,None]]),
 'resumen':(120,[(45,(57,60,64)),(41,(57,60,65)),(48,(60,64,67)),(43,(59,62,67))],pluck,[[76,None,None,76,None,74,72,None],[77,None,None,77,None,76,72,None],[79,None,None,79,None,76,72,None],[74,None,None,74,None,71,74,None]]),
 'broma':(104,[(50,(62,65,69)),(46,(58,62,65)),(43,(58,62,67)),(45,(57,61,64))],pizz,[[74,None,77,None,81,None,77,74],[70,None,74,None,77,None,74,None],[74,None,70,None,67,None,70,74],[73,None,76,None,79,None,76,73]])}
bpm,CH,LEAD,MEL=CFG[ID]; B=60/bpm; k=0; drop=W[8]['s']
while k*4*B<DUR:
    s=k*4*B; r,c=CH[k%4]
    if s<e0:
        put(mus,pad([m(n) for n in c],min(4*B+.3,e0-s+.4)),s,.085)
        for b in range(8):
            u=s+b*B/2; sw=u+(B*.11 if b%2 and ID!='resumen' else 0)
            if sw>=e0: break
            full=u>2.2
            put(mus,hat(),sw,.055 if b%2 else .03,.35)
            if full: put(mus,LEAD(m(c[b%3]+(12 if ID!='broma' else 0))),sw,.07 if ID!='resumen' else .055,-.4 if b%2 else .4)
            n=MEL[k%4][b]
            if n and full and (k//4)%2==1: put(mus,(bell if ID=='plastilina' else LEAD)(m(n+(0 if ID!='broma' else 0))),sw,.055 if ID=='plastilina' else .10,.15)
            if ID=='broma' and full and b%4==3: put(mus,wood(1150),sw,.07,-.5)
            if ID=='resumen' and full and b%2: put(mus,saw(m(c[(b//2)%3]),B*.42),u,.022,.5 if b%4==1 else -.5)
        for b in range(4):
            u=s+b*B
            if u>=e0: break
            if u>2.2:
                put(mus,bass(m(r-12+(12 if b==3 else 0)),.42 if ID!='broma' else .26),u,.17)
                if ID=='resumen' or b%2==0: put(mus,kick(),u,.2)
                if b%2: put(mus,clap(),u,.055)
    k+=1
FIN={'plastilina':(48,55,60,64,67,72,76,79),'resumen':(45,52,57,60,64,69,72,76),'broma':(50,57,62,66,69,74,78,81)}[ID]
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
if ID=='plastilina':
    cut([q('antes'),q('pasabas'),q('pero'),q('menos')-.05,q('hasta'),q('en'),q('misma')-.25,q('como'),q('programa')-.3,q('hoy'),q('la',7),q('en',3),q('porque')])
    steps(.1,.6,8,420,900,.14); Bz(q('no')+.05); Th(q('no')+.05,.3); put(fx,rub(.9),q('limpiar')-.1,.2); Sp(q('paredes')); P(q('carbón')); P(q('hollín'),420); put(fx,lp(rng.standard_normal(int(SR*1.4)),500)*np.hanning(int(SR*1.4)),q('hollín'),.3)
    a,b=q('pasabas')+.1,q('limpia'); [put(fx,rub(.34),a+i*(b-a)/4,.22) for i in range(4)]; Sp(b); Dg(b+.05,1568)
    P(q('gas'),600); put(fx,hp(rng.standard_normal(int(SR*.5)),3000)*np.linspace(1,0,int(SR*.5))**2,q('gas')-.1,.07); put(fx,fall(),q('desplomaron'),.13); Th(q('desplomaron')+.8,.55)
    P(q('maestra')); P(q('alumnos'),620); steps(q('adornos'),q('adornos')+.5,5,520,900,.2); Sp(q('soltaban')); steps(q('soltaban')+.1,q('soltaban')+.9,6,600,1000,.1)
    steps(q('1956'),q('1956')+.55,11,500,900,.10); Dg(q('1956')+.6,1046); put(fx,rise(.4),q('Play-Doh')-.4,.1); Th(q('Play-Doh')); Sp(q('Play-Doh')+.02,.2); P(q('cliente'),640,.3); Dg(q('cliente')+.05)
    Bz(q('anuncios'),.12); P(q('programa'),500); Dg(q('2%'),1568,.2); P(q('influencer'),660,.3); steps(q('influencer')+.1,q('influencer')+1.2,8,700,1100,.09)
    steps(q('van'),q('3')+.7,16,380,1000,.13); Sp(q('millones')+.1); Dg(q('lección')); P(q('lección')+.2,420); Dg(q('mal'),1568,.16); Bz(q('persona'),.18); put(fx,whoosh(.35),q('equivocada'),.18); Sp(q('equivocada')+.35,.15)
    steps(q('encontramos')-.5,q('encontramos')-.1,5,480,800,.14); Tk(q('cliente',2)); Dg(q('cliente',2)+.05); [ (P(q(w,n),520+i*70),Dg(q(w,n)+.3,1174+i*200,.12)) for i,(w,n) in enumerate((('página',1),('redes',1),('anuncios',2)))]
    P(q('vende'),380); put(fx,rise(.45),q('regalo')-.45,.11); Th(q('regalo'),.55); Sp(q('regalo')+.05,.2); Dg(q('Reyes'),1568,.18)
if ID=='resumen':
    cut([q('es'),q('2')-.45,q('24')-.4,q('cuál'),q('uno')+.42,q('dos')+.42,q('tres')+.42,q('nadie',2),q('dieron')-.2,q('y',5),q('dile')-.2,q('lección')-.18,q('comparte',2)-.15,q('en',4),q('porque'),q('publican')-.35])
    P(.1,420); [put(fx,pop_(500+rng.integers(0,500)),q('compartió')-.3+i*.12,.09) for i in range(26)]; steps(q('635')-.35,q('635')+.7,14,460,1050,.13); Th(q('635')+.75,.4); Dg(q('635')+.78,1568,.2); P(q('pagaron'),620,.3)
    P(q('Spotify'),540); Th(q('2'),.4); Sp(q('récord'),.22); put(fx,rise(.8),q('24'),.1); Dg(q('24')+.7); put(fx,rise(.6),q('toda')-.1,.07); P(q('cuál'),400); Dg(q('truco'),1046)
    for w,f in (('uno',1046),('dos',1174),('tres',1318)): Th(q(w)-.05,.45); Dg(q(w),f,.2)
    Bz(q('Spotify',2)+.1); Sp(q('ti'),.14); P(q('ti'),640,.3); [P(q(w),540+i*80,.26) for i,w in enumerate(('canciones','minutos','año'))]
    put(fx,rise(.35),q('único')-.35,.1); Dg(q('único'),1568,.2); Sp(q('único')+.05,.14); P(q('presumes'),660,.28); Tk(q('toque'),.7); put(fx,whoosh(.5),q('toque')+.12,.22); Sp(q('listo',2),.2); Dg(q('listo',2),1760,.16)
    Bz(q('pidió')); put(fx,rise(.4),q('algo')-.35,.1); Sp(q('algo')+.05,.22); P(q('enseñar'),620); P(q('esto'),480); steps(q('compró')-.35,q('compró')+.3,7,520,900,.14); P(q('favorito'),600,.26); P(q('gracias'),660,.28); Sp(q('nombre'),.18)
    Dg(q('lección')); Bz(q('marca')); Sp(q('ella'),.16); steps(q('contenido')-.35,q('contenido')+.05,3,560,780,.2); steps(q('compartir')-.3,q('compartir')+.6,9,600,1050,.1); [ (P(q(w,n),520+i*70),Dg(q(w,n)+.3,1174+i*200,.12)) for i,(w,n) in enumerate((('diseño',1),('redes',1),('automatización',1)))]
    P(q('porque')+.05,420,.3); steps(q('publican')-.35,q('publican')+.2,6,500,900,.2); Sp(q('clientes',2),.22); Th(q('clientes',2),.5)
if ID=='broma':
    cut([q('era'),q('día')-.2,q('ese'),q('Hoy'),q('demás')-.2,q('Era',2),q('cuando'),q('lectores')-.2,q('solo'),q('vendió')-.3,q('Hoy',2),q('lección')-.18,q('basta')-.25,q('en',4),q('porque')])
    P(.05,420); Dg(.4,1568,.16); [Tk(.5+i*.12,.25) for i in range(16)]; put(fx,rise(.35),q('broma')-.35,.1); put(fx,fall(.35),q('broma'),.08); Sp(q('broma')+.05,.22); Th(q('broma'),.35)
    Th(q('primero')-.2,.35); steps(q('2004'),q('2004')+.45,9,500,850,.1); P(q('Inocentes'),700,.28); [put(fx,pop_(760+80*(i%2)),q('Inocentes')+.2+i*.13,.13) for i in range(4)]
    P(q('Google'),500); P(q('correo',2),560); Dg(q('gratis'),1568,.18); put(fx,rise(.3),q('giga')-.4,.1); Th(q('giga'),.5); Sp(q('giga')+.05,.2); P(q('poquito'),420)
    P(q('megas')-.3,460); steps(q('cabían')-.1,q('60')+.2,16,380,620,.09); Bz(q('60')+.2,.14); put(fx,rise(1.0),q('13')-.2,.1); steps(q('13')-.2,q('13')+.7,18,500,1200,.1); Dg(q('13')+.8,1760,.2)
    P(q('tan'),600); [P(q('gente')-.1+d,430+i*60,.22) for i,d in enumerate((0,.21,.42))]; Bz(q('creyó'),.12); put(fx,whoosh(.5),q('noticia')-.45,.24); Th(q('noticia'),.35)
    r=q('llamaron')-.3; 
    while r<q('engañaron')-.5: put(fx,ring(),r,.16); r+=.85
    P(q('engañaron')-.2,560,.3); Th(q('real')+.1,.75); Dg(q('real')+.12,1046,.16); Sp(q('invitación')-.2,.16); steps(q('hasta')-.1,q('250')+.3,12,460,1000,.13); [Dg(q('250')-.3+i*.1,1500+i*120,.08) for i in range(4)]; P(q('250')+.1,640)
    steps(q('1,800')-.3,q('1,800')+.9,18,420,1000,.12); Sp(q('millones')+.1,.16); Dg(q('lección')); P(q('oferta')-.3,480); [P(q('desconfía')-.15+i*.12,500+i*60,.2) for i in range(3)]; Bz(q('prometer')); Dg(q('demostrar')+.1,1568,.2); steps(q('demostrar'),q('demostrar')+.24,5,800,1100,.12)
    [ (P(q(w),500+i*60,.26),Dg(q(w)+.25,1174+i*150,.13)) for i,w in enumerate(('reseñas','fotos','garantía','página'))]; Sp(q('confianza'),.16); P(q('negocio'),520); put(fx,rise(.55),q('serio')-.3,.1); Sp(q('serio')+.3,.18)
    P(q('porque')+.05,420,.3); P(q('pruebas'),520); put(fx,fall(.3),q('inocentada')-.05,.08); Th(q('inocentada'),.5); Sp(q('inocentada')+.05,.22); [put(fx,pop_(760+80*(i%2)),q('inocentada')+.2+i*.12,.13) for i in range(5)]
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

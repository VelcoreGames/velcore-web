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
END={'reloj':lambda:q('sonríe',2)+1.2,'aliados':lambda:q('equipo')+1.05,'resorte':lambda:q('quieres')+1.0,'sabanas':lambda:q('pretexto',2)+1.15,'cartera':lambda:q('no')+1.05}[ID](); DUR=END+3.6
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
CFG={'reloj':('mar',120,[(48,(55,60,64)),(43,(55,59,62)),(45,(57,60,64)),(41,(53,57,60))],marimba,[[76,None,79,None,84,None,79,None],[74,None,79,None,83,None,79,None],[72,None,76,None,81,None,76,None],[72,None,77,None,81,79,77,74]]),
 'aliados':('ele',124,[(45,(57,60,64)),(41,(53,57,60)),(48,(55,60,64)),(43,(55,59,62))],pluck,[[76,None,None,81,None,None,84,None],[81,None,None,77,None,None,72,None],[79,None,None,84,None,None,88,None],[86,None,None,83,None,None,79,83]]),
 'resorte':('piz',116,[(41,(57,60,65)),(46,(58,62,65)),(43,(55,58,62)),(48,(55,60,64))],pizz,[[77,None,81,None,84,None,81,79],[82,None,79,None,77,None,74,None],[74,None,77,None,82,None,79,77],[76,None,79,None,84,82,79,76]]),
 'sabanas':('mar',110,[(43,(55,59,62)),(40,(55,59,64)),(48,(55,60,64)),(50,(57,62,66))],marimba,[[79,None,83,None,86,None,83,None],[83,None,79,None,76,None,71,None],[76,None,79,None,84,None,83,79],[81,None,78,None,74,None,78,81]]),
 'cartera':('piz',106,[(45,(57,60,64)),(50,(57,62,65)),(40,(56,59,64)),(45,(57,60,64))],pizz,[[81,None,None,76,None,79,76,None],[77,None,None,74,None,77,81,None],[80,None,None,76,None,74,71,None],[72,None,76,None,81,None,84,83]])}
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
FIN={'reloj':(48,55,60,64,67,72,76,84),'aliados':(45,57,61,64,69,73,76,81),'resorte':(41,53,57,60,65,69,72,77),'sabanas':(43,55,59,62,67,71,74,79),'cartera':(45,57,61,64,69,73,76,81)}[ID]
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
def Tt(a,b,g=.4,d=.5):
    k=0; s=a
    while s<b: put(fx,wood(1500 if k%2 else 1100),s,g); s+=d; k+=1
def boing(d=.5,f=190): t=tt(d); return np.sin(2*np.pi*(f*t+.018*f*np.sin(2*np.pi*13*t)*np.exp(-t*4)*6/6))*np.exp(-t*7)*env(len(t),.003,.06)+.4*np.sin(2*np.pi*f*2.02*t)*np.exp(-t*10)
def Wk(a,n,d,g=.3):
    for i in range(n):
        x=np.zeros(int(SR*d));
        for j in range(9): y=tick(); k=int((.12+.7*j/9)*d*SR); x[k:k+len(y)]+=y[:len(x)-k]*(.5+.5*np.sin(np.pi*j/8))
        put(fx,x,a+i*d,g*.9); put(fx,boing(.42,170+20*(i%3)),a+(i+.92)*d,g*.8); Th(a+(i+.95)*d,.16)
def shut(): t=tt(.12); return hp(rng.standard_normal(len(t)),1800)*(np.exp(-t*90)+.8*np.exp(-np.abs(t-.07)*160))
def bellring(): return bell(1975,.9)+.6*bell(2637,.9)
if ID=='reloj':
    cut([q('búscalo'),q('casualidad')-.2,q('en'),q('pero'),q('en',2),q('enseñaron')-.2,q('dio')-.12,q('mismo',2)-.2,q('lección')-.2,q('buena'),q('en',3),q('porque'),q('ver')-.3])
    Tt(.1,q('misma')-.2,.3,.14); put(fx,rise(.7),q('misma')-.8,.08); Th(q('hora')-.05,.7); put(fx,gong(523),q('hora')-.05,.2); [Tk(q('búscalo')+i*.07,.6) for i in range(7)]; [P(q('búscalo')+.45+i*.06,520+i*50,.16) for i in range(6)]; Dg(q('diez'),1318,.14)
    [P(q('casualidad')+i*.09,420+i*50,.24) for i in range(4)]; Bz(q('nada'),.2); Th(q('nada'),.45); P(q('veinte')-.1,460,.3); P(q('treinta')-.1,540,.26); Tt(q('en')+.2,q('ocho')-.2,.24,.25); steps(q('ocho')-.25,q('ocho')+.5,10,900,460,.1); put(fx,gong(392),q('ocho')+.35,.16)
    P(q('mira'),520); put(fx,fall(.8),q('abajo')-.2,.12); put(fx,fall(.9),q('triste')-.05,.16); put(fx,rise(.9),q('súbelas')+.1,.12); steps(q('súbelas')+.1,q('diez',3)+.35,10,420,900,.12); Sp(q('sonríe'),.28); Dg(q('sonríe'),1568,.22); Th(q('sonríe'),.35)
    Dg(q('2017')-.05,1046,.18); P(q('2017')+.2,480); P(q('2017')+.4,540); [Tk(q('investigadores')+.2+i*.35,.5) for i in range(3)]; [P(q('enseñaron')-.15+i*.16,460+i*80,.26) for i in range(3)]; [P(q('distinta')-.05+i*.12,620+i*60,.18) for i in range(3)]; P(q('gustó')-.1,380,.3); put(fx,rise(.4),q('sonrisa')-.45,.1); Sp(q('sonrisa'),.26); Th(q('sonrisa'),.35)
    steps(q('ganas'),q('ganas')+.7,10,440,900,.12); Dg(q('comprarlo'),1568,.18); put(fx,fall(.4),q('uno'),.08); P(q('mismo',2),520,.28); put(fx,shut(),q('foto')-.02,.6); Dg(q('foto')+.1,1760,.12)
    Dg(q('lección')); P(q('decide')-.3,440,.26); P(q('decide')-.2,500,.26); P(q('ojos')+.25,640,.2); [P(q('ojos')-.35+i*.12,520+i*60,.14) for i in range(3)]; P(q('cuenta')-.05,460,.24)
    Tk(q('luz')-.08,.8); Dg(q('luz'),1046,.18); put(fx,whoosh(.45),q('limpio')-.35,.24); Dg(q('limpio')+.1,1318,.14); Sp(q('detalle'),.2); P(q('caiga'),640,.26); [P(q('imágenes')-.45+i*.16,480+i*60,.22) for i in range(3)]; Row(['página','redes','tienda'])
    Th(q('31')-.1,.55); Dg(q('31'),1318,.16); put(fx,crowd(2.6),q('ver')-.2,.12); [Fw(q('reloj',4)+i*.42,.24) for i in range(7)]; put(fx,gong(523),q('reloj',4),.18); Sp(q('sonríe',2),.28); Th(q('sonríe',2),.45); put(fx,crowd(1.8),q('sonríe',2)-.1,.18)
if ID=='aliados':
    cut([q('avengers'),q('365'),q('pero'),q('sus'),q('ninguna')-.2,q('una'),q('en',4)-.2,q('una',2),q('y',2),q('240')-.2,q('por'),q('la',3)-.2,q('lección')-.2,q('mismos')-.2,q('la',6),q('en',6),q('porque',2)])
    steps(.05,1.65,24,380,1050,.13); Dg(1.7,1568,.2); [P(.1+i*.05,460+i*50,.16) for i in range(8)]; Th(q('película')-.05,.6); Sp(q('película'),.2)
    Th(q('avengers')-.1,.7); Th(q('doomsday')-.05,.6); put(fx,crowd(3.4),q('avengers')+.4,.12); Dg(q('mejor')-.05,1318,.2); Th(q('mejor'),.4); P(q('unidos')-.3,560,.26); steps(q('365')-.1,q('365')+1.15,22,360,1100,.14); Dg(q('365')+1.2,1760,.22); Sp(q('365')+1.2,.16); [P(q('fin')-.1+i*.2,520+i*90,.28) for i in range(3)]; Dg(q('semana'),1318,.14)
    Dg(q('pero')-.05,1174,.16); put(fx,rise(.4),q('otro')-.4,.1); Th(q('récord')-.05,.4); put(fx,fall(.6),q('nadie'),.1); [P(q('aliadas')-.3+i*.07,440+i*50,.2) for i in range(6)]; steps(q('promoción'),q('355')-.2,16,700,1300,.07); steps(q('355')-.1,q('355')+1.05,20,360,1100,.13); Dg(q('355')+1.1,1760,.22)
    steps(q('ninguna')+.05,q('ninguna')+.65,8,320,620,.16); steps(q('juntado')-.1,q('juntado')+.7,12,360,980,.18); Sp(q('tanto'),.26); Th(q('tanto'),.4)
    Th(q('pollo')-.35,.4); P(q('menú')-.05,520,.3); put(fx,fall(.5),q('villano')-.05,.12); Bz(q('villano'),.12); [P(q('cien')-.3+i*.05,480+i*36,.13) for i in range(14)]; Th(q('cien'),.45); Dg(q('cien')+.1,1568,.16)
    put(fx,lp(rng.standard_normal(int(SR*1.6)),420)*np.sin(np.linspace(0,np.pi,int(SR*1.6))),q('autos')-.4,.5); [Dg(q('autos')+.35+i*.16,740,.16) for i in range(2)]; put(fx,wood(700),q('comercial')+.1,.9); Th(q('comercial'),.35)
    [P(q('videojuegos')-.1+i*.09,[523,659,784,1046,784,1046][i],.16) for i in range(6)]; put(fx,whoosh(.5),q('cambió')-.15,.26); Sp(q('nombre'),.22); Th(q('nombre')-.02,.4); steps(q('240')-.35,q('240')+.75,30,380,1100,.1); Dg(q('240')+.8,1760,.2)
    P(q('qué',2)-.1,380,.32); Th(q('ganan')-.1,.4); Dg(q('dos'),1568,.2); Sp(q('dos'),.18); [P(q('gente')-.45+i*.07,480+i*40,.16) for i in range(8)]; put(fx,rise(.8),q('tema')-.45,.13); Dg(q('tema')+.3,1568,.18)
    Dg(q('lección')+.45,1318,.1); put(fx,fall(.5),q('solo'),.12); steps(q('aliado')-.35,q('aliado')+.3,4,420,560,.2); Sp(q('aliado')+.2,.2); put(fx,whoosh(.5),q('mismos')-.35,.2); [P(q('mismos')+.1+i*.1,560+i*60,.22) for i in range(4)]; Dg(q('clientes'),1568,.2); Th(q('clientes'),.35)
    [(P(q(w)-.15,480+60*i,.28),Dg(q(w)+.05,1046+130*i,.12)) for i,w in enumerate(['cafetería','librería','florería','pastelería'])]; Sp(q('librería')+.05,.14); Sp(q('pastelería')+.05,.14); P(q('velcore')-.1,460); Dg(q('campaña'),1318,.16); Row(['idea','diseño','anuncios'])
    put(fx,whoosh(.6),q('porque',2)-.1,.22); Th(q('superhéroes')-.1,.5); [put(fx,whoosh(.4),q('necesitan')-.3+i*.1,.16) for i in range(4)]; Th(q('equipo'),.7); Sp(q('equipo')+.05,.26); put(fx,crowd(1.8),q('equipo')-.1,.18)
if ID=='resorte':
    cut([q('1943'),q('a')-.2,q('su'),q('con'),q('navidad'),q('tienda')-.2,q('envueltos'),q('así')-.2,q('hasta',2),q('acabaron')-.2,q('el',4),q('lección')-.2,q('enséñalo')-.2,q('y',4)-.2,q('en',6),q('porque')])
    P(.05,460,.28); put(fx,fall(.6),q('vendía')-.1,.13); Bz(q('vendía')+.05,.12); Wk(q('hasta')+.1,3,.62,.34); Sp(q('moverse'),.24); Th(q('moverse'),.35)
    steps(q('1943')-.1,q('1943')+.6,14,400,950,.12); Dg(q('1943')+.65,1046,.2); P(q('ingeniero')-.1,500); put(fx,fall(.45),q('cae')-.25,.14); Th(q('cae')+.25,.45); put(fx,boing(.6,150),q('cae')+.25,.4); Wk(q('resorte')-.1,3,.66,.32); P(q('baja'),640,.3); Dg(q('caminando'),1318,.16)
    P(q('esposa')-.3,480); [put(fx,rub(.22),q('nombre')-.4+i*.24,.18) for i in range(5)]; Sp(q('slinky'),.26); Th(q('slinky'),.4); Dg(q('slinky')+.05,1568,.18); [P(q('con')+i*.09,420+i*40,.2) for i in range(5)]; [Dg(q('prestado')-.1+i*.1,1318+i*160,.09) for i in range(3)]; steps(q('400')-.5,q('400')+.6,24,380,1000,.12); Dg(q('400')+.65,1760,.18)
    [Dg(q('navidad')-.05+i*.16,[1318,1568,1760,2093][i],.12) for i in range(4)]; steps(q('1945')-.1,q('1945')+.6,12,420,950,.11); put(fx,bellring(),q('tienda'),.14); Dg(q('acepta'),1318,.18); P(q('pasó')-.2,380,.32); Bz(q('nada'),.26); Th(q('nada'),.55); [put(fx,hp(tick(),3000),q('nada')+.35+i*.09+(i//3)*.25,.35) for i in range(6)]
    [P(q('envueltos')+.05+i*.06,440+i*40,.16) for i in range(8)]; put(fx,rub(.4),q('papel')-.2,.24); steps(q('nadie')-.5,q('nadie')+1.0,8,260,300,.12); [put(fx,rub(.25),q('semanas')-.35+i*.22,.26) for i in range(3)]; put(fx,fall(.7),q('semanas')+.2,.13)
    steps(q('él',3)-.2,q('él',3)+.5,4,300,360,.16); Th(q('tabla'),.45); put(fx,wood(500),q('inclinada')-.1,.8); put(fx,rise(.35),q('soltó')-.4,.08); Wk(q('soltó'),3,.55,.34); put(fx,crowd(1.2),q('soltó')+.3,.12); P(q('soltó')+.35,680,.3)
    put(fx,crowd(2.6),q('acabaron')-.2,.16); steps(q('400',2)-.2,q('400',2)+1.0,22,1000,380,.12); Tt(q('90')-.2,q('minutos')+.1,.35,.12); put(fx,bellring(),q('minutos')+.15,.24); Th(q('minutos')+.15,.6); Sp(q('minutos')+.2,.2)
    P(q('mismo')-.2,460); P(q('mismo')-.06,520); Dg(q('resorte',3),1046,.16); Dg(q('dólar')-.05,1318,.16); Dg(q('dólar')+.08,1568,.12); P(q('cambió')-.1,380,.32); Wk(q('vieron',2),2,.6,.28); Sp(q('funcionando'),.24); Th(q('funcionando'),.35)
    Dg(q('lección')); P(q('digas'),460); [put(fx,buzz(),q('bueno'),.2)]; P(q('bueno')+.15,400,.2); P(q('enséñalo')-.1,520,.28); Wk(q('enséñalo'),2,.6,.24); Dg(q('acción'),1568,.2); Th(q('acción'),.35); [Dg(q('reyes')-.35+i*.12,1318+i*200,.18) for i in range(3)]; Sp(q('reyes'),.24)
    P(q('hacemos')-.3,460); Row(['guion','edición','anuncios']); put(fx,shut(),q('foto')-.2,.5); P(q('video',2)-.3,520,.28); Wk(q('video',2)-.3,3,.56,.24); Th(q('quieres'),.5); Sp(q('quieres')+.05,.26); put(fx,crowd(1.6),q('quieres')-.1,.14)
if ID=='sabanas':
    cut([q('filadelfia'),q('john')-.2,q('se'),q('remató'),q('escogió')-.2,q('y',3),q('un',2),q('pegó')-.3,q('casi'),q('en')-.2,q('lección')-.2,q('escoge')-.2,q('la',6),q('cómo',2)-.2,q('en',3),q('porque')])
    Th(.05,.4); [P(q('rebajas')-.25+i*.08,520+i*70,.26) for i in range(4)]; put(fx,rise(.45),q('sábanas')-.5,.1); Th(q('sábanas')-.1,.65); P(q('sábanas'),420,.32); Sp(q('sábanas')+.05,.14)
    P(q('filadelfia')+.1,480,.28); Th(q('filadelfia')+.35,.35); steps(q('1878')-.1,q('1878')+.7,16,400,950,.12); Dg(q('1878')+.75,1046,.2); Th(q('john')-.1,.45); P(q('wanamaker')-.15,500,.26); put(fx,rise(.5),q('enorme')-.2,.08); put(fx,fall(.6),q('problema')-.05,.13); P(q('sonar')-.1,600,.28)
    [Dg(q('se')+i*.15,[1568,1318,1174,1046,988][i],.12) for i in range(5)]; put(fx,crowd(1.5),q('se'),.12); Tk(q('navidad')+.33,.9); put(fx,fall(.6),q('navidad')+.35,.14); steps(q('navidad'),q('navidad')+1.0,8,280,330,.12); Bz(q('nadie'),.2); Th(q('nadie'),.45); put(fx,lp(rng.standard_normal(int(SR*1.4)),700)*np.sin(np.linspace(0,np.pi,int(SR*1.4))),q('nadie')+.1,.2)
    [P(q('remató')-.4+i*.03,440+i*30,.06) for i in range(9)]; [Tk(q('toda')-.1+i*.05,.6) for i in range(9)]; Bz(q('no'),.28); Th(q('no'),.6); Tk(q('escogió')-.1,.7); Dg(q('una',2)-.1,1318,.2); Th(q('ropa')-.25,.45); Sp(q('ropa'),.2)
    [put(fx,whoosh(.4),q('sábanas',2)-.45+i*.12,.16) for i in range(3)]; Sp(q('blancas'),.18); P(q('nombre')-.05,520,.28); Th(q('venta')-.1,.55); Dg(q('venta'),1318,.18); Sp(q('blanca'),.26); Dg(q('blanca'),1760,.18)
    [(put(fx,whoosh(.35),q(w)-.25,.18),P(q(w),500+i*80,.26)) for i,w in enumerate(['mes','tema','pretexto'])]; Dg(q('volver')-.05,1318,.16); put(fx,crowd(1.8),q('pegó')-.3,.2); Th(q('pegó'),.55); Sp(q('pegó'),.24); steps(q('150')-.1,q('150')+1.05,20,360,1000,.12); Dg(q('150')+1.1,1568,.22)
    Th(q('en')-.1,.4); [P(q('sábanas',3)-.3+i*.12,440+i*70,.2) for i in range(3)]; put(fx,bellring(),q('oferta')-.05,.18); Th(q('oferta'),.35); Dg(q('lección')); put(fx,fall(.6),q('flojo')-.05,.15); [Tk(q('bajando')+i*.07,.65) for i in range(5)]; Bz(q('todos'),.26); Th(q('todos'),.35)
    P(q('producto')-.35,460,.28); [(P(q(*w),520+i*80,.24),Dg(q(*w)+.2,1174+i*200,.15)) for i,w in enumerate([('producto',1),('nombre',2),('fecha',1)])]; Th(q('semana')-.2,.35); Dg(q('escritorio'),1318,.14); Th(q('lunes')-.15,.35); Dg(q('segunda'),1568,.14); P(q('cómo',2)-.05,420,.3); Sp(q('tuya'),.2); P(q('velcore')-.1,460); Dg(q('contigo'),1568,.16); Row(['idea','diseño','página'])
    Th(q('porque')-.05,.4); put(fx,lp(rng.standard_normal(int(SR*1.1)),380)*np.sin(np.linspace(0,np.pi,int(SR*1.1)))**2,q('enero',4)-.1,.45); P(q('muerto'),460,.28); put(fx,rise(.45),q('pretexto',2)-.55,.13); put(fx,bellring(),q('pretexto',2)-.05,.2); Th(q('pretexto',2),.6); Sp(q('pretexto',2)+.05,.28); put(fx,crowd(1.7),q('pretexto',2)-.1,.16)
if ID=='cartera':
    cut([q('cuentan'),q('empresario')-.3,q('su'),q('y',2),q('diners')-.3,q('sola')-.3,q('qué',3)-.1,q('solo')-.2,q('una',2),q('un',2)-.2,q('y',3),q('en',2)-.2,q('lección')-.2,q('pero')-.2,q('eso',2),q('por')-.2,q('en',3),q('porque'),q('pero',2)-.2])
    Sp(.05,.12); [Dg(q('famosa')-.3+i*.1,1318+i*130,.1) for i in range(5)]; put(fx,whoosh(.4),q('tarjetas')-.35,.24); P(q('tarjetas'),480); Th(q('mentira')-.02,.85); Bz(q('mentira')+.04,.16)
    P(q('cuentan')-.05,520,.28); put(fx,rub(.3),q('cuentan')+.2,.16); steps(q('1949')-.1,q('1949')+.7,16,400,950,.12); Dg(q('1949')+.75,1046,.2); put(fx,crowd(3.2),q('empresario')-.2,.09); [Dg(q('cenar')-.3+i*.11,1760+i*90,.09) for i in range(3)]; Tk(q('cuenta')-.05,.8); Dg(q('cuenta'),988,.2); put(fx,fall(.7),q('olvidado')-.05,.16); Bz(q('cartera'),.2); Th(q('cartera'),.4)
    steps(q('esposa')-.25,q('esposa')+.65,7,300,360,.2); put(fx,whoosh(.5),q('esposa')-.2,.2); P(q('pagar')-.4,520,.28); Sp(q('pagar'),.2); Dg(q('pagar')+.1,1568,.16); put(fx,fall(.6),q('vergüenza')-.1,.12); Dg(q('vergüenza')+.35,1568,.22); Th(q('diners')-.15,.5); Sp(q('diners'),.2); P(q('club')-.02,520,.26); [P(q('sola')+.3+i*.17,460+i*60,.22) for i in range(6)]; Dg(q('restaurantes'),1318,.16)
    put(fx,crowd(1.5),q('buena')-.2,.18); Sp(q('buena'),.2); a=q('solo'); [ (Tk(a+i*.085,.6)) for i in range(int((q('confesó')-.1-a)/.085)) if i%9!=8]; put(fx,bellring(),q('publicista')+.6,.08); P(q('después')-.35,480,.26); P(q('publicista')-.05,560,.26); put(fx,rise(.4),q('inventado')-1.1,.1); P(q('que',5)-.1,420,.34); Th(q('inventado'),.6); Bz(q('inventado')+.03,.12)
    P(q('una',2)-.15,440); put(fx,fall(.9),q('aburrida')-.2,.12); put(fx,lp(rng.standard_normal(int(SR*.8)),380)*np.sin(np.linspace(0,np.pi,int(SR*.8)))**2,q('aburrida')+.1,.4); P(q('señor')-.2,480,.26); P(q('cartera',2)-.15,520,.24); Bz(q('cartera',2)+.12,.2); [P(q('cuenta',2)-.35+i*.16,560+i*80,.28) for i in range(3)]; put(fx,crowd(1.1),q('se'),.15)
    [P(q('tanto')-.55+i*.13,440+i*30,.18) for i in range(16)]; Dg(q('hoy'),1318,.16); Th(q('1959')-.1,.4); steps(q('1959')+.3,q('millón')+.55,34,340,1050,.12); Dg(q('millón')+.6,1760,.22); Sp(q('millón')+.6,.18)
    Dg(q('lección')); [put(fx,pop_(900-40*i),q('datos')-.05+i*.07,.16) for i in range(9)]; put(fx,fall(.8),q('datos'),.12); P(q('repite')-.35,480,.26); put(fx,whoosh(.45),q('repite'),.22); put(fx,whoosh(.45),q('historias')+.1,.22); Dg(q('repite')+.4,1318,.16); Dg(q('historias')+.5,1568,.18)
    P(q('eso',2)-.05,500,.26); Th(q('verdad')-.02,.75); Dg(q('verdad')+.1,1568,.2); Sp(q('verdad')+.1,.18); P(q('empezaste')-.45,480,.28); P(q('primer')-.45,560,.28); Dg(q('cliente'),1318,.14); P(q('velcore')-.1,460); [P(q('real')-.1+i*.12,560+i*80,.2) for i in range(3)]; Row(['página','videos','redes'])
    P(q('cartera',3)-.35,440,.28); steps(q('olvida',2)-.2,q('olvida',2)+.7,6,320,280,.18); P(q('olvida',2)+.1,640,.28); put(fx,rise(.4),q('buena',2)-.4,.1); Sp(q('buena',2)-.1,.2); Th(q('no'),.6); Sp(q('no')+.05,.26); put(fx,crowd(1.7),q('no')-.1,.17)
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

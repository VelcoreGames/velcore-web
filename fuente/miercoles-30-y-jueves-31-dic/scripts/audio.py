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
EV=json.load(open(f'out/ev-{ID}.json')); END=EV['END']; EV=EV['ev']; DUR=END+3.6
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
# estilo: 'mar' marimba y campanas · 'ele' electrónico · 'piz' pizzicato travieso · 'dis' disco
def acc(f,d=.4): t=tt(d); return lp(sum(np.sin(2*np.pi*f*k*t+.02*np.sin(2*np.pi*5.5*t)*k)*(1 if k%2 else .55)/k for k in range(1,9)),3200)*env(len(t),.02,.08)
def chip(f,d=.3): t=tt(d); return lp(np.sign(np.sin(2*np.pi*f*t))*.6+np.sign(np.sin(2*np.pi*f*2*t))*.2,3400)*np.exp(-t*7)*env(len(t),.002,.03)
def twang(f,d=.5): t=tt(d); return sum(np.sin(2*np.pi*f*k*t*(1+.0006*k))/k*np.exp(-t*(5+2.4*k)) for k in range(1,11))*env(len(t),.002,.05)
def rhod(f,d=.7): t=tt(d); return (np.sin(2*np.pi*f*t+.9*np.sin(2*np.pi*f*t)*np.exp(-t*5))+.25*np.sin(2*np.pi*f*4*t)*np.exp(-t*14))*np.exp(-t*4)*env(len(t),.003,.08)
CFG={'llantas':('piz',112,[(43,(55,59,62)),(48,(55,60,64)),(50,(54,57,62)),(43,(55,59,62))],acc,[[79,None,83,None,86,None,83,79],[84,None,79,None,76,None,79,None],[81,None,78,None,74,None,78,81],[83,None,79,None,74,76,78,79]]),
 'preguntas':('ele',120,[(43,(55,58,62)),(39,(55,58,63)),(46,(58,62,65)),(41,(53,57,60))],pluck,[[74,None,None,79,None,None,82,None],[79,None,None,75,None,None,70,None],[77,None,None,82,None,None,86,None],[84,None,None,81,None,None,77,81]]),
 'disco':('dis',118,[(45,(57,60,64)),(50,(57,62,65)),(43,(55,59,62)),(48,(55,60,64))],rhod,[[76,None,79,81,None,79,76,None],[77,None,81,None,None,77,74,None],[74,None,79,None,83,None,79,None],[76,79,None,84,None,83,79,None]]),
 'carrito':('piz',116,[(46,(58,62,65)),(43,(55,58,62)),(39,(55,58,63)),(41,(53,57,60))],twang,[[77,None,82,None,86,None,82,None],[79,None,82,None,74,None,79,None],[75,None,79,None,82,None,79,75],[77,None,81,None,84,82,81,77]]),
 'bloques':('mar',114,[(48,(55,60,64)),(45,(57,60,64)),(41,(53,57,60)),(43,(55,59,62))],chip,[[84,None,79,None,76,None,79,84],[81,None,76,None,72,None,76,None],[77,None,81,None,84,None,81,None],[79,None,83,None,86,84,83,79]]),
 'mensaje':('ele',110,[(41,(57,60,65)),(48,(55,60,64)),(50,(57,62,65)),(46,(58,62,65))],rhod,[[77,None,None,81,None,None,84,None],[79,None,None,76,None,None,72,None],[81,None,None,77,None,None,74,None],[82,None,None,81,None,77,74,None]]),
 'maleta':('mar',108,[(50,(57,62,66)),(47,(59,62,66)),(43,(55,59,62)),(45,(57,61,64))],marimba,[[81,None,78,None,74,None,78,81],[83,None,78,None,74,None,71,None],[79,None,83,None,86,None,83,None],[85,None,81,None,76,None,81,85]]),
 'papelito':('piz',110,[(40,(55,59,64)),(45,(57,60,64)),(50,(54,57,62)),(43,(55,59,62))],pizz,[[79,None,76,None,83,None,79,None],[81,None,84,None,76,None,81,None],[78,None,81,None,86,None,81,78],[79,None,83,None,74,76,79,83]]),
 'rendirse':('ele',126,[(40,(55,59,64)),(48,(55,60,64)),(43,(55,59,62)),(50,(57,62,66))],pluck,[[76,None,79,None,83,None,None,79],[79,None,76,None,72,None,None,76],[74,None,79,None,83,None,None,86],[81,None,78,None,74,None,78,81]]),
 'cuenta':('dis',122,[(41,(53,57,60)),(43,(55,59,62)),(45,(57,60,64)),(48,(55,60,64))],bell,[[81,None,None,77,None,None,72,None],[83,None,None,79,None,None,74,None],[84,None,None,81,None,None,76,None],[84,None,None,79,None,76,79,84]])}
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
            if full: put(mus,LEAD(m(c[b%3]+(12 if ST!='piz' else 0))),sw,.06 if ST!='ele' else .05,-.4 if b%2 else .4)
            n=MEL[k%4][b]
            if n and full and (k//4)%2==1: put(mus,(bell if ST=='mar' else LEAD)(m(n+(0 if ST!='piz' else 0))),sw,.055 if ST=='mar' else .10,.15)
            if ST=='piz' and full and b%4==3: put(mus,wood(1150),sw,.07,-.5)
            if ST in('ele','dis') and full and b%2: put(mus,saw(m(c[(b//2)%3]),B*.42),u,.022,.5 if b%4==1 else -.5)
        for b in range(4):
            u=s+b*B
            if u>=e0: break
            if u>2.2:
                put(mus,bass(m(r-12+(12 if b==3 else 0)),.42 if ST!='piz' else .26),u,.17)
                if ST in('ele','dis') or b%2==0: put(mus,kick(),u,.2)
                if ST=='dis': put(mus,bass(m(r),.2),u+B/2,.13); put(mus,hat(.16,18),u+B/2,.06,-.2)
                if b%2: put(mus,clap(),u,.055)
    k+=1
FIN={'llantas':(43,55,59,62,67,71,74,79),'preguntas':(43,55,58,62,67,70,74,82),'disco':(45,57,61,64,69,73,76,81),'carrito':(46,58,62,65,70,74,77,82),'bloques':(48,55,60,64,67,72,76,84),'mensaje':(41,53,57,60,65,69,72,77),'maleta':(50,57,62,66,69,74,78,86),'papelito':(43,55,59,62,67,71,74,79),'rendirse':(43,55,59,62,67,71,74,79),'cuenta':(48,55,60,64,67,72,76,84)}[ID]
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
def bip(f=1000,d=.13): t=tt(d); return np.sin(2*np.pi*f*t)*env(len(t),.004,.02)
def motor(d,f=62): t=tt(d); return lp(np.sign(np.sin(2*np.pi*f*t+.5*np.sin(2*np.pi*7*t)))*.5+rng.standard_normal(len(t))*.25,420)*np.sin(np.linspace(0,np.pi,len(t)))**.6
def rumble(d): n=int(SR*d); return lp(rng.standard_normal(n),260)*np.interp(np.arange(n)/n,[0,.3,.8,1],[0,1,.8,0])
def roll_(d): n=int(SR*d); t=tt(d); return hp(lp(rng.standard_normal(n),1500),200)*(.6+.4*np.sin(2*np.pi*14*t))*np.sin(np.linspace(0,np.pi,n))**.5
def pasos(a,b,g=.16,d=.33):
    k=0;x=a
    while x<b: put(fx,lp(thud(),500),x,g,-.2 if k%2 else .2); x+=d; k+=1
near=lambda x,L,d=.09: any(abs(x-y)<d for y in L)
T_=lambda k:[e['s'] for e in EV if e['k']==k]
cuts=T_('cut')[1:]; cut(cuts); sws=[x for x in T_('sw') if not near(x,cuts,.4)]
for x in sws: put(fx,whoosh(.36,bool(int(x*7)%2)),x-.32,.15)
stk=[e for e in EV if e['k']=='stk']
for e in stk:
    x=e['s']; c=e.get('x') or '#ffd84d'
    if c=='#ff5c8a': Bz(x,.17); Th(x,.5)
    elif c=='#59629c': put(fx,fall(.55),x-.02,.12); Th(x,.38)
    elif c=='#22c55e': Sp(x,.2); Th(x,.4); Dg(x,1568,.14)
    else: Th(x,.45); Dg(x+.02,1318,.13); P(x,620,.14)
big=[e['s'] for e in stk]
nums=[(e['s'],e.get('x') or .8) for e in EV if e['k']=='num']
for x,d in nums: steps(x,x+d,int(10+8*d),380,1000,.11); Dg(x+d,1568,.18)
for e in EV:
    x=e['s']; k=e['k']
    if k=='x': Bz(x+.05,.2); Th(x+.05,.3)
    if k=='ok': Dg(x+.1,1480+40*(int(x*10)%4),.13)
    if k=='conf': Sp(x,.2); put(fx,crowd(1.7),x-.15,.15)
    if k=='beep': put(fx,bip(1000 if str(e.get('x')) not in('1',) else 1000),x,.3)
    if k=='typ':
        for i in range(int(min(2.2,e['x'])/.075)): Tk(x+i*.075,.42 if i%5 else .2)
    if k=='sh' and not near(x,big,.12) and x>.3: Th(x,.5)
last=-1; f0=440; prev=0
for x in sorted(T_('pop')):
    if x<.02 or near(x,big,.05) or near(x,[a for a,_ in nums],.05) or x-last<.075: continue
    f0=440 if x-prev>.7 else min(900,f0+45); put(fx,pop_(f0),x,.2 if x-prev>.25 else .13,((int(x*13)%5)-2)*.12); prev=last=x
# detalles propios de cada historia
if ID=='llantas':
    put(fx,rumble(1.8),q('fábrica')-.2,.4); put(fx,roll_(1.6),q('llantas')-.4,.16); put(fx,motor(3.2),q('porque')+.2,.32); [put(fx,crack(),q('gente')+i*.4,.05) for i in range(3)]; Th(q('mesa')-.1,.4); put(fx,wood(420),q('mesa')-.1,.7); put(fx,shut(),q('cobró'),.5); Dg(q('cobró')+.1,1976,.16); put(fx,motor(2.6,70),q('gente',2)-.2,.32); [Dg(q('viaje')+i*.17,740,.13) for i in range(2)]
if ID=='preguntas':
    put(fx,rise(1.2),q('búsquedas')-.1,.1); put(fx,whoosh(.5),q('mundial')-.5,.26); Th(q('mundial')-.02,.6); put(fx,crowd(2.0),q('mundial')-.1,.24); [Dg(q('aura')-.4+i*.1,1568+i*220,.09) for i in range(4)]; pasos(q('competencia')-.1,q('competencia')+.6); put(fx,rise(.7),q('respuesta')-.1,.1); Sp(q('tú',6),.26)
if ID=='disco':
    [Dg(q('unos')+i*.07,1568+i*180,.07) for i in range(5)]; put(fx,crowd(1.4),q('internet')-.2,.2); put(fx,fall(.7),q('quejó')-.1,.14); [Dg(q('disco')-.2+i*.09,1318+i*170,.08) for i in range(6)]; put(fx,crowd(2),q('disco')-.3,.16); put(fx,crowd(2.2),q('críticas')-.4,.14); put(fx,crowd(2.4),q('mundo')-.2,.16); [Dg(q('brillos')-.3+i*.12,1480+i*130,.09) for i in range(7)]; Fw(q('nuevo')-.05,.24); Fw(q('nuevo')+.35,.2); put(fx,crowd(1.8),q('fiesta',2)-.2,.18)
if ID=='carrito':
    put(fx,roll_(.7),.05,.12); put(fx,fall(.8),q('nadie'),.1); pasos(q('cuando')-.2,q('deja')-.3); Th(q('pesa'),.5); put(fx,rise(.5),q('pone')-.3,.1); put(fx,roll_(1.4),q('ruedas')-.2,.2); put(fx,fall(.8),q('parados'),.1); put(fx,roll_(3.2),q('pasear')-.4,.2); pasos(q('pasear')-.4,q('nada')+.2,.14); put(fx,roll_(1.6),q('agarraba')+.2,.2); put(fx,bellring(),q('tiendas'),.16); put(fx,roll_(1.6),q('siguen')-1.1,.2); pasos(q('demás')-.3,q('siguen')+.3); put(fx,crowd(1.8),q('siguen')-.1,.18)
if ID=='bloques':
    [Th(q('quiebra')-.02+i*.11,.4-.03*i) for i in range(7)]; [put(fx,wood(500+60*(i%4)),q('quiebra')+.1+i*.09,.6) for i in range(8)]; put(fx,fall(1.1),q('pierde')-.1,.16); [put(fx,shut(),q('quitar')-.6+i*.3,.4) for i in range(3)]; Th(q('parques',2)-.3,.6); [put(fx,pop_(900-14*i),q('piezas',2)+i*.045,.09) for i in range(24)]; [put(fx,wood(520+40*i),q('gente')-.3+i*.16,.6) for i in range(6)]; put(fx,rise(1.3),q('ventas')-.2,.13); [put(fx,rub(.2),q('agregar')+.05+i*.12,.2) for i in range(4)]; [put(fx,whoosh(.4,False),q('suéltala')+i*.13,.2) for i in range(3)]; Th(q('suéltala')+.75,.5); [Dg(q('funciona')-.2+i*.1,1318+i*160,.1) for i in range(5)]; [put(fx,wood(520+60*i),q('construir')-.6+i*.14,.6) for i in range(4)]; [put(fx,wood(760+60*i),q('quitar',2)+.15+i*.14,.6) for i in range(3)]
if ID=='mensaje':
    put(fx,ring(),.12,.2); put(fx,fall(.8),q('respuesta')-.1,.14); [Tk(q('escribe')-.2+i*.09,.5) for i in range(17)]; put(fx,crowd(1.8),q('fiesta')-.5,.18); [Tk(q('feliz')+i*.07,.5) for i in range(13)]; put(fx,whoosh(.6),q('navidad')+.15,.26); put(fx,ring(),q('navidad')+.75,.14); put(fx,fall(1.0),q('nada')-.1,.14); steps(q('cien')-.1,q('cien')+1.2,30,360,1100,.12); Dg(q('cien')+1.25,1760,.2); [put(fx,ring()[:int(SR*.16)],q('tronar')-.1+i*.14,.16) for i in range(9)]; put(fx,bellring(),q('cliente')-.1,.16); put(fx,fall(.7),q('va',2)-.05,.14); [Fw(q('para')+.5+i*.6,.2) for i in range(6)]; [Dg(q('negocio')-.1+i*.22,1174+i*140,.13) for i in range(4)]
if ID=='maleta':
    put(fx,rumble(2.0),0,.28); put(fx,boing(.5,120),.55,.3); put(fx,rumble(2.4),q('vacaciones')-.4,.4); pasos(q('cargando')-.2,q('equipaje')+.4,.24); put(fx,roll_(2.6),q('trabajador')-.6,.24); Dg(q('eso')+.05,1568,.2); [put(fx,wood(600+70*i),q('rueditas')-.3+i*.18,.7) for i in range(4)]; put(fx,rub(.3),q('correa')-.1,.24); put(fx,roll_(1.6),q('sale')-.1,.22); Bz(q('no'),.24); [ (put(fx,wood(300),a,.8),Bz(a+.45,.2),Th(a+.45,.4)) for a in (q('tienda')-.1,q('tras'),q('tienda',2)+.1)]; [Th(q('carga',2)-.2+i*.31,.28) for i in range(4)]; put(fx,crowd(1.8),q('sí')-.1,.2); put(fx,roll_(2.4),q('hoy')-.2,.18); put(fx,wood(300),q('puerta')+.25,.7); Sp(q('puerta')+.5,.18); put(fx,roll_(4),q('año')-.4,.2); pasos(q('año')-.4,q('gracias')-.1,.13)
if ID=='papelito':
    [put(fx,rub(.18),q('apuntar')-.45+i*.2,.18) for i in range(6)]; put(fx,fall(.7),q('ni')-.1,.12); pasos(q('y'),q('caso')+.3,.13); put(fx,pop_(300),q('pega')-.02,.34); put(fx,rub(.35),q('despega')-.1,.26); put(fx,fall(.5),q('despega')+.1,.1); Th(q('cancelan')-.02,.6); [put(fx,pop_(500+20*i),q('todos')-.35+i*.04,.08) for i in range(26)]; [put(fx,whoosh(.3),q('regalaron')-.1+i*.17,.12) for i in range(8)]; put(fx,crowd(1.6),q('montones')-.2,.16); steps(q('nueve')-.2,q('nueve')+.45,9,440,900,.14); [put(fx,pop_(480+16*i),q('estados')-.4+i*.035,.08) for i in range(24)]; Sp(q('prueban')+.05,.16); put(fx,crowd(1.6),q('prueba')-.1,.16)
if ID=='rendirse':
    [put(fx,whoosh(.4,False),q('abandonan')-.05+i*.16,.2) for i in range(3)]; Th(q('abandonan')+.8,.5); pasos(q('strava')-.1,q('revisó')-.2,.2,.3); pasos(q('revisó'),q('enero')+.3,.1,.17); put(fx,fall(1.3),q('caída')-.1,.17); put(fx,fall(.9),q('rinden')-.1,.14); put(fx,shut(),q('foto'),.5); put(fx,fall(1.2),q('silencio')-.05,.14); [Th(q('faltaron')+i*.42,.3) for i in range(3)]; [Tk(q('faltó')+i*.11,.5) for i in range(9)]; put(fx,shut(),q('fotos')+.05,.5); [Tk(q('escribe')+i*.08,.45) for i in range(8)]; Dg(q('programado'),1568,.18); [Th(q('pesada')-.1+i*.12,.34) for i in range(4)]; pasos(q('arrancan')-.2,q('todos')+.5,.16,.2); pasos(q('pero'),q('sigue')+.2,.18,.36); put(fx,crowd(1.8),q('marzo')-.1,.2)
if ID=='cuenta':
    put(fx,crowd(1.8),q('esta')-.1,.12); put(fx,rumble(1.4),q('película')-.5,.4); [Tk(q('filma')-.2+i*.07,.5) for i in range(18)]; put(fx,rumble(1.2),q('cohete')-.1,.34); put(fx,whoosh(.6),q('vuelta')-.35,.26); put(fx,crowd(1.4),q('agarran')-.2,.18); put(fx,rumble(1.9),q('verdad')-.2,.75); steps(q('quinientos')-.1,q('quinientos')+.7,18,360,1050,.12); put(fx,rumble(1.8),q('siguieron'),.4); [put(fx,bip(880,.08),q('gritó')+i*.24,.12) for i in range(9)]; put(fx,crowd(2.4),q('gritó')-.1,.16); [Fw(q('1979')+i*.32,.24) for i in range(5)]; put(fx,crowd(2.2),q('1979')-.1,.22); put(fx,bellring(),q('despierta')-.05,.2); put(fx,rise(1.6),q('tres',3)+.2,.1); [Fw(q('feliz')+.1+i*.2,.24) for i in range(12)]; put(fx,crowd(3),q('feliz'),.26); put(fx,gong(523),q('2027')-.05,.22); Sp(q('2027'),.26)
Sp(END+.05,.2); P(END+.75,620,.26)
# ---- voz ----
vo=np.zeros(N); duck=np.ones(N)
if VOZ:
    raw=subprocess.run(['ffmpeg','-v','error','-i',VOZ,'-af','highpass=f=75,equalizer=f=3200:t=q:w=1.1:g=1.5,acompressor=threshold=-20dB:ratio=2.6:attack=8:release=120:makeup=2','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout
    v=np.frombuffer(raw,np.float32).astype(float)[:N]; vo[:len(v)]=v
    w=int(.05*SR); cs=np.cumsum(np.concatenate([np.zeros(w),vo**2])); e=np.sqrt(np.maximum(0,(cs[w:]-cs[:-w])/w)); g=np.clip(e/.06,0,1); h=int(.28*SR); K=np.hanning(h)/np.hanning(h).sum(); L=2**int(np.ceil(np.log2(N+h))); g=np.fft.irfft(np.fft.rfft(g,L)*np.fft.rfft(K,L),L)[h//2:h//2+N]; duck=1-.55*np.clip(g,0,1)
mus/=np.abs(mus).max(); fx/=np.abs(fx).max()
# gancho limpio: efectos y música más bajos mientras se dice la primera frase
hk=np.interp(np.arange(N)/SR,[0,.06,1.35,1.8],[.8,.34,.34,1])[:,None]
if VOZ: fx*=hk; mus*=np.maximum(hk,.6)
mix=vo[:,None]*.95+mus*duck[:,None]*.34+fx*.36
fade=np.ones(N); f=int(.9*SR); fade[-f:]=np.linspace(1,0,f); mix*=fade[:,None]; mix/=max(1,np.abs(mix).max()/.97); sf.write(f'out/{ID}.wav',mix,SR,subtype='PCM_24'); print(ID,round(DUR,2),'s')

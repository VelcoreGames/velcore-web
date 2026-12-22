"""Música y efectos originales (sintetizados) + voz -> out/mezcla.wav"""
import numpy as np, subprocess, soundfile as sf
SR=48000; DUR=63.2; N=int(SR*DUR); rng=np.random.default_rng(24)
def tt(d): return np.arange(int(SR*d))/SR
def env(n,a=.005,r=.05):
    e=np.ones(n); A=max(1,int(a*SR)); R=max(1,int(r*SR)); e[:A]=np.linspace(0,1,A); e[-R:]*=np.linspace(1,0,R); return e
def lp(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(f/fc)**4),len(x))
def hp(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X*(f/fc)**4/(1+(f/fc)**4),len(x))
def put(b,x,t,g=1,pan=0):
    i=int(t*SR); 
    if i>=N or i<0: return
    x=x[:N-i]; b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.2; b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
# ---- instrumentos ----
def bell(f,d=1.4): 
    t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in ((1,1,3.2),(2.0,.45,4.5),(3.01,.28,7),(5.4,.12,12)))*env(len(t),.002,.1)
def pluck(f,d=.5):
    t=tt(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.exp(-t*8)*env(len(t),.003,.05)
def bass(f,d=.42):
    t=tt(d); return np.tanh(1.6*(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)))*np.exp(-t*4)*env(len(t),.006,.06)
def pad(fs,d):
    t=tt(d); x=sum(np.sin(2*np.pi*f*t+p)+.5*np.sin(2*np.pi*f*1.004*t)+.25*np.sin(4*np.pi*f*t) for f,p in zip(fs,(0,1,2,3))); return x/len(fs)*env(len(t),.25,.35)
def sleigh(d=.09): return hp(rng.standard_normal(int(SR*d)),6500)*np.exp(-tt(d)*42)
def kick(): t=tt(.22); return np.sin(2*np.pi*(48*t+60*(1-np.exp(-t*30))/30*1.6))*np.exp(-t*15)
def clap(): t=tt(.16); return lp(hp(rng.standard_normal(len(t)),900),6000)*np.exp(-t*26)
m=lambda n:440*2**((n-69)/12)
# ---- música: 112 bpm, C – Am – F – G ----
mus=np.zeros((N,2)); B=60/112; CH=[(48,(60,64,67)),(45,(57,60,64)),(41,(57,60,65)),(43,(55,59,62))]
MEL=[[79,None,76,79,None,81,79,None],[76,None,72,76,None,79,76,None],[77,None,72,77,None,81,79,77],[74,None,79,78,79,None,83,None]]
end=59.2; k=0; t0=0.0
while k*4*B<DUR:
    s=t0+k*4*B; r,c=CH[k%4]; full=s>3.8
    if s<end:
        put(mus,pad([m(n) for n in c],4*B+.3),s,.10)
        for b in range(8):
            u=s+b*B/2
            if u>=end: break
            put(mus,sleigh(),u,.085 if b%2==0 else .05,.35)
            if full: put(mus,pluck(m(c[b%3]+12)),u,.075,-.4 if b%2 else .4)
            n=MEL[k%4][b]
            if n and (k//4)%2==(0 if s<20 else 1) or (n and s>47): put(mus,bell(m(n)),u,.055,.15)
        for b in range(4):
            u=s+b*B
            if u>=end: break
            if full: put(mus,bass(m(r-12+(12 if b==3 else 0))),u,.17); put(mus,kick(),u,.2)
            if full and b%2: put(mus,clap(),u,.05)
    k+=1
# acorde final
for i,n in enumerate((48,55,60,64,67,72,76,79)): put(mus,bell(m(n),3.2),59.25+i*.045,.10,(i-4)/8)
put(mus,pad([m(n) for n in (48,60,64,67)],3.9),59.2,.13)
# ---- efectos ----
fx=np.zeros((N,2))
def whoosh(d=.42,up=True):
    n=int(SR*d); x=rng.standard_normal(n); out=np.zeros(n); W=6; e=np.sin(np.linspace(0,np.pi,n))**1.6
    for i in range(W):
        a,b=i*n//W,(i+1)*n//W; fc=(500+i*900) if up else (5200-i*800); y=lp(x,fc); w=np.interp(np.arange(n),[a-n//W,(a+b)//2,b+n//W],[0,1,0]); out+=y*w
    return out*e
def pop_(f=520): t=tt(.12); return np.sin(2*np.pi*(f*t+f*1.4*t*t*3))*np.exp(-t*34)*env(len(t),.002,.02)
def ding(f=1318): return bell(f,1.1)
def thud(): t=tt(.35); return (np.sin(2*np.pi*(55*t+8*(1-np.exp(-t*25))))*np.exp(-t*11)+.35*lp(rng.standard_normal(len(t)),900)*np.exp(-t*30))
def tick(): t=tt(.035); return hp(rng.standard_normal(len(t)),2500)*np.exp(-t*130)
def buzz(): t=tt(.26); return np.tanh(2.4*np.sin(2*np.pi*155*t)+1.2*np.sin(2*np.pi*233*t))*env(len(t),.004,.08)*.5
def rise(d=.5): t=tt(d); return np.sin(2*np.pi*(280*t+520*t*t))*np.linspace(0,1,len(t))**1.5*env(len(t),.01,.03)
def spark(): 
    x=np.zeros(int(SR*.9)); 
    for i,n in enumerate((84,88,91,96,100)): y=bell(m(n),.5); j=int(i*.055*SR); x[j:j+len(y)]+=y[:len(x)-j]*.6
    return x
def flash(): t=tt(.05); return hp(rng.standard_normal(len(t)),1500)*np.exp(-t*70)
def steps(a,b,n,f0,f1,g):
    for i in range(n): put(fx,pop_(f0+(f1-f0)*i/max(1,n-1)),a+(b-a)*i/max(1,n-1),g)
for s in (3.8,6.3,9.88,13.1,18.66,23.05,27.2,30.28,34.1,38.0,43.8,47.1,51.85,57.05): put(fx,whoosh(up=bool(int(s*10)%2)),s-.08,.20)
put(fx,pop_(400),.35,.25); put(fx,rise(.45),2.1,.10); put(fx,whoosh(.5),2.42,.24); put(fx,spark(),2.58,.17); put(fx,thud(),2.62,.28); put(fx,pop_(620),3.05,.32)
put(fx,flash(),4.92,.25); put(fx,flash(),5.08,.18); put(fx,thud(),5.58,.55)
steps(6.72,7.35,12,500,900,.10); put(fx,ding(1046),7.4,.14); put(fx,flash(),8.78,.25); put(fx,ding(1568),8.82,.20); put(fx,pop_(500),9.5,.25)
put(fx,pop_(480),10.02,.25); put(fx,buzz(),10.92,.20); put(fx,pop_(540),11.2,.25); put(fx,buzz(),12.16,.20); put(fx,pop_(420),12.45,.22)
for i in range(6): put(fx,lp(rng.standard_normal(int(SR*.06)),2600)*np.exp(-tt(.06)*60),13.45+i*.3,.22)   # pasos en la nieve
put(fx,pop_(560),15.7,.28); put(fx,buzz(),17.02,.18); put(fx,pop_(620),17.74,.34); put(fx,spark(),17.8,.13)
put(fx,flash(),19.73,.28); put(fx,ding(1760),19.76,.22); put(fx,pop_(480),20.5,.24); put(fx,thud(),22.02,.45); put(fx,spark(),22.06,.17)
steps(23.44,23.9,8,520,820,.10); put(fx,pop_(500),25.0,.2); steps(24.78,26.5,14,480,980,.15)
put(fx,flash(),27.45,.2); put(fx,thud(),28.48,.34); put(fx,pop_(640),28.5,.25); steps(29.42,29.68,8,520,900,.14); put(fx,spark(),29.7,.2); put(fx,thud(),29.7,.4)
for s in (30.5,30.62,30.74,31.3): put(fx,pop_(460+int(s*100)%90),s,.2)
put(fx,tick(),31.66,.5); put(fx,ding(1174),31.68,.14)
for i in range(6): put(fx,tick(),32.8+i*.2,.4)
steps(35.78,36.73,10,420,1100,.22); put(fx,ding(2093),36.78,.20)
for i in range(14): put(fx,tick(),38.45+i*.05,.14)
steps(39.75,40.15,5,700,1100,.22); put(fx,pop_(560),40.25,.25); put(fx,rise(.55),41.75,.10); put(fx,ding(1568),42.35,.2)
put(fx,pop_(420),44.85,.24); put(fx,whoosh(.32),46.2,.26); put(fx,thud(),46.55,.62); put(fx,ding(1318),46.58,.14)
put(fx,ding(1046),47.32,.15); put(fx,pop_(420),47.57,.25)
for i in range(4): put(fx,pop_(480+i*60),48.0+i*.17,.2)
put(fx,spark(),49.84,.19); steps(50.45,50.95,3,620,820,.26)
put(fx,tick(),53.62,.7); put(fx,ding(1318),53.66,.16)
for i,s in enumerate((54.82,55.55,56.35)): put(fx,pop_(520+i*70),s,.26); put(fx,ding(1174+i*200),s+.32,.12)
put(fx,whoosh(.3),58.4,.26); put(fx,thud(),58.69,.62); put(fx,spark(),59.25,.2); put(fx,pop_(620),59.95,.26)
# ---- voz ----
raw=subprocess.run(['ffmpeg','-v','error','-i','../voz.mp3','-af','highpass=f=75,equalizer=f=3200:t=q:w=1.1:g=1.5,acompressor=threshold=-20dB:ratio=2.6:attack=8:release=120:makeup=2','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.float32).astype(float); vo=np.zeros(N); vo[:len(v)]=v[:N]
# la música baja cuando hay voz
w=int(.05*SR); e=np.sqrt(np.convolve(vo**2,np.ones(w)/w,'same')); g=np.clip(e/.06,0,1); h=int(.28*SR); g=np.convolve(g,np.hanning(h)/np.hanning(h).sum(),'same'); duck=1-.55*g
mus/=np.abs(mus).max(); fx/=np.abs(fx).max()
mix=vo[:,None]*.95+mus*duck[:,None]*.34+fx*.36
fade=np.ones(N); f=int(.9*SR); fade[-f:]=np.linspace(1,0,f); mix*=fade[:,None]
mix/=max(1,np.abs(mix).max()/.97); sf.write('out/mezcla.wav',mix,SR,subtype='PCM_24')
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
a,b=int(7*SR),int(57*SR); print('voz %.1f  música %.1f  efectos %.1f dBFS'%(rms(vo[a:b]*.95),rms((mus*duck[:,None])[a:b]*.34),rms(fx[a:b]*.36)))

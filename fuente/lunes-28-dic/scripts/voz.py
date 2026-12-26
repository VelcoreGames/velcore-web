"""Pasa la voz de ElevenLabs a tiempos por palabra.  python3 scripts/voz.py <id> voz/<id>.mp3  -> src/data/<id>.json y voz/<id>.wav"""
import sys,json,re,unicodedata,difflib,subprocess,numpy as np,sherpa_onnx,soundfile as sf
sys.path.insert(0,'scripts'); import guion
ID,MP3=sys.argv[1:3]; d='/home/claude/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
# quita silencio del inicio y deja 0.10 s
subprocess.run(['ffmpeg','-v','error','-y','-i',MP3,'-af','silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08','-ar','48000','-ac','1',f'voz/{ID}.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'voz/{ID}.wav','-ar','16000','/tmp/a16.wav'],check=True)
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',num_threads=2,model_type='nemo_transducer')
a,sr=sf.read('/tmp/a16.wav',dtype='float32'); s=r.create_stream(); s.accept_waveform(sr,a); r.decode_stream(s); res=s.result
print(len(a)/sr,'s'); print(res.text)
ws=[]
for t,x in zip(res.tokens,res.timestamps):
    if t.startswith((' ','▁')) or not ws: ws.append([t.strip(' ▁'),x])
    else: ws[-1][0]+=t
n=lambda w:re.sub(r'[^a-z0-9%]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
ws=[w for w in ws if n(w[0])]; T=guion.toks(ID); A=[n(w[0]).replace('velcor','velcore').replace('velcoree','velcore') for w in ws]; B=[n(w) for w,_ in T]; out=[None]*len(B)
for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if op=='equal' or (op=='replace' and i2-i1==j2-j1):
        for k in range(j2-j1): out[j1+k]=float(ws[i1+k][1])
    elif op=='replace':
        for k in range(j2-j1): out[j1+k]=float(np.interp(k/(j2-j1),np.linspace(0,1,i2-i1,endpoint=False),[ws[i][1] for i in range(i1,i2)]))
    if op!='equal': print(op,A[i1:i2],'->',B[j1:j2])
ok=[i for i,x in enumerate(out) if x is not None]; out=list(np.interp(range(len(B)),ok,[out[i] for i in ok]))
for i in range(1,len(out)): out[i]=max(out[i],out[i-1]+.03)
for i in range(1,len(out)-1):  # palabras pegadas (13 mil): se reparten
    if out[i]-out[i-1]<.06: out[i]=out[i-1]+min(.45,(out[i+1]-out[i-1])*.45)
guion.guarda(ID,out); print('faltaban',len(B)-len(ok),'palabras; termina en',round(out[-1],2))

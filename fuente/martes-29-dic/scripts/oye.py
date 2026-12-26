"""Transcribe varios audios y muestra diferencias contra el guion. python3 scripts/oye.py <id> a.mp3 b.mp3"""
import sys,re,unicodedata,difflib,subprocess,sherpa_onnx,soundfile as sf,numpy as np
sys.path.insert(0,'scripts'); import guion
d='/home/claude/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',num_threads=2,model_type='nemo_transducer')
n=lambda w:re.sub(r'[^a-z0-9%]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
B=[n(w) for w,_ in guion.toks(sys.argv[1])]
for f in sys.argv[2:]:
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ar','16000','-ac','1','/tmp/o16.wav'],check=True)
    a,sr=sf.read('/tmp/o16.wav',dtype='float32'); s=r.create_stream(); s.accept_waveform(sr,a); r.decode_stream(s)
    print('==',f,round(len(a)/sr,1),'s pico',round(float(abs(a).max()),2)); print(s.result.text)
    A=[n(w) for w in s.result.text.split()]
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if op!='equal': print('  ',op,A[i1:i2],'->',B[j1:j2])
    # pausas largas
    w=sr//50; e=np.sqrt((a[:len(a)//w*w].reshape(-1,w)**2).mean(1)); q=e<.008; i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if (j-i)/50>.75: print('   pausa',round(i/50,2),round((j-i)/50,2),'s')
            i=j
        else: i+=1

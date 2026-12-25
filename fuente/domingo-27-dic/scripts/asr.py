import sherpa_onnx, soundfile as sf, json
d='asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',num_threads=2,model_type='nemo_transducer')
a,sr=sf.read('voz16.wav',dtype='float32')
s=r.create_stream(); s.accept_waveform(sr,a); r.decode_stream(s)
res=s.result
print(res.text)
json.dump({'tokens':list(res.tokens),'ts':list(res.timestamps)},open('asr.json','w'),ensure_ascii=False)

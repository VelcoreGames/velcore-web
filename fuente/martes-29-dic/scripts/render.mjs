// node scripts/render.mjs <id> <salida.mp4> [escala] [t0 t1]   (sin audio; por partes, se puede repetir solo un tramo)
import {bundle} from '@remotion/bundler'; import {renderMedia, selectComposition} from '@remotion/renderer'; import path from 'path';
const exe='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';
const [id,out,sc='1',a,b]=process.argv.slice(2); const serveUrl=await bundle({entryPoint:path.resolve('src/index.ts')});
const composition=await selectComposition({serveUrl,id,browserExecutable:exe}); const N=composition.durationInFrames; const F=(x)=>Math.max(0,Math.min(N-1,Math.round(x*30)));
const fin=+sc<1; let l=0;
await renderMedia({serveUrl,composition,codec:'h264',outputLocation:out,muted:true,scale:+sc,crf:fin?24:17,x264Preset:fin?'veryfast':'medium',imageFormat:'jpeg',jpegQuality:fin?80:95,concurrency:2,browserExecutable:exe,frameRange:a?[F(+a),F(+b)-1]:null,onProgress:({progress})=>{const p=Math.floor(progress*10);if(p>l){l=p;console.log(id,p*10+'%')}}});
console.log('listo',out);

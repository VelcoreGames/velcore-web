// node scripts/vista10.mjs salida.png id:t1,t2,... id:t1,...  -> una sola hoja con instantes de varios videos
import {bundle} from '@remotion/bundler'; import {renderStill, selectComposition, openBrowser} from '@remotion/renderer'; import fs from 'fs'; import path from 'path'; import {execSync} from 'child_process';
const exe='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'; const [out,...a]=process.argv.slice(2); const d='/tmp/st-mix'; fs.rmSync(d,{recursive:true,force:true}); fs.mkdirSync(d);
const serveUrl=await bundle({entryPoint:path.resolve('src/index.ts')}); const br=await openBrowser('chrome',{browserExecutable:exe}); const Q=[]; let k=0;
for(const x of a){const [id,ts]=x.split(':'); const c=await selectComposition({serveUrl,id,puppeteerInstance:br,browserExecutable:exe}); for(const t of ts.split(',')) Q.push([c,+t,`${String(k++).padStart(3,'0')}-${t.padStart(6,'0')}`]);}
const w=async()=>{while(Q.length){const [c,t,n]=Q.shift(); await renderStill({serveUrl,composition:c,output:`${d}/${n}.jpg`,frame:Math.min(c.durationInFrames-1,Math.round(t*30)),imageFormat:'jpeg',jpegQuality:85,scale:0.3,puppeteerInstance:br,browserExecutable:exe,overwrite:true});}}; await Promise.all([w(),w()]); await br.close({silent:true});
execSync(`python3 scripts/hoja.py mix && mv /tmp/hoja-mix.png ${out}`);

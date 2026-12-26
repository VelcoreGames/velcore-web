// node scripts/vista.mjs <id> [paso | t1 t2 ...]  -> hoja de fotogramas en /tmp/hoja-<id>.png
import {bundle} from '@remotion/bundler'; import {renderStill, selectComposition, openBrowser} from '@remotion/renderer'; import fs from 'fs'; import path from 'path'; import {execSync} from 'child_process';
const exe='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';
const [id,...a]=process.argv.slice(2); const d=`/tmp/st-${id}`; fs.rmSync(d,{recursive:true,force:true}); fs.mkdirSync(d,{recursive:true});
const serveUrl=await bundle({entryPoint:path.resolve('src/index.ts')}); const br=await openBrowser('chrome',{browserExecutable:exe});
const c=await selectComposition({serveUrl,id,puppeteerInstance:br,browserExecutable:exe}); const T=c.durationInFrames/30;
let ts=a.map(Number); if(ts.length<2){const st=ts[0]||1.25; ts=[];for(let t=0.6;t<T;t+=st)ts.push(t);}
const q=[...ts]; const w=async()=>{while(q.length){const t=q.shift(); await renderStill({serveUrl,composition:c,output:`${d}/${t.toFixed(2).padStart(6,'0')}.jpg`,frame:Math.min(c.durationInFrames-1,Math.round(t*30)),imageFormat:'jpeg',jpegQuality:85,scale:ts.length>14?0.3:0.5,puppeteerInstance:br,browserExecutable:exe,overwrite:true});}};
await Promise.all([w(),w()]); await br.close({silent:true});
execSync(`python3 scripts/hoja.py ${id}`,{stdio:'inherit'});

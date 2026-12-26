// node scripts/stills.mjs 1.2 3.4 ...  -> fotogramas en /tmp/st
import {bundle} from '@remotion/bundler'; import {renderStill, selectComposition, openBrowser} from '@remotion/renderer'; import fs from 'fs'; import path from 'path';
const exe='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';
const ts=process.argv.slice(2).map(Number); fs.mkdirSync('/tmp/st',{recursive:true});
const serveUrl=await bundle({entryPoint:path.resolve('src/index.ts')}); const br=await openBrowser('chrome',{browserExecutable:exe});
const composition=await selectComposition({serveUrl,id:'Japon',puppeteerInstance:br,browserExecutable:exe});
for(const t of ts) await renderStill({serveUrl,composition,output:`/tmp/st/${t.toFixed(2).padStart(5,'0')}.jpg`,frame:Math.min(composition.durationInFrames-1,Math.round(t*30)),imageFormat:'jpeg',jpegQuality:88,scale:0.5,puppeteerInstance:br,browserExecutable:exe,overwrite:true});
await br.close({silent:true});

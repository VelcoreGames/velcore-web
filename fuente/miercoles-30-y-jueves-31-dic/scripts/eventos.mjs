// node scripts/eventos.mjs [ids...] -> out/ev-<id>.json : segundos en que aparece cada cosa, para poner los efectos de sonido
import {createRequire} from 'module'; import fs from 'fs'; import path from 'path'; const require=createRequire(import.meta.url);
const esbuild=require('esbuild');
globalThis.window=globalThis; globalThis.addEventListener=()=>{}; globalThis.removeEventListener=()=>{}; globalThis.location={href:'http://x/',origin:'http://x',pathname:'/',search:'',hostname:'x'}; globalThis.FontFace=class{load(){return Promise.resolve(this)}}; globalThis.document={fonts:{add(){}},createElement:()=>({style:{},setAttribute(){},appendChild(){}}),head:{appendChild(){}},addEventListener(){},body:{}};
const N={llantas:'Llantas',preguntas:'Preguntas',disco:'Disco',carrito:'Carrito',bloques:'Bloques',mensaje:'Mensaje',maleta:'Maleta',papelito:'Papelito',rendirse:'Rendirse',cuenta:'Cuenta'};
const ids=process.argv.length>2?process.argv.slice(2):Object.keys(N);
fs.writeFileSync('src/_ev.ts',ids.map(i=>`export {${N[i]} as ${i}} from './${i}';`).join('\n')+`\nexport {renderToStaticMarkup} from 'react-dom/server';\nexport {createElement} from 'react';`);
await esbuild.build({entryPoints:['src/_ev.ts'],bundle:true,platform:'node',format:'cjs',outfile:'/tmp/_ev.cjs',jsx:'transform',logLevel:'error',loader:{'.json':'json'},nodePaths:[path.resolve('node_modules')]});
const M=require('/tmp/_ev.cjs'); fs.unlinkSync('src/_ev.ts');
for(const id of ids){ const {END,sc}=M[id].info; const E={}; const add=(k,s,x)=>{const K=k+s.toFixed(2); if(s>=0&&!E[K])E[K]={k,s:+s.toFixed(3),x};};
  sc.forEach(([a,X],i)=>{ add('cut',a); const b=i<sc.length-1?sc[i+1][0]:END; let pc={},lb;
    for(let t=Math.max(0,a-0.1);t<b;t+=1/20){ globalThis.__ev=[]; M.renderToStaticMarkup(M.createElement('svg',null,M.createElement(X,{t}))); const c={};
      for(const [k,s,x] of globalThis.__ev){ if(k==='beep'){ if(x!==lb&&t>=a){lb=x;add('beep',t,x);} } else if(s===-1) c[k]=(c[k]||0)+1; else if(s>a-0.6&&s<b+0.1) add(k,Math.max(s,k==='pop'?a-0.1:0),x); }
      for(const k of ['x','ok']) if((c[k]||0)>(pc[k]||0)) add(k,t); pc=c; } });
  const L=Object.values(E).sort((p,q)=>p.s-q.s); fs.writeFileSync(`out/ev-${id}.json`,JSON.stringify({END,ev:L})); const n={}; L.forEach(e=>n[e.k]=(n[e.k]||0)+1); console.log(id,END.toFixed(2),JSON.stringify(n)); }
process.exit(0);

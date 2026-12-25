import asyncio,sys,importlib
from pathlib import Path
from playwright.async_api import async_playwright
from PIL import Image
H=Path(__file__).parent; sys.path.insert(0,str(H))
import kit,sq
for m in ('d27','d28','d29','d30','d31'):
    try: importlib.import_module(m)
    except ModuleNotFoundError as e:
        if e.name!=m: raise
O=H/'out'; O.mkdir(exist_ok=True); only=sys.argv[1:]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1080})
        for n,html in kit.P:
            if only and not any(o in n for o in only): continue
            f=H/f'{n}.html'; f.write_text(sq.transform(n,html),encoding='utf8')
            await pg.goto(f.as_uri()); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
            r=await pg.evaluate("""()=>{const M=document.querySelector('main'),k=document.querySelector('.fit');k.style.position='relative';
              const mh=M.getBoundingClientRect().height,L=1080-67.5;let z=.7,ok=()=>{const r=k.getBoundingClientRect();if(r.height>mh-6)return false;
              for(const e of k.querySelectorAll('*')){if(e.closest('[data-free]'))continue;const q=e.getBoundingClientRect();if(q.width&&(q.right>L||q.left<67))return false;}return true;};
              let best=.7;for(let t=.7;t<=1.42;t+=.02){k.style.zoom=t;if(ok())best=t;}
              k.style.zoom=best;const r=k.getBoundingClientRect();
              const cut=[...k.querySelectorAll('*')].filter(e=>e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflow!='visible'&&e.clientWidth).map(e=>e.className+'').slice(0,4);
              const small=[...k.querySelectorAll('p,span,b,small,div')].filter(e=>e.children.length==0&&e.textContent.trim()).map(e=>parseFloat(getComputedStyle(e).fontSize)*best).reduce((a,c)=>Math.min(a,c),99);
              return {zoom:+best.toFixed(2),libre:Math.round(mh-r.height),h1:Math.round(document.querySelector('h1').getBoundingClientRect().height),pie:Math.round(document.querySelector('footer').getBoundingClientRect().bottom),cut,min:+small.toFixed(1)}}""")
            await pg.wait_for_timeout(60); print(n,r)
            await pg.screenshot(path=str(O/f'{n}.png')); Image.open(O/f'{n}.png').convert('RGB').save(O/f'{n}.jpg',quality=93,subsampling=0)
        await b.close()
asyncio.run(main())

"""Render cuadrado (1080 × 1080), fondo blanco: out-sq/<nombre>.png y .jpg"""
import asyncio, sys
from pathlib import Path
from playwright.async_api import async_playwright
from PIL import Image
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import posts, servicios, sq
OUT = HERE / 'out-sq'; OUT.mkdir(exist_ok=True)
only = set(sys.argv[1:])
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': 1080}, device_scale_factor=1)
        for name, html in posts.P:
            if only and not any(o in name for o in only): continue
            f = HERE / f'{name}-sq.html'
            f.write_text(sq.transform(name, html), encoding='utf8')
            await pg.goto(f.as_uri()); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            z = await pg.evaluate("""async () => {
              const main=document.querySelector('main'); const kids=[...main.children];
              const M=main.getBoundingClientRect(); const limitR=1080-66;
              const ok=()=>{const top=Math.min(...kids.map(k=>k.getBoundingClientRect().top)); const bot=Math.max(...kids.map(k=>k.getBoundingClientRect().bottom));
                 if(bot-top>M.height-24) return false;
                 for(const e of main.querySelectorAll('*')){if(e.closest('.conf'))continue; const r=e.getBoundingClientRect(); if(r.width&&r.right>limitR+0.5) return false;}
                 return true;};
              let z=1.0;
              for(let t=1.0;t<=1.40001;t+=0.02){kids.forEach(k=>k.style.zoom=t); await new Promise(r=>requestAnimationFrame(r)); if(ok()) z=t; else break;}
              kids.forEach(k=>k.style.zoom=z); return Math.round(z*100)/100;}""")
            await pg.wait_for_timeout(80)
            info = await pg.evaluate("""() => {
              const main=document.querySelector('main'); const mr=main.getBoundingClientRect();
              const ft=document.querySelector('footer').getBoundingClientRect();
              let over=[]; document.querySelectorAll('main *').forEach(e=>{const r=e.getBoundingClientRect(); if(r.width&&r.bottom>mr.bottom+1&&!e.closest('.conf')&&!e.classList.contains('big')) over.push((e.className||e.tagName)+':'+Math.round(r.bottom-mr.bottom))});
              let wide=[]; document.querySelectorAll('main *').forEach(e=>{const r=e.getBoundingClientRect(); if(r.width&&r.right>1080-66&&!e.closest('.conf')&&!e.classList.contains('glow')) wide.push((e.className||e.tagName)+':'+Math.round(r.right))});
              const kids=[...main.children]; const top=Math.min(...kids.map(k=>k.getBoundingClientRect().top)); const bot=Math.max(...kids.map(k=>k.getBoundingClientRect().bottom));
              return {free: Math.round(mr.height-(bot-top)), footer: Math.round(ft.bottom), overflow: over.slice(0,5), wide: wide.slice(0,5)};
            }""")
            print(name, 'zoom', z, info)
            png = OUT / f'{name}.png'
            await pg.screenshot(path=str(png))
            Image.open(png).convert('RGB').save(OUT / f'{name}.jpg', quality=92)
        await b.close()
asyncio.run(main())

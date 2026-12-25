"""Piezas comunes de la semana 5 (fiestas y tendencias), ya en estilo claro."""
from base import page, ICON
N='#0a1b5e'
def gl(a='left:-200px;top:320px',b='right:-180px;top:120px'):
    return [f'background:rgba(30,61,255,.10);width:620px;height:620px;{a}',f'background:rgba(139,92,246,.10);width:560px;height:560px;{b}']
CSS="""
.g2{display:grid;gap:18px}
.t{font:700 21px/1.22 Sora,sans-serif;letter-spacing:-.012em;color:#0a1b5e}
.s{font:400 17px/1.38 Roboto,sans-serif;color:rgba(10,27,94,.74)}
.m{font:600 12.5px/1.25 'JetBrains Mono',monospace;letter-spacing:.11em;text-transform:uppercase;color:rgba(10,27,94,.6)}
.src{font:500 13px/1.3 'JetBrains Mono',monospace;letter-spacing:.09em;text-transform:uppercase;color:rgba(10,27,94,.58);margin-top:16px}
.k{background:#fff;border:1px solid rgba(30,40,100,.10);border-radius:22px;box-shadow:0 18px 44px rgba(20,30,90,.09),0 2px 6px rgba(20,30,90,.05)}
.gr{background:linear-gradient(135deg,#1e3dff,#8b5cf6);color:#fff}
.li{display:flex;gap:14px;align-items:flex-start}
.nn{flex:none;width:38px;height:38px;border-radius:50%;background:linear-gradient(135deg,#1e3dff,#8b5cf6);display:grid;place-items:center;font:700 18px/1 Sora;color:#fff;box-shadow:0 6px 16px rgba(64,70,255,.32)}
.ok,.no{flex:none;width:28px;height:28px}
.pill{display:inline-block;font:700 12.5px/1 'JetBrains Mono',monospace;letter-spacing:.11em;padding:8px 12px;border-radius:9px;text-transform:uppercase}
.pb{color:#1e3dff;background:rgba(30,61,255,.09)}.pg{color:#15803d;background:rgba(22,163,74,.12)}.pr{color:#c02a55;background:rgba(224,67,106,.11)}.pp{color:#7c3aed;background:rgba(139,92,246,.13)}.pa{color:#965a00;background:rgba(240,160,0,.16)}.pk{color:#b62cc9;background:rgba(217,70,239,.12)}
"""
OK='<svg class="ok" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="rgba(22,163,74,.13)" stroke="#16a34a" stroke-width="1.6"/><path d="M7 12.4l3.2 3.1L17.2 8.6" fill="none" stroke="#16a34a" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
NO='<svg class="no" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="rgba(224,67,106,.12)" stroke="#e0436a" stroke-width="1.6"/><path d="M8.3 8.3l7.4 7.4M15.7 8.3l-7.4 7.4" fill="none" stroke="#e0436a" stroke-width="2.4" stroke-linecap="round"/></svg>'
def arrow(w=30,c='#1e3dff',r=0): return f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" style="transform:rotate({r}deg);flex:none"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def li(mark,t,s=''): return f'<div class="li">{mark}<div><p class="t">{t}</p>'+(f'<p class="s" style="margin-top:4px">{s}</p>' if s else '')+'</div></div>'
def nums(items,gap=20): return f'<div class="g2" style="gap:{gap}px">'+''.join(li(f'<span class="nn">{i}</span>',*x) for i,x in enumerate(items,1))+'</div>'
def checks(items,gap=20,mk=OK): return f'<div class="g2" style="gap:{gap}px">'+''.join(li(mk,*x) for x in items)+'</div>'
P=[]
def post(name,tag,title,sub,body,foot,css='',g=None):
    P.append((name,page(tag,title,sub,f'<div class="fit">{body}</div>',foot,g or gl(),CSS+css)))

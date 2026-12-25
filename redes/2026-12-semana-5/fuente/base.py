"""Plantilla común de los posts de Velcore (1080 × 1350), según claude/imagenes-velcore.md."""
import re
from pathlib import Path

HERE = Path(__file__).parent
LOGO = (Path('/home/claude/velcore-web/media/velcore-logo.svg').read_text())
LOGO = re.sub(r'<svg ', '<svg class="logo" fill="#f3f5ff" ', LOGO, count=1)

ICON = {
    'check': '<svg viewBox="0 0 24 24" class="ic"><circle cx="12" cy="12" r="11" fill="rgba(37,211,102,.16)" stroke="#25d366" stroke-width="1.6"/><path d="M7 12.4l3.2 3.1L17.2 8.6" fill="none" stroke="#25d366" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'x': '<svg viewBox="0 0 24 24" class="ic"><circle cx="12" cy="12" r="11" fill="rgba(255,122,144,.14)" stroke="#ff7a90" stroke-width="1.6"/><path d="M8.3 8.3l7.4 7.4M15.7 8.3l-7.4 7.4" fill="none" stroke="#ff7a90" stroke-width="2.4" stroke-linecap="round"/></svg>',
    'box': '<svg viewBox="0 0 24 24" class="ic"><circle cx="12" cy="12" r="11" fill="none" stroke="rgba(214,222,255,.45)" stroke-width="1.6"/></svg>',
    'arrow': '<svg viewBox="0 0 24 24" width="24" height="24"><path d="M7 17L17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'right': '<svg viewBox="0 0 24 24" width="30" height="30"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="#8aa6ff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'down': '<svg viewBox="0 0 24 24" width="30" height="30"><path d="M12 4v15M6 13l6 6 6-6" fill="none" stroke="#8aa6ff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'bolt': '<svg viewBox="0 0 24 24" width="22" height="22"><path d="M13 2L4 14h7l-1 8 9-12h-7l1-8z" fill="#25d366"/></svg>',
    'star': '<svg viewBox="0 0 24 24" width="22" height="22"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4L2.8 9.5l6.4-.8z" fill="#ffc94d"/></svg>',
    'search': '<svg viewBox="0 0 24 24" width="26" height="26"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="#8aa6ff" stroke-width="2.2"/><path d="M15.5 15.5L21 21" stroke="#8aa6ff" stroke-width="2.4" stroke-linecap="round"/></svg>',
}

CSS = """
@font-face{font-family:Sora;src:url(fonts/Sora.ttf) format('truetype');font-weight:100 900}
@font-face{font-family:Roboto;src:url(fonts/Roboto.ttf) format('truetype');font-weight:100 900}
@font-face{font-family:'JetBrains Mono';src:url(fonts/JetBrainsMono.ttf) format('truetype');font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{position:relative;background:radial-gradient(120% 90% at 50% 45%,#131623 0%,#0b0d15 55%,#050507 100%);color:#f3f5ff;font-family:Roboto,sans-serif;-webkit-font-smoothing:antialiased}
.glow{position:absolute;border-radius:50%;filter:blur(90px);pointer-events:none}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(214,222,255,.10) 1px,transparent 1.2px);background-size:30px 30px;
 -webkit-mask-image:radial-gradient(70% 60% at 50% 50%,transparent 20%,#000 100%);mask-image:radial-gradient(70% 60% at 50% 50%,transparent 20%,#000 100%)}
.post{position:absolute;inset:0;padding:68px 80px 64px;display:flex;flex-direction:column}
header{display:flex;align-items:center;justify-content:space-between;height:50px}
.logo{width:129px;height:50px;display:block}
.tag{font:500 16px/1 'JetBrains Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:#8aa6ff;border:1px solid rgba(138,166,255,.38);background:rgba(30,61,255,.10);border-radius:999px;padding:11px 18px}
h1{font:800 80px/1.0 Sora,sans-serif;letter-spacing:-.045em;margin-top:44px;color:#f3f5ff}
.g{background:linear-gradient(100deg,#5b78ff 0%,#2fb6ff 40%,#a07bff 80%,#d36cf0 100%);-webkit-background-clip:text;background-clip:text;color:transparent;padding-bottom:.06em}
.sub{font:400 26px/1.35 Roboto,sans-serif;color:rgba(243,245,255,.74);margin-top:20px}
.sub b{color:#f3f5ff;font-weight:600}
main{flex:1;position:relative;margin-top:34px;display:flex;flex-direction:column;justify-content:center;min-height:0}
footer{display:flex;align-items:center;justify-content:space-between;border-top:1px solid rgba(214,222,255,.12);padding-top:28px;margin-top:22px;gap:30px}
footer p{font:400 21px/1.4 Roboto,sans-serif;color:rgba(243,245,255,.74);max-width:560px}
.btn{display:inline-flex;align-items:center;gap:12px;font:600 26px/1 Sora,sans-serif;color:#fff;background:linear-gradient(120deg,#1e3dff,#3d5cff);border-radius:999px;padding:20px 30px;box-shadow:0 12px 40px rgba(30,61,255,.45),inset 0 1px 0 rgba(255,255,255,.22);white-space:nowrap}
.card{background:rgba(19,22,35,.78);border:1px solid rgba(214,222,255,.12);border-radius:26px;box-shadow:0 24px 60px rgba(0,0,0,.35)}
.num{flex:none;width:46px;height:46px;border-radius:50%;background:linear-gradient(135deg,#1e3dff,#8b5cf6);display:grid;place-items:center;font:700 20px/1 Sora,sans-serif;color:#fff;box-shadow:0 6px 18px rgba(64,70,255,.4)}
.chip{display:inline-flex;align-items:center;gap:8px;background:rgba(243,245,255,.06);border:1px solid rgba(214,222,255,.16);border-radius:14px;padding:10px 16px;font:600 19px/1 Sora,sans-serif;color:#f3f5ff}
.mono{font:500 14px/1.3 'JetBrains Mono',monospace;letter-spacing:.12em;text-transform:uppercase;color:rgba(243,245,255,.52)}
.ic{width:30px;height:30px;flex:none}
.item{display:flex;gap:16px;align-items:flex-start}
.item b{display:block;font:700 25px/1.25 Sora,sans-serif;letter-spacing:-.01em;color:#f3f5ff}
.item span{display:block;font:400 20px/1.4 Roboto,sans-serif;color:rgba(243,245,255,.72);margin-top:5px}
.item span.num{display:grid;margin-top:0;font:700 21px/1 Sora,sans-serif;color:#fff}
.green{color:#25d366}.red{color:#ff7a90}.acc{color:#8aa6ff}
.nb{white-space:nowrap}
"""


def page(tag, title, sub, body, foot, glows, extra_css=''):
    g = ''.join(f'<div class="glow" style="{s}"></div>' for s in glows)
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}{extra_css}</style></head>
<body>{g}<div class="dots"></div>
<div class="post">
<header>{LOGO}<span class="tag">{tag}</span></header>
<h1>{title}</h1>
{f'<p class="sub">{sub}</p>' if sub else ''}
<main>{body}</main>
<footer><p>{foot}</p><span class="btn">velcore.com.mx {ICON['arrow']}</span></footer>
</div></body></html>"""


BLUE = 'background:rgba(30,61,255,.28)'
PURPLE = 'background:rgba(139,92,246,.18)'

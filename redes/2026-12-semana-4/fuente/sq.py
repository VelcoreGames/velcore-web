"""Versión cuadrada (1080 × 1080) y en fondo blanco de los posts."""
import re
from pathlib import Path
import base
LOGO_COLOR = (Path(__file__).parent / "logo-color.svg").read_text()

# Colores del tema oscuro -> tema claro (mismos colores de Velcore, ajustados para leerse sobre blanco)
LIGHT_MAP = [
    ('rgba(19,22,35,.78)', '#ffffff'),
    ('rgba(243,245,255,', 'rgba(10,27,94,'),
    ('rgba(214,222,255,', 'rgba(30,40,100,'),
    ('#f3f5ff', '#0a1b5e'),
    ('#8aa6ff', '#1e3dff'),
    ('#9db4ff', '#1e3dff'),
    ('#c7d3ff', '#1e3dff'),
    ('#25d366', '#16a34a'),
    ('rgba(37,211,102,', 'rgba(22,163,74,'),
    ('#ff7a90', '#e0436a'),
    ('rgba(255,122,144,', 'rgba(224,67,106,'),
    ('#ffc94d', '#f0a000'),
    ('#2fb6ff', '#00a8ff'),
    ('#d36cf0', '#d946ef'),
    ('#a07bff', '#8b5cf6'),
    ('#5b78ff', '#3d5cff'),
    ('rgba(138,166,255,', 'rgba(30,61,255,'),
    ('rgba(0,0,0,.35)', 'rgba(20,30,90,.10)'),
    ('rgba(30,61,255,.28)', 'rgba(30,61,255,.10)'),   # destello azul
    ('rgba(139,92,246,.18)', 'rgba(139,92,246,.09)'),  # destello morado
]

LIGHT_CSS = """
body{background:radial-gradient(120% 100% at 50% 40%,#ffffff 0%,#fbfcff 60%,#f3f5fd 100%)!important}
.g{background:linear-gradient(100deg,#1e3dff 0%,#0090e0 36%,#8b5cf6 72%,#d946ef 100%)!important;-webkit-background-clip:text!important;background-clip:text!important;color:transparent!important}
.card{box-shadow:0 18px 44px rgba(20,30,90,.09),0 2px 6px rgba(20,30,90,.05)!important;border-color:rgba(30,40,100,.10)!important}
.tag{background:rgba(30,61,255,.06)!important;border-color:rgba(30,61,255,.28)!important}
.btn{box-shadow:0 12px 30px rgba(30,61,255,.30),inset 0 1px 0 rgba(255,255,255,.25)!important}
.dots{opacity:.55}
.lg,.green,.live,.up,.aut .k,.ve{color:#15803d!important}
.warn b{color:#a86400!important}
.mu{color:#0079c2!important}.cn{color:#b62cc9!important}.co{color:#7c3aed!important}
.o:after{background:rgba(10,27,94,.10)!important}.n:after{background:rgba(255,255,255,.28)!important}
.o{background:#ffffff!important;border-color:rgba(30,40,100,.14)!important;box-shadow:0 18px 44px rgba(20,30,90,.08)}
.n{box-shadow:0 24px 60px rgba(30,61,255,.30)!important}
"""

SQ_CSS = """
html,body{height:1080px!important}
header{height:66px!important}.logo{width:170px!important;height:66px!important}
.post{padding:56px 68px 50px!important}
h1{font-size:64px!important;margin-top:32px!important}
.sub{font-size:21px!important;margin-top:14px!important}
main{margin-top:24px!important}
footer{padding-top:20px!important;margin-top:16px!important}
footer p{font-size:18px!important;max-width:520px!important}
.btn{font-size:22px!important;padding:16px 26px!important}
.btn svg{width:20px;height:20px}
.tag{font-size:14px!important;padding:9px 15px!important}
.item b{font-size:21px!important}
.item span{font-size:16.5px!important;margin-top:3px!important}
.item span.num,.num{width:38px!important;height:38px!important;font-size:18px!important}
.item{gap:13px!important}
.ic{width:26px!important;height:26px!important}
.mono{font-size:12.5px!important}
.chip{font-size:17px!important;padding:9px 14px!important}
main [style*="flex-direction:column;gap"]{gap:14px!important}
main p.mono[style]{margin-top:14px!important}
"""

PER = {
    '26-1-navidad-ya-paso': """
main>div{grid-template-columns:380px 1fr!important;gap:34px!important}
.ban{margin:14px!important;padding:14px 16px!important}.ban p{font-size:20px!important}
.lbl{font-size:11px!important;margin-bottom:8px!important;padding:6px 9px!important}
.bar{padding:12px 16px!important}.bar .u{font-size:12px!important}
.prods{margin:0 14px 16px!important}.prods div{height:62px!important}
.mid svg{width:24px;height:24px}
""",
    '26-2-full-o-envio-propio': """
.cols{gap:18px!important}.opt{padding:20px 22px 20px!important}
.opt h3{font-size:26px!important;margin-bottom:6px!important}.badge{font-size:18px!important;padding:6px 11px 6px 8px!important}
.opt .who{font-size:16.5px!important;margin-bottom:14px!important}.opt .item b{font-size:18.5px!important}
.warn{font-size:15.5px!important;margin-top:14px!important;padding:10px 12px!important}
.rec{gap:18px!important;margin-top:14px!important}.rec div{padding:14px 16px!important;font-size:17px!important}.rec b{font-size:12px!important;margin-bottom:7px!important}
""",
    '27-1-seo-google': """
.serp{padding:20px 24px 22px!important}.sbar{font-size:18px!important;padding:10px 16px!important}
.res{margin-top:16px!important;padding-left:46px!important}.fav{width:28px!important;height:28px!important;font-size:13px!important}
.site b{font-size:16px!important}.site span{font-size:13px!important}
.tl{font-size:23px!important;margin-top:10px!important}.sn{font-size:17px!important;margin-top:8px!important}
.pinl{left:-46px!important;width:32px!important;height:32px!important;font-size:15px!important}
.grid4{gap:16px 26px!important;margin-top:22px!important}
""",
    '27-2-automatizar-tareas': """
.rows{gap:14px!important}.row{grid-template-columns:1fr 40px 1.3fr!important;gap:10px!important}
.man,.aut{padding:16px 18px!important;min-height:104px!important}
.man p{font-size:19.5px!important}.aut p{font-size:17.5px!important}.k{font-size:11px!important;margin-bottom:6px!important}
.tog{width:38px!important;height:22px!important}.tog:after{width:16px!important;height:16px!important}
.row svg{width:24px;height:24px}
.q{font-size:17px!important;padding:10px 16px!important;margin-top:18px!important}
""",
    '28-1-preguntas-mercado-libre': """
main>div:first-child{grid-template-columns:420px 1fr!important;gap:30px!important}
.qa{padding:20px 22px!important}.qh{font-size:12px!important;margin-bottom:12px!important}
.qq{font-size:19px!important;padding-bottom:12px!important}.qq .ic2{width:30px!important;height:30px!important}
.ans{margin-top:12px!important;padding:12px 14px!important;font-size:17px!important}.al{font-size:12px!important;margin-bottom:6px!important}
""",
    '28-2-antes-del-logo': """
main>div{grid-template-columns:1fr 250px!important;gap:22px!important}
.qs{gap:12px!important}.qc{padding:18px 20px!important;gap:16px!important}
.qc b{font-size:24px!important}.qc span{font-size:16.5px!important;margin-top:6px!important}
.mood{padding:18px!important;gap:12px!important}.lp{min-height:110px!important;font-size:17px!important}
.sw{gap:9px!important}.sw i{width:38px!important;height:38px!important}.aa{font-size:46px!important}.aa small{font-size:17px!important}
.mood p:last-child{font-size:16px!important}
""",
    '29-1-antes-de-anuncios': """
main>div{grid-template-columns:1fr 380px!important;gap:28px!important}
.dash{padding:18px 20px!important}.dh{margin-bottom:12px!important}.dh b{font-size:18px!important}
.met div{padding:12px!important}.met strong{font-size:24px!important}.met small{font-size:11px!important}
.acos{padding:14px!important;margin-top:10px!important}.acos strong{font-size:36px!important}.acos p{font-size:15px!important}
.bars{height:64px!important;margin-top:12px!important}
main div[style*="margin-top:26px"]{margin-top:16px!important}
""",
    '29-2-semana-de-contenido': """
.week{padding:4px 24px!important}.d{grid-template-columns:72px 1fr auto!important;gap:16px!important;padding:11px 0!important}
.d b{font-size:22px!important}.day{font-size:14px!important;padding:8px 0!important}.t{font-size:12px!important;padding:7px 10px!important}
""",
    '30-1-enero-tambien-se-vende': """
main>div{grid-template-columns:340px 1fr!important;gap:30px!important}
.cal{padding:16px!important}.cal h4{font-size:24px!important;margin-bottom:10px!important}
.cg{gap:4px!important}.cg i{font-size:14px!important;padding:8px 0!important}.cg span{font-size:11px!important;padding:4px 0!important}
.up{font-size:15px!important;margin-top:10px!important}.up svg{width:22px;height:22px}
""",
    '30-2-resenas': """
main>div:first-child{grid-template-columns:360px 1fr!important;gap:30px!important}
.rv{padding:18px 20px!important}.rt strong{font-size:42px!important}.rt small{font-size:15px!important}
.rvi{margin-top:10px!important;padding:12px 14px!important}.rvi p{font-size:16px!important}.rvi em{font-size:12px!important}
.st svg{width:18px;height:18px}.rvi .st svg{width:15px!important;height:15px!important}
""",
    '31-1-propositos-2027': """
.list{padding:8px 28px!important}.li{padding:14px 0!important;gap:18px!important}
.li b{font-size:24px!important}.li small{font-size:16px!important}.cb{width:36px!important;height:36px!important}
.stamp{font-size:12px!important;padding:10px 14px!important;top:-18px!important}
""",
    '31-2-gracias-2026': """
.flip{width:340px!important;height:196px!important;font-size:94px!important;border-radius:26px!important}
.conf{top:-50px!important;transform:scaleY(.72);transform-origin:top}
.yr svg{width:44px;height:44px}
.thanks{margin-top:34px!important;font-size:22px!important}
.svc{margin-top:22px!important;gap:10px!important}
""",
}


def transform(name, html):
    html = html.replace(base.LOGO, LOGO_COLOR)
    for a, b in LIGHT_MAP:
        html = html.replace(a, b)
    extra = LIGHT_CSS + SQ_CSS + PER.get(name, '')
    return html.replace('</style>', extra + '</style>', 1)

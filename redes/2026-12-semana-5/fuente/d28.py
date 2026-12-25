from kit import *
paloma='<svg viewBox="0 0 220 170" width="{w}"><path d="M20 98c26 2 44-6 60-24C70 40 88 14 128 6c-6 22-2 38 12 50 14-8 34-6 42 8l22 8-20 10c-2 44-38 72-86 68-34-2-62-20-78-52z" fill="#fff" stroke="#1e3dff" stroke-width="5" stroke-linejoin="round"/><path d="M84 78c10 26 34 38 62 34" fill="none" stroke="#1e3dff" stroke-width="5" stroke-linecap="round"/><circle cx="168" cy="68" r="5" fill="#0a1b5e"/><path d="M96 148l-6 16M116 151l-4 15" stroke="#f0a000" stroke-width="5" stroke-linecap="round"/></svg>'
# 28-1
def fr(q,a): return f'<div class="k fr"><p class="q">“{q}”</p><div class="an">{NO}<p class="s">{a}</p></div></div>'
post('28-1-frases-de-inocentada','Día de los Inocentes','4 frases que suenan<br><span class="g">a inocentada.</span>','Si te las dicen para venderte algo, inocente palomita…',
f"""<div class="pal">{paloma.format(w=128)}</div><div class="gg">
{fr('Te garantizo el primer lugar en Google.','Nadie puede garantizarlo. Lo dice el propio Google.')}
{fr('Con 10 mil seguidores comprados vas a vender.','Inflan el número, pero no preguntan ni compran.')}
{fr('Haz tu página y olvídate de ella.','Precios, fotos y horarios cambian. Tu página también.')}
{fr('Si tu producto es bueno, se vende solo.','Primero lo tienen que encontrar.')}
</div><p class="src">Fuente sobre el primer lugar: Google, Centro de la Búsqueda</p>""",'Te hablamos claro, sin promesas de inocentada.',"""
.fit{position:relative}.pal{position:absolute;right:4px;top:-112px;transform:rotate(-4deg)}
.gg{display:grid;grid-template-columns:1fr 1fr;gap:18px}.fr{padding:24px 24px 22px;display:flex;flex-direction:column;justify-content:space-between;gap:18px;min-height:182px}
.q{font:700 24px/1.24 Sora;letter-spacing:-.018em;color:#0a1b5e}.an{display:flex;gap:12px;align-items:flex-start;border-top:1px dashed rgba(30,40,100,.2);padding-top:14px;min-height:64px}.an .s{font-size:17.5px}
""")
# 28-2
post('28-2-no-es-broma-es-estafa','Día de los Inocentes','Este mensaje no es broma.<br><span class="g">Es una estafa.</span>','Busca asustar a los negocios que tienen página en redes. Así lo reconoces:',
f"""<div style="display:grid;grid-template-columns:410px 1fr;gap:40px;align-items:center">
<div class="k ms"><p class="m" style="text-align:center;margin-bottom:16px">Ejemplo ilustrativo</p>
<div class="hd"><span class="av">!</span><div><p class="t" style="font-size:18px">Soporte de Páginas <b class="mk">1</b></p><p class="s" style="font-size:14.5px">Mensaje nuevo</p></div></div>
<div class="bx">Tu página <u>será eliminada en </u><span class="nw"><u>24 horas</u> <b class="mk">2</b></span> por infringir las normas. Si crees que es un error, <u>confirma tu </u><span class="nw"><u>contraseña</u> <b class="mk">3</b></span> en este enlace:<span class="lk">soporte-paginas-24h.ejemplo <b class="mk">4</b></span></div></div>
{nums([('No es una cuenta oficial','Cualquiera puede ponerse “Soporte”.'),('Te mete prisa','Quieren que actúes sin pensar.'),('Te pide la contraseña','Nunca la des por mensaje.'),('El enlace es raro','No es el sitio real de la red social.')],20)}
</div><div class="k do"><p class="t">Qué hacer:</p><p class="s">No abras el enlace, repórtalo y activa la verificación en dos pasos.</p></div>""",'Cuidamos las redes de tu negocio.',"""
.ms{padding:22px}.hd{display:flex;gap:14px;align-items:center;margin-bottom:14px}.av{width:50px;height:50px;border-radius:50%;background:#e0436a;color:#fff;display:grid;place-items:center;font:800 28px/1 Sora}
.nw{white-space:nowrap}.bx{background:#eef1ff;border-radius:18px 18px 18px 5px;padding:18px;font:400 18.5px/1.5 Roboto;color:#0a1b5e}.bx u{text-decoration-color:#e0436a;text-decoration-thickness:2.5px;text-underline-offset:4px}
.mk{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;background:#e0436a;color:#fff;font:700 13.5px/1 Sora;vertical-align:2px}.lk{display:block;margin-top:12px;color:#1e3dff;font-weight:500}
.nn{background:#e0436a;box-shadow:0 6px 16px rgba(224,67,106,.28)}
.do{margin-top:24px;padding:16px 24px;display:flex;gap:14px;align-items:center;background:linear-gradient(100deg,#eafaf0,#fff);border-color:rgba(22,163,74,.28)}.do .t{white-space:nowrap}
""")
# 28-3 lo que pediste vs lo que llegó
def mug(w,c='#1e3dff',c2='#8b5cf6'): return f'<svg viewBox="0 0 148 120" width="{w}"><defs><linearGradient id="mg{w}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><path d="M98 34h14a22 22 0 0 1 0 50H98" fill="none" stroke="{c}" stroke-width="12"/><path d="M14 16h88v66a26 26 0 0 1-26 26H40a26 26 0 0 1-26-26z" fill="url(#mg{w})"/><ellipse cx="58" cy="16" rx="44" ry="9" fill="{c2}"/><path d="M58 76c-14-9-20-16-20-24a10 10 0 0 1 20-3 10 10 0 0 1 20 3c0 8-6 15-20 24z" fill="#fff"/></svg>'
post('28-3-lo-que-pedi-lo-que-llego','Día de los Inocentes','Que tu foto no sea<br><span class="g">una inocentada.</span>','La foto promete. Si llega otra cosa, viene el reclamo.',
f"""<div class="vs"><div class="k v1"><span class="pill pb">Lo que vio</span><div class="ph">{mug(210)}</div></div>
<div class="k v2"><span class="pill pr">Lo que llegó</span><div class="ph">{mug(66)}<div class="rl"><i></i><span>5 cm</span></div></div></div></div>
<div class="tp">{li(OK,'Muestra el tamaño','En una mano o junto a algo conocido.')}{li(OK,'Escribe las medidas','En la foto y en la descripción.')}{li(OK,'Usa el color real','Con luz natural y sin filtros.')}{li(OK,'Di qué incluye','Y también lo que no incluye.')}</div>
<p class="src">Ejemplo ilustrativo</p>""",'Fotos y publicaciones que venden sin sorpresas.',"""
.vs{display:grid;grid-template-columns:1fr 1fr;gap:20px}.vs>div{padding:18px;height:262px;display:flex;flex-direction:column}.v1{background:linear-gradient(150deg,#eef1ff,#fff)}.v2{background:linear-gradient(150deg,#fff0f4,#fff)}
.vs .pill{align-self:flex-start}.ph{flex:1;display:flex;align-items:center;justify-content:center;gap:20px}.rl{display:flex;align-items:center;gap:8px}.rl i{width:12px;height:56px;border:2.5px solid #e0436a;border-right:0}.rl span{font:700 20px/1 Sora;color:#c02a55}
.tp{display:grid;grid-template-columns:1fr 1fr;gap:18px 30px;margin-top:26px}
""")
# 28-4 IA
post('28-4-ya-compran-con-ia','Tendencia','Tus clientes ya le<br><span class="g">preguntan a la IA.</span>','Antes de comprar, le piden opciones, comparaciones y precios.',
f"""<div style="display:grid;grid-template-columns:330px 1fr;gap:42px;align-items:center">
<div class="k dn"><svg viewBox="0 0 200 200" width="236"><defs><linearGradient id="dg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1e3dff"/><stop offset="1" stop-color="#d946ef"/></linearGradient></defs><circle cx="100" cy="100" r="80" fill="none" stroke="#e3e8fb" stroke-width="22"/><circle cx="100" cy="100" r="80" fill="none" stroke="url(#dg)" stroke-width="22" stroke-dasharray="{502.65*.53:.1f} 502.65" transform="rotate(-90 100 100)"/><text x="100" y="118" text-anchor="middle" font-family="Sora" font-weight="800" font-size="50" letter-spacing="-2.5" fill="#0a1b5e">53%</text></svg>
<p class="t" style="font-size:20px">usó IA para sus compras en los últimos 3 meses</p></div>
<div><div class="ask"><span>¿Qué regalo de Reyes compro para una niña de 8 años?</span>{arrow(26,'#fff',-90)}</div>
<p class="m" style="margin:26px 0 16px">Para que también te encuentre a ti</p>
{nums([('Títulos que digan qué es','Producto, material, medida y para quién.'),('Preguntas y respuestas','Escritas en tu página, no en una imagen.'),('Precio, envío y cambios a la vista','Si no lo encuentra, no lo recomienda.')],18)}</div></div>
<p class="src">Fuente: McKinsey, 2026. Unos 21,000 consumidores en 11 mercados.</p>""",'Preparamos tu página para Google y para la IA.',"""
.dn{padding:26px 22px;text-align:center}.dn .t{margin-top:14px}
.ask{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:14px 14px 14px 24px;border-radius:26px;background:#fff;border:2px solid rgba(30,61,255,.32);box-shadow:0 14px 34px rgba(64,70,255,.13);font:500 19px/1.35 Roboto;color:#0a1b5e}.ask svg{background:linear-gradient(135deg,#1e3dff,#8b5cf6);border-radius:50%;padding:10px;width:46px;height:46px}
""")
# 28-5 In/Out → «cadenita»: el que cae
post('28-5-inocente-palomita','Día de los Inocentes','“Lo publico mañana.”<br><span class="g">Inocente palomita.</span>','Las mentirillas que todo dueño de negocio se ha dicho:',
f"""<div class="nt">{''.join(f'<div class="no{i}"><p class="q2">{a}</p><p class="r2">{arrow(20,"#0a1b5e")}<span>{b}</span></p></div>' for i,(a,b) in enumerate([('“Lo publico mañana.”','Programa hoy la semana completa.'),('“Al rato le contesto.”','Deja una respuesta automática.'),('“Me acuerdo sin anotarlo.”','Guarda cada pedido en una lista.'),('“Con el perfil me basta.”','Ten también tu propia página.')]))}</div>
<p class="cta2">¿Cuál te has dicho tú este año?</p>""",'Automatizamos lo que siempre dejas para mañana.',"""
.nt{display:grid;grid-template-columns:1fr 1fr;gap:26px 24px;padding:8px 6px}.nt>div{padding:30px 26px 24px;min-height:196px;display:flex;flex-direction:column;justify-content:space-between;gap:18px;box-shadow:0 18px 34px rgba(20,30,90,.13);position:relative}
.nt>div:before{content:'';position:absolute;left:50%;top:-13px;width:92px;height:26px;margin-left:-46px;background:rgba(30,61,255,.17)}
.no0{background:#fff3c4;transform:rotate(-1.4deg)}.no1{background:#d9f3ff;transform:rotate(1.2deg)}.no2{background:#ffe0ec;transform:rotate(1deg)}.no3{background:#e4dcff;transform:rotate(-1.2deg)}
.q2{font:800 27px/1.15 Sora;letter-spacing:-.025em;color:#0a1b5e}.r2{display:flex;gap:10px;align-items:flex-start;font:500 18.5px/1.35 Roboto;color:#0a1b5e}.r2 svg{margin-top:3px}
.cta2{text-align:center;margin-top:26px;font:700 22px/1.2 Sora;color:#1e3dff}
""")

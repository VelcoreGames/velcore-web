from kit import *
# 31-1 doce uvas
sun='<svg viewBox="0 0 24 24" width="40"><circle cx="12" cy="12" r="5" fill="#fff"/><path d="M12 1.500v3M12 19.500v3M1.500 12h3M19.500 12h3M4.600 4.600l2.100 2.100M17.300 17.300l2.100 2.100M4.600 19.400l2.100-2.100M17.300 6.700l2.100-2.100" stroke="#fff" stroke-width="2.200" stroke-linecap="round"/></svg>'
pen='<svg viewBox="0 0 24 24" width="38"><path d="M4 20l1.200-5L16 4.200a2 2 0 0 1 2.800 0l1 1a2 2 0 0 1 0 2.800L9 18.800z" fill="#fff"/><path d="M14.300 6l3.700 3.700" stroke="#5a8f1c" stroke-width="1.600"/></svg>'
U=[('Ene','6','Reyes'),('Feb','14','San Valentín'),('Mar','28','Pascua'),('Abr','30','Día del Niño'),('May','10','Día de las Madres'),('Jun','20','Día del Padre'),('Jul',sun,'Vacaciones'),('Ago',pen,'Regreso a clases'),('Sep','15','Fiestas Patrias'),('Oct','31','Halloween'),('Nov','26','Black Friday'),('Dic','25','Navidad')]
post('31-1-12-uvas-12-fechas','Hoy se comen las uvas','12 uvas, 12 fechas<br><span class="g">para vender en 2027.</span>','Una por mes. Guárdala y no llegues tarde a ninguna:',
f"""<div class="uv">{''.join(f'<div><div class="u u{i%2}"><small>{m}</small><b>{d}</b></div><p>{n}</p></div>' for i,(m,d,n) in enumerate(U))}</div>
<p class="src" style="text-align:center">Algunas fechas cambian según el país</p>""",'Planeamos tu año completo de campañas.',"""
.uv{display:grid;grid-template-columns:repeat(6,1fr);gap:26px 10px}.uv>div{text-align:center}.u{position:relative;width:118px;height:134px;margin:0 auto;border-radius:50%/52%;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;box-shadow:0 14px 26px rgba(50,70,20,.24),inset -10px -14px 22px rgba(0,0,0,.14)}
.u:before{content:'';position:absolute;left:11px;top:34px;width:13px;height:34px;border-radius:50%;background:rgba(255,255,255,.4);transform:rotate(16deg)}.u:after{content:'';position:absolute;top:-13px;left:50%;width:6px;height:18px;margin-left:-3px;border-radius:4px;background:#8a6a3a;transform:rotate(10deg)}
.u0{background:linear-gradient(150deg,#8fc63d,#5a8f1c)}.u1{background:linear-gradient(150deg,#9b6cf7,#6a35d9)}
.u small,.u b{position:relative;z-index:1}.u small{font:700 17px/1 Sora;letter-spacing:.02em}.u b{font:800 48px/1 Sora;letter-spacing:-.05em;margin-top:5px;min-height:48px;display:grid;place-items:center}.uv p{margin-top:12px;font:700 17px/1.18 Sora;letter-spacing:-.015em;color:#0a1b5e}
""")
# 31-2 in/out
def col(c,h,items,mk): return f'<div class="k co {c}"><p class="ch2">{h}</p><div class="g2" style="gap:19px">'+''.join(f'<div class="li" style="align-items:center">{mk}<p class="t">{t}</p></div>' for t in items)+'</div></div>'
post('31-2-se-queda-se-va','Tendencia','Esto se queda en 2026.<br><span class="g">Esto se va a 2027.</span>','La lista de fin de año que todos publican, versión negocio:',
f"""<div class="io">{col('c1','Se queda',['“Precio por inbox”','Fotos borrosas','Publicar cuando me acuerdo','Pedidos en papelitos','Depender de una sola red'],NO)}{col('c2','Se va conmigo',['Precios a la vista','Fotos claras y propias','Contenido programado','Pedidos que se anotan solos','Mi propia página'],OK)}</div>
<p class="cta2">¿Qué más dejas en 2026?</p>""",'Te ayudamos con toda la segunda columna.',"""
.io{display:grid;grid-template-columns:1fr 1fr;gap:20px}.co{padding:28px 24px 30px}.c1{background:linear-gradient(170deg,#fff0f4,#fff 75%)}.c2{background:linear-gradient(170deg,#e9f8ef,#fff 75%);border-color:rgba(22,163,74,.3)}
.ch2{font:800 32px/1 Sora;letter-spacing:-.035em;margin-bottom:24px;color:#c02a55}.c2 .ch2{color:#15803d}.c1 .t{text-decoration:line-through;text-decoration-color:rgba(224,67,106,.55);text-decoration-thickness:2.5px;color:rgba(10,27,94,.72)}.co .t{font-size:20px}
.cta2{text-align:center;margin-top:24px;font:700 22px/1.2 Sora;color:#1e3dff}
""")
# 31-3 maleta
case='''<svg viewBox="0 0 330 430" width="318"><defs><linearGradient id="ms" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1e3dff"/><stop offset="1" stop-color="#8b5cf6"/></linearGradient></defs>
<ellipse cx="165" cy="414" rx="140" ry="13" fill="#dfe5fb"/><path d="M118 88V22a12 12 0 0 1 12-12h70a12 12 0 0 1 12 12v66" fill="none" stroke="#0a1b5e" stroke-width="11"/><rect x="28" y="84" width="274" height="308" rx="34" fill="url(#ms)"/><path d="M78 88v300M252 88v300" stroke="#fff" stroke-opacity=".2" stroke-width="8"/><circle cx="80" cy="400" r="15" fill="#0a1b5e"/><circle cx="250" cy="400" r="15" fill="#0a1b5e"/>
<g transform="rotate(-6 165 180)"><rect x="62" y="136" width="206" height="86" rx="18" fill="#fff"/><text x="165" y="203" text-anchor="middle" font-family="Sora" font-weight="800" font-size="70" letter-spacing="-4" fill="#1e3dff">2027</text></g>
<g transform="rotate(7 100 292)"><circle cx="102" cy="292" r="44" fill="#ffd257"/><path d="M102 262l9 19 21 3-15 14 4 21-19-10-19 10 4-21-15-14 21-3z" fill="#0a1b5e"/></g>
<g transform="rotate(-5 220 280)"><rect x="160" y="252" width="122" height="46" rx="23" fill="#85CED1"/><text x="221" y="282" text-anchor="middle" font-family="Sora" font-weight="700" font-size="20" fill="#0a1b5e">¡Ya abrimos!</text></g>
<g transform="rotate(5 210 345)"><rect x="152" y="320" width="116" height="44" rx="12" fill="#fff"/><path d="M210 357c-14-9-18-14-18-20a9 9 0 0 1 18-3 9 9 0 0 1 18 3c0 6-4 11-18 20z" fill="#e0436a"/></g></svg>'''.replace('font-size="20" fill="#0a1b5e">¡Ya abrimos!','font-size="17" fill="#0a1b5e">¡Más ventas!')
post('31-3-la-maleta-de-tu-negocio','Año Nuevo','Esta noche, saca la maleta<br><span class="g">de tu negocio.</span>','Hay quien sale con ella para viajar más. Tú empácala para vender más.',
f"""<div style="display:grid;grid-template-columns:320px 1fr;gap:46px;align-items:center"><div style="text-align:center">{case}</div>
<div><p class="m" style="margin-bottom:18px">Qué llevar a 2027</p>{checks([('Una página que cargue rápido','La primera impresión es en el celular.'),('Fotos que sí venden','Claras, reales y con medidas.'),('Respuestas automáticas','Para no perder al que escribe de noche.'),('Tu lista de clientes','Venderle a quien ya te compró es más fácil.'),('Una sola meta para enero','Las demás esperan su turno.')],20)}</div></div>""",'¡Feliz Año Nuevo! Nos vemos en 2027.',"")

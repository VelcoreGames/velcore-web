from base import page, ICON, BLUE, PURPLE

I = ICON
P = []  # (archivo, html)


def glows(a, b):
    return [f'{BLUE};width:620px;height:620px;{a}', f'{PURPLE};width:560px;height:560px;{b}']


def checklist(items, icon='check', gap=22, size=None):
    out = []
    for t in items:
        if isinstance(t, tuple):
            b, s = t
            out.append(f'<div class="item">{I[icon]}<div><b>{b}</b><span>{s}</span></div></div>')
        else:
            out.append(f'<div class="item">{I[icon]}<div><b>{t}</b></div></div>')
    return f'<div style="display:flex;flex-direction:column;gap:{gap}px">' + ''.join(out) + '</div>'


def numbered(items, gap=22):
    out = []
    for i, t in enumerate(items, 1):
        if isinstance(t, tuple):
            b, s = t
            out.append(f'<div class="item"><span class="num">{i}</span><div><b>{b}</b><span>{s}</span></div></div>')
        else:
            out.append(f'<div class="item" style="align-items:center"><span class="num">{i}</span><div><b>{t}</b></div></div>')
    return f'<div style="display:flex;flex-direction:column;gap:{gap}px">' + ''.join(out) + '</div>'


# 1 · 26 dic 1 pm · Navidad ya pasó --------------------------------------------------
css1 = """
.store{padding:0;overflow:hidden}
.bar{display:flex;align-items:center;gap:8px;padding:16px 20px;border-bottom:1px solid rgba(214,222,255,.10)}
.bar i{width:11px;height:11px;border-radius:50%;display:block}
.bar .u{margin-left:12px;font:500 15px/1 'JetBrains Mono';color:rgba(243,245,255,.5);letter-spacing:.06em}
.ban{margin:20px;border-radius:18px;padding:22px 24px;position:relative}
.old{background:linear-gradient(120deg,rgba(255,122,144,.18),rgba(211,108,240,.12));border:1px dashed rgba(255,122,144,.5)}
.old p{font:700 25px/1.25 Sora;color:rgba(243,245,255,.55);text-decoration:line-through;text-decoration-color:#ff7a90;text-decoration-thickness:3px}
.new{background:linear-gradient(120deg,rgba(30,61,255,.35),rgba(47,182,255,.18));border:1px solid rgba(91,120,255,.55)}
.new p{font:700 25px/1.25 Sora;color:#f3f5ff}
.lbl{display:inline-block;margin-bottom:12px;font:600 13px/1 'JetBrains Mono';letter-spacing:.12em;padding:7px 11px;border-radius:8px}
.lr{background:rgba(255,122,144,.16);color:#ff7a90}.lg{background:rgba(37,211,102,.16);color:#25d366}
.mid{display:flex;justify-content:center;margin:-6px 0}
.prods{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:0 20px 22px}
.prods div{height:110px;border-radius:14px;background:rgba(243,245,255,.05);border:1px solid rgba(214,222,255,.08)}
"""
b1 = f"""<div style="display:grid;grid-template-columns:450px 1fr;gap:44px;align-items:center">
<div class="card store">
 <div class="bar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><span class="u">TU TIENDA EN LÍNEA</span></div>
 <div class="ban old"><span class="lbl lr">YA NO APLICA</span><p>Pide antes del 24 y llega para Navidad</p></div>
 <div class="mid">{I['down']}</div>
 <div class="ban new"><span class="lbl lg">ACTUALIZADO</span><p>Lo más vendido de diciembre, con envío rápido</p></div>
 <div class="prods"><div></div><div></div><div></div></div>
</div>
{checklist([('Quita banners y textos navideños', 'Fotos de portada, títulos y descripciones.'),
            ('Actualiza tiempos de entrega', 'Que digan la fecha real de enero.'),
            ('Resurte lo que se agotó', 'Lo que se vendió en diciembre se vuelve a buscar.'),
            ('Contesta lo pendiente', 'Preguntas y mensajes de los últimos días.'),
            ('Prepara tus promociones de enero', 'Para la temporada que viene.')], gap=26)}
</div>"""
P.append(('26-1-navidad-ya-paso', page('Cierre de año', 'Navidad ya pasó.<br><span class="g">¿Tu tienda ya lo sabe?</span>',
          '5 cosas que actualizar esta semana para vender en enero:', b1,
          'Dejamos tu tienda lista para empezar 2027.', glows('left:-200px;top:300px', 'right:-160px;bottom:120px'), css1)))

# 2 · 26 dic 6 pm · Full o envío propio ------------------------------------------------
css2 = """
.cols{display:grid;grid-template-columns:1fr 1fr;gap:26px}
.opt{padding:32px 30px 30px}
.opt h3{display:flex;align-items:center;gap:12px;font:800 32px/1 Sora;letter-spacing:-.02em;margin-bottom:8px}
.opt .who{font:400 21px/1.35 Roboto;color:rgba(243,245,255,.66);margin-bottom:26px}
.full{border-color:rgba(37,211,102,.45);box-shadow:0 24px 60px rgba(0,0,0,.35),0 0 0 1px rgba(37,211,102,.12) inset}
.badge{display:inline-flex;align-items:center;gap:6px;background:rgba(37,211,102,.14);border:1px solid rgba(37,211,102,.5);color:#25d366;font:800 22px/1 Sora;letter-spacing:.04em;padding:8px 14px 8px 10px;border-radius:12px}
.opt .item b{font-size:23px}.opt .item{gap:12px}
.warn{margin-top:26px;padding:16px 18px;border-radius:14px;background:rgba(255,201,77,.08);border:1px solid rgba(255,201,77,.3);font:400 20px/1.4 Roboto;color:rgba(243,245,255,.82)}
.warn b{color:#ffc94d;font-weight:700}
.rec{display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:22px}
.rec div{padding:24px 24px;border-radius:18px;background:rgba(30,61,255,.12);border:1px solid rgba(91,120,255,.35);font:500 22px/1.4 Roboto;color:rgba(243,245,255,.85)}
.rec b{display:block;font:700 15px/1 'JetBrains Mono';letter-spacing:.12em;color:#8aa6ff;margin-bottom:10px}
"""
b2 = f"""<div class="cols">
<div class="card opt full"><h3><span class="badge">{I['bolt']}FULL</span></h3>
 <p class="who">Mercado Libre hace la logística por ti.</p>
 {checklist(['Guarda tu inventario en sus centros de distribución', 'Empaca y envía cada pedido', 'Entregas más rápidas'], gap=20)}
 <p class="warn"><b>Ojo:</b> pagas almacenamiento si tu producto se queda mucho tiempo guardado.</p>
</div>
<div class="card opt"><h3>Envío propio</h3>
 <p class="who">Tú guardas y preparas tus pedidos.</p>
 {checklist(['Tu inventario se queda contigo', 'Tú empacas cada pedido', 'Control total de tu stock'], gap=20)}
 <p class="warn"><b>Ojo:</b> más trabajo diario, y entregar a tiempo depende de ti.</p>
</div></div>
<div class="rec"><div><b>CONVIENE FULL SI…</b>vendes seguido los mismos productos.</div><div><b>CONVIENE ENVÍO PROPIO SI…</b>tienes mucho catálogo que se vende poco.</div></div>
<p class="mono" style="margin-top:18px">Fuente: Mercado Libre, Mercado Envíos Full</p>"""
P.append(('26-2-full-o-envio-propio', page('Mercado Libre', 'Full o envío propio:<br><span class="g">¿cuál te conviene?</span>',
          'Las dos formas de enviar en Mercado Libre, lado a lado.', b2,
          'Te ayudamos a elegir y a operar tus envíos en Mercado&nbsp;Libre.', glows('right:-220px;top:260px', 'left:-180px;bottom:80px'), css2)))

# 3 · 27 dic 1 pm · SEO -----------------------------------------------------------------
css3 = """
.serp{padding:30px 34px 34px}
.sbar{display:flex;align-items:center;gap:14px;border:1px solid rgba(214,222,255,.18);border-radius:999px;padding:14px 22px;font:400 22px/1 Roboto;color:#f3f5ff;background:rgba(243,245,255,.04)}
.res{margin-top:24px;position:relative}
.site{display:flex;align-items:center;gap:12px}
.fav{width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,#ff9ec4,#d36cf0);display:grid;place-items:center;font:800 15px/1 Sora;color:#fff}
.site b{display:block;font:500 18px/1.2 Roboto;color:#f3f5ff}.site span{font:400 15px/1.2 Roboto;color:rgba(243,245,255,.55)}
.tl{margin-top:14px;font:500 29px/1.25 Roboto;color:#9db4ff;position:relative}
.sn{margin-top:12px;font:400 21px/1.45 Roboto;color:rgba(243,245,255,.7);position:relative}
.hl{outline:2px dashed rgba(91,120,255,.7);outline-offset:6px;border-radius:6px}
.pinl{position:absolute;left:-50px;top:2px;width:36px;height:36px;font-size:17px}
.res{padding-left:50px}
.grid4{display:grid;grid-template-columns:1fr 1fr;gap:28px 34px;margin-top:40px}
"""
b3 = f"""<div class="card serp">
 <div class="sbar">{I['search']}pastelería a domicilio</div>
 <div class="res">
  <div class="site"><span class="fav">N</span><div><b>Pastelería Nube</b><span>pasteleria-nube.com</span></div></div>
  <div class="tl"><span class="num pinl">1</span><span class="hl">Pastelería Nube | Pasteles a domicilio y por encargo</span></div>
  <div class="sn"><span class="num pinl">2</span><span class="hl" style="display:inline-block">Pasteles personalizados con entrega a domicilio. Pide en línea y elige el día de entrega.</span></div>
 </div>
</div>
<div class="grid4">
 <div class="item"><span class="num">1</span><div><b>Un título por página</b><span>Lo que vendes + tu marca. Google lo usa para el título del resultado.</span></div></div>
 <div class="item"><span class="num">2</span><div><b>Una buena descripción</b><span>Un resumen que invite al clic. A veces Google la muestra abajo.</span></div></div>
 <div class="item"><span class="num">3</span><div><b>Un encabezado claro</b><span>Qué haces, en una frase, arriba de todo.</span></div></div>
 <div class="item"><span class="num">4</span><div><b>Rápida y en celular</b><span>Que cargue rápido y se vea bien en cualquier pantalla.</span></div></div>
</div>
<p class="mono" style="margin-top:30px">Fuente: Google Search Central · Ejemplo ilustrativo</p>"""
P.append(('27-1-seo-google', page('Páginas web', 'Lo que Google muestra<br>de ti, <span class="g">lo escribes tú.</span>',
          'El título y la descripción de tu resultado salen de tu propia página.', b3,
          'Hacemos páginas pensadas para Google y para tus clientes.', glows('left:-240px;top:200px', 'right:-200px;bottom:160px'), css3)))

# 4 · 27 dic 6 pm · Automatización --------------------------------------------------------
css4 = """
.rows{display:flex;flex-direction:column;gap:26px}
.row{display:grid;grid-template-columns:1fr 54px 1.25fr;align-items:center;gap:14px}
.man,.aut{padding:28px 26px;border-radius:20px;min-height:150px;display:flex;flex-direction:column;justify-content:center}
.man{background:rgba(255,122,144,.07);border:1px solid rgba(255,122,144,.28)}
.aut{background:rgba(37,211,102,.08);border:1px solid rgba(37,211,102,.38)}
.k{display:inline-block;font:600 13px/1 'JetBrains Mono';letter-spacing:.12em;margin-bottom:10px}
.man .k{color:#ff7a90}.aut .k{color:#25d366}
.man p{font:700 25px/1.3 Sora;color:rgba(243,245,255,.8)}
.aut p{font:500 22px/1.4 Roboto;color:#f3f5ff}
.tog{display:inline-block;width:46px;height:26px;border-radius:999px;background:#25d366;position:relative;vertical-align:middle;margin-left:8px}
.tog:after{content:'';position:absolute;right:3px;top:3px;width:20px;height:20px;border-radius:50%;background:#fff}
.q{margin-top:30px;align-self:flex-start}
"""
rows = [('Confirmar cada pedido', 'Mensaje automático con número de pedido y fecha de entrega.'),
        ('Contestar las mismas preguntas', 'Respuestas automáticas en WhatsApp, a cualquier hora.'),
        ('Armar el reporte de ventas', 'Un reporte que te llega solo cada lunes.')]
b4 = '<div class="rows">' + ''.join(
    f'<div class="row"><div class="man"><span class="k">A MANO</span><p>{a}</p></div><div style="display:grid;place-items:center">{I["right"]}</div>'
    f'<div class="aut"><span class="k">AUTOMÁTICO <span class="tog"></span></span><p>{b}</p></div></div>' for a, b in rows) + '</div>'
b4 += '<span class="chip q" style="font-size:21px;padding:14px 20px">¿Cuántas horas a la semana se te van en esto?</span>'
P.append(('27-2-automatizar-tareas', page('Automatización', '3 tareas que ya no<br>deberías <span class="g">hacer a mano.</span>',
          'Lo que hoy te quita horas puede hacerse solo:', b4,
          'Automatizamos tu negocio para que vendas sin estar pegado al celular.', glows('right:-200px;top:320px', 'left:-200px;bottom:60px'), css4)))

# 5 · 28 dic 1 pm · Preguntas en Mercado Libre ----------------------------------------
css5 = """
.qa{padding:30px 30px}
.qh{font:700 15px/1 'JetBrains Mono';letter-spacing:.12em;color:rgba(243,245,255,.5);margin-bottom:18px}
.qq{display:flex;gap:12px;align-items:flex-start;font:500 24px/1.35 Roboto;color:#f3f5ff;padding-bottom:18px;border-bottom:1px solid rgba(214,222,255,.1)}
.qq .ic2{flex:none;width:34px;height:34px;border-radius:50%;background:rgba(243,245,255,.08);display:grid;place-items:center;font:700 16px/1 Sora;color:#8aa6ff}
.ans{margin-top:18px;padding:18px 20px;border-radius:16px;font:400 22px/1.45 Roboto}
.bad{background:rgba(255,122,144,.07);border:1px solid rgba(255,122,144,.3)}
.good{background:rgba(37,211,102,.08);border:1px solid rgba(37,211,102,.4)}
.al{display:flex;align-items:center;gap:8px;font:700 14px/1 'JetBrains Mono';letter-spacing:.12em;margin-bottom:10px}
.al .ic{width:22px;height:22px}
"""
b5 = f"""<div style="display:grid;grid-template-columns:470px 1fr;gap:40px">
<div class="card qa">
 <p class="qh">Preguntas y respuestas</p>
 <div class="qq"><span class="ic2">?</span><span>¿Mantiene el café caliente todo el día?</span></div>
 <div class="ans bad"><div class="al red">{I['x']}ASÍ NO</div>Sí.</div>
 <div class="ans good"><div class="al green">{I['check']}ASÍ SÍ</div>¡Hola! Sí, lo mantiene caliente hasta 12 horas. Tiene envío gratis y te llega mañana. ¡Quedamos atentos!</div>
 <p class="mono" style="margin-top:16px">Ejemplo ilustrativo</p>
</div>
<div style="display:flex;flex-direction:column;justify-content:center">
{numbered([('Contesta rápido', 'Aunque sea de noche o en fin de semana.'),
           ('Responde y agrega un dato', 'Algo que le ayude a decidir: envío, medidas, garantía.'),
           ('Invita a comprar', 'Cierra con una frase amable.'),
           ('Nunca pongas datos de contacto', 'Teléfono, correo ni links: Mercado&nbsp;Libre lo prohíbe.')], gap=26)}
</div></div>
<p class="mono" style="margin-top:18px">Fuente: Políticas de publicación de Mercado Libre</p>"""
P.append(('28-1-preguntas-mercado-libre', page('Mercado Libre', 'Cada pregunta es una<br><span class="g">venta en espera.</span>',
          'La misma pregunta, dos respuestas:', b5,
          'Contestamos las preguntas de tu tienda en Mercado&nbsp;Libre.', glows('left:-220px;top:380px', 'right:-200px;top:120px'), css5)))

# 6 · 28 dic 6 pm · Branding -------------------------------------------------------------
css6 = """
.qs{display:flex;flex-direction:column;gap:20px}
.qc{display:flex;gap:20px;align-items:flex-start;padding:30px 28px}
.qc b{display:block;font:800 32px/1.15 Sora;letter-spacing:-.02em}
.qc span.num{display:grid;margin-top:0;font:700 21px/1 Sora;color:#fff}
.qc span{display:block;margin-top:10px;font:400 21px/1.4 Roboto;color:rgba(243,245,255,.72)}
.mood{padding:26px;display:flex;flex-direction:column;gap:18px}
.lp{flex:1;min-height:170px;border-radius:18px;border:2px dashed rgba(214,222,255,.28);display:grid;place-items:center;font:600 20px/1.3 Sora;color:rgba(243,245,255,.45);text-align:center}
.sw{display:flex;gap:12px}.sw i{width:54px;height:54px;border-radius:50%;display:block;border:1px solid rgba(255,255,255,.15)}
.aa{font:800 64px/1 Sora;letter-spacing:-.04em}
.aa small{font:400 22px/1 Roboto;color:rgba(243,245,255,.6);letter-spacing:0;margin-left:12px}
"""
b6 = f"""<div style="display:grid;grid-template-columns:1fr 300px;gap:28px;align-items:stretch">
<div class="qs">
 <div class="card qc"><span class="num">1</span><div><b>¿A quién le vendes?</b><span>Qué edad tiene, qué le gusta y qué problema le resuelves.</span></div></div>
 <div class="card qc"><span class="num">2</span><div><b>¿Qué te hace diferente?</b><span>Lo que tu competencia no puede decir.</span></div></div>
 <div class="card qc"><span class="num">3</span><div><b>¿Qué quieres que sientan al verte?</b><span>Confianza, lujo, cercanía, diversión…</span></div></div>
</div>
<div class="card mood">
 <p class="mono">Después vienen</p>
 <div class="lp">Tu logo</div>
 <div class="sw"><i style="background:#1e3dff"></i><i style="background:#2fb6ff"></i><i style="background:#d36cf0"></i><i style="background:#f3f5ff"></i></div>
 <div class="aa">Aa<small>tu letra</small></div>
 <p style="font:400 19px/1.4 Roboto;color:rgba(243,245,255,.72)">y tu tono de voz.</p>
</div></div>"""
P.append(('28-2-antes-del-logo', page('Branding', 'Antes de diseñar<br>tu logo, <span class="g">responde esto.</span>',
          'Una marca empieza con respuestas, no con colores.', b6,
          'Creamos tu marca desde la estrategia.', glows('right:-220px;top:260px', 'left:-160px;bottom:120px'), css6)))

# 7 · 29 dic 1 pm · Anuncios --------------------------------------------------------------
css7 = """
.dash{padding:24px 26px}
.dh{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}
.dh b{font:700 21px/1.2 Sora}
.live{font:600 13px/1 'JetBrains Mono';letter-spacing:.1em;color:#25d366;background:rgba(37,211,102,.14);padding:7px 10px;border-radius:8px}
.met{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.met div{padding:16px;border-radius:14px;background:rgba(243,245,255,.05);border:1px solid rgba(214,222,255,.08)}
.met small{display:block;font:500 13px/1.2 'JetBrains Mono';letter-spacing:.08em;color:rgba(243,245,255,.55);text-transform:uppercase}
.met strong{display:block;margin-top:8px;font:800 30px/1 Sora;letter-spacing:-.02em}
.acos{margin-top:12px;padding:18px;border-radius:16px;background:linear-gradient(120deg,rgba(30,61,255,.3),rgba(139,92,246,.2));border:1px solid rgba(91,120,255,.5)}
.acos strong{font:800 46px/1 Sora;letter-spacing:-.03em}
.acos small{display:block;font:500 13px/1.2 'JetBrains Mono';letter-spacing:.1em;color:#c7d3ff;margin-bottom:8px}
.acos p{margin-top:8px;font:400 17px/1.35 Roboto;color:rgba(243,245,255,.8)}
.bars{display:flex;align-items:flex-end;gap:8px;height:110px;margin-top:18px}
.bars i{flex:1;border-radius:6px 6px 2px 2px;background:linear-gradient(180deg,#5b78ff,#1e3dff);display:block}
"""
b7 = f"""<div style="display:grid;grid-template-columns:1fr 430px;gap:36px;align-items:center">
<div>{checklist([('Publicación completa', 'Título, fotos y ficha técnica al 100%.'),
                 ('Precio competitivo', 'Compáralo antes de pagar por clics.'),
                 ('Inventario suficiente', 'Que no se agote a media campaña.'),
                 ('Presupuesto diario fijo', 'Sabes cuánto vas a gastar.'),
                 ('Mides cada venta', 'Cuánto te cuesta en anuncios.')], gap=26)}
 <div style="display:flex;gap:10px;margin-top:26px"><span class="chip">Mercado Ads</span><span class="chip">Amazon Ads</span></div>
</div>
<div class="card dash">
 <div class="dh"><b>Campaña · Termo 1 L</b><span class="live">ACTIVA</span></div>
 <div class="met"><div><small>Inversión</small><strong>$1,000</strong></div><div><small>Ventas por anuncios</small><strong>$4,000</strong></div></div>
 <div class="acos"><small>ACOS</small><strong>25%</strong><p>Lo que gastas en anuncios ÷ lo que vendes con ellos.</p></div>
 <div class="bars"><i style="height:40%"></i><i style="height:55%"></i><i style="height:48%"></i><i style="height:70%"></i><i style="height:62%"></i><i style="height:85%"></i><i style="height:100%"></i></div>
 <p class="mono" style="margin-top:14px">Ejemplo ilustrativo</p>
</div></div>"""
P.append(('29-1-antes-de-anuncios', page('Anuncios', 'Antes de anunciarte,<br><span class="g">revisa esto.</span>',
          'Un anuncio no arregla una mala publicación: <b>solo la muestra a más gente.</b>', b7,
          'Manejamos tus anuncios en Mercado&nbsp;Libre y Amazon.', glows('left:-220px;top:300px', 'right:-180px;top:520px'), css7)))

# 8 · 29 dic 6 pm · Semana de contenido ---------------------------------------------------
css8 = """
.week{padding:10px 30px}
.d{display:grid;grid-template-columns:84px 1fr auto;align-items:center;gap:22px;padding:22px 0;border-bottom:1px solid rgba(214,222,255,.08)}
.d:last-child{border-bottom:0}
.day{font:700 17px/1 'JetBrains Mono';letter-spacing:.1em;color:#8aa6ff;background:rgba(30,61,255,.12);border:1px solid rgba(91,120,255,.35);border-radius:10px;padding:10px 0;text-align:center}
.d b{font:700 27px/1.2 Sora;letter-spacing:-.01em}
.t{font:700 14px/1 'JetBrains Mono';letter-spacing:.12em;padding:9px 12px;border-radius:9px}
.ed{color:#8aa6ff;background:rgba(91,120,255,.16)}.mu{color:#2fb6ff;background:rgba(47,182,255,.14)}
.ve{color:#25d366;background:rgba(37,211,102,.14)}.co{color:#a07bff;background:rgba(160,123,255,.16)}.cn{color:#d36cf0;background:rgba(211,108,240,.14)}
"""
days = [('LUN', 'Un tip útil', 'ed', 'EDUCA'), ('MAR', 'Detrás de cámaras', 'mu', 'MUESTRA'), ('MIÉ', 'Una pregunta frecuente', 'ed', 'EDUCA'),
        ('JUE', 'Un cliente feliz', 'co', 'CONFIANZA'), ('VIE', 'Tu producto estrella', 've', 'VENDE'),
        ('SÁB', 'Un antes y después', 'mu', 'MUESTRA'), ('DOM', 'La historia de tu marca', 'cn', 'CONECTA')]
b8 = '<div class="card week">' + ''.join(f'<div class="d"><span class="day">{a}</span><b>{b}</b><span class="t {c}">{t}</span></div>' for a, b, c, t in days) + '</div>'
P.append(('29-2-semana-de-contenido', page('Redes sociales', '7 días de contenido<br><span class="g">sin quedarte en blanco.</span>',
          'Guarda este calendario y adáptalo a tu negocio:', b8,
          'Planeamos y creamos el contenido de tus redes.', glows('right:-240px;top:240px', 'left:-200px;bottom:100px'), css8)))

# 9 · 30 dic 1 pm · Enero también se vende --------------------------------------------
css9 = """
.cal{padding:22px 22px 20px}
.cal h4{display:flex;justify-content:space-between;align-items:baseline;font:800 30px/1 Sora;letter-spacing:-.02em;margin-bottom:16px}
.cal h4 small{font:600 15px/1 'JetBrains Mono';color:#8aa6ff;letter-spacing:.12em}
.cg{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;text-align:center}
.cg span{font:600 12px/1 'JetBrains Mono';color:rgba(243,245,255,.45);padding:6px 0}
.cg i{font:500 17px/1 Roboto;font-style:normal;padding:12px 0;border-radius:8px;background:rgba(243,245,255,.04);color:rgba(243,245,255,.85)}
.cg i.e{background:none}
.cg i.h{background:linear-gradient(135deg,#1e3dff,#8b5cf6);color:#fff;font-weight:700}
.up{margin-top:16px;display:flex;align-items:center;gap:10px;font:600 18px/1.3 Sora;color:#25d366}
"""
cells = ''.join(f'<span>{d}</span>' for d in ['L', 'M', 'M', 'J', 'V', 'S', 'D'])
cells += '<i class="e"></i>' * 4  # 1 de enero de 2027 cae en viernes
cells += ''.join(f'<i class="{"h" if d in (4, 11, 18, 25) else ""}">{d}</i>' for d in range(1, 32))
b9 = f"""<div style="display:grid;grid-template-columns:400px 1fr;gap:40px;align-items:center">
<div class="card cal"><h4>Enero <small>2027</small></h4><div class="cg">{cells}</div>
 <div class="up"><svg viewBox="0 0 24 24" width="26" height="26"><path d="M3 17l6-6 4 4 8-8M15 7h6v6" fill="none" stroke="#25d366" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>Cada lunes, una acción de venta</div></div>
{numbered([('Ofertas para quien ya te compró', 'Venderle otra vez a un cliente es más fácil que conseguir uno nuevo.'),
           ('Kits con lo más vendido de diciembre', 'Aprovecha lo que ya sabes que funciona.'),
           ('Productos de regreso a la rutina', 'Organización, ejercicio, escuela y oficina.'),
           ('Contenido útil en redes', 'Para que te recuerden cuando vuelvan a comprar.')], gap=32)}
</div>"""
P.append(('30-1-enero-tambien-se-vende', page('Temporada', 'Enero también<br><span class="g">se vende.</span>',
          '4 ideas para la temporada baja:', b9,
          'Te ayudamos a planear tus ventas de 2027.', glows('left:-220px;top:260px', 'right:-200px;bottom:140px'), css9)))

# 10 · 30 dic 6 pm · Reseñas ------------------------------------------------------------
css10 = """
.rv{padding:24px 26px}
.rt{display:flex;align-items:center;gap:14px}
.rt strong{font:800 52px/1 Sora;letter-spacing:-.03em}
.st{display:flex;gap:2px}
.rt small{display:block;font:400 17px/1.3 Roboto;color:rgba(243,245,255,.6);margin-top:6px}
.rvi{margin-top:16px;padding:16px 18px;border-radius:16px;background:rgba(243,245,255,.05);border:1px solid rgba(214,222,255,.08)}
.rvi .st svg{width:18px;height:18px}
.rvi p{margin-top:8px;font:400 20px/1.4 Roboto;color:rgba(243,245,255,.85)}
.rvi em{display:block;margin-top:8px;font:500 14px/1 'JetBrains Mono';font-style:normal;color:rgba(243,245,255,.45);letter-spacing:.06em}
"""
stars = '<span class="st">' + I['star'] * 5 + '</span>'
b10 = f"""<div style="display:grid;grid-template-columns:410px 1fr;gap:40px;align-items:center">
<div class="card rv">
 <p class="mono" style="margin-bottom:14px">Termo 1 L · Opiniones</p>
 <div class="rt"><strong>4.8</strong><div>{stars}<small>312 opiniones</small></div></div>
 <div class="rvi">{stars}<p>Llegó antes de lo esperado y muy bien empacado.</p><em>COMPRA VERIFICADA</em></div>
 <div class="rvi">{stars}<p>Mantiene el café caliente toda la mañana.</p><em>COMPRA VERIFICADA</em></div>
 <p class="mono" style="margin-top:14px">Ejemplo ilustrativo</p>
</div>
{numbered([('Cumple lo que prometes', 'Producto y fecha de entrega.'),
           ('Cuida el empaque', 'Es lo primero que ve al abrir.'),
           ('Pide su opinión sin presionar', 'Después de la entrega.'),
           ('Responde todas', 'También las malas, con calma.'),
           ('Nunca ofrezcas nada a cambio', 'Regalos o descuentos por reseñas: Amazon lo prohíbe.')], gap=26)}
</div>
<p class="mono" style="margin-top:24px">Fuente: Amazon</p>"""
P.append(('30-2-resenas', page('Reseñas', 'Las reseñas<br><span class="g">venden por ti.</span>',
          '5 formas de conseguir más, sin romper las reglas:', b10,
          'Cuidamos la reputación de tu tienda en Mercado&nbsp;Libre y Amazon.', glows('right:-220px;top:300px', 'left:-180px;bottom:120px'), css10)))

# 11 · 31 dic 1 pm · Propósitos 2027 -----------------------------------------------------
css11 = """
.big{display:none}
.stamp{position:absolute;right:30px;top:-22px;font:700 15px/1 'JetBrains Mono';letter-spacing:.14em;color:#fff;background:linear-gradient(135deg,#1e3dff,#8b5cf6);padding:12px 16px;border-radius:999px;box-shadow:0 10px 30px rgba(64,70,255,.45)}
.list{position:relative;padding:22px 36px;display:flex;flex-direction:column}
.li{display:flex;align-items:center;gap:24px;padding:24px 0;border-bottom:1px solid rgba(214,222,255,.08)}
.li:last-child{border-bottom:0}
.cb{flex:none;width:44px;height:44px;border-radius:12px;border:2px solid rgba(214,222,255,.45)}
.li b{font:700 30px/1.2 Sora;letter-spacing:-.015em}
.li small{display:block;font:400 20px/1.35 Roboto;color:rgba(243,245,255,.62);margin-top:4px}
"""
goals = [('Tener tu propia página web', 'Que te encuentren en Google, no solo en redes.'),
         ('Vender en Mercado Libre o Amazon', 'Donde ya están buscando lo que vendes.'),
         ('Automatizar tu WhatsApp', 'Que nadie se quede sin respuesta.'),
         ('Publicar con constancia', 'Un plan sencillo, cada semana.'),
         ('Revisar tus números cada mes', 'Ventas, costos y clientes que regresan.')]
b11 = '<div class="card list"><span class="stamp">METAS 2027</span>' + ''.join(
    f'<div class="li"><span class="cb"></span><div><b>{a}</b><small>{b}</small></div></div>' for a, b in goals) + '</div>'
P.append(('31-1-propositos-2027', page('Año nuevo', 'Propósitos 2027<br><span class="g">para tu negocio.</span>',
          '¿Cuál vas a palomear primero? Guárdalo y cuéntanos 👇'.replace(' 👇', ''), b11,
          'Te ayudamos a cumplir los propósitos de tu negocio.', glows('right:-160px;top:260px', 'left:-220px;bottom:80px'), css11)))

# 12 · 31 dic 6 pm · Gracias 2026 --------------------------------------------------------
css12 = """
.yr{position:relative;display:flex;align-items:center;justify-content:center;gap:22px}
.flip{position:relative;width:390px;height:250px;border-radius:30px;display:grid;place-items:center;font:800 128px/1 Sora;letter-spacing:-.06em}
.flip:after{content:'';position:absolute;left:0;right:0;top:50%;height:2px;background:rgba(5,5,7,.6)}
.o{background:rgba(243,245,255,.05);border:1px solid rgba(214,222,255,.12);color:rgba(243,245,255,.35)}
.n{background:linear-gradient(135deg,#1e3dff,#8b5cf6);color:#fff;box-shadow:0 30px 80px rgba(64,70,255,.45)}
.conf{position:absolute;left:-40px;right:-40px;top:-70px;height:390px;pointer-events:none;z-index:0}
.yr .flip{z-index:1}
.conf i{position:absolute;width:12px;height:12px;border-radius:3px;display:block;opacity:.85}
.thanks{margin-top:54px;text-align:center;font:400 28px/1.45 Roboto;color:rgba(243,245,255,.8);max-width:820px;align-self:center}
.thanks b{color:#f3f5ff;font-weight:600}
.svc{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:34px;max-width:860px;align-self:center}
"""
import random
random.seed(2027)
cols = ['#5b78ff', '#2fb6ff', '#a07bff', '#d36cf0', '#25d366', '#ffc94d']
conf = ''.join(f'<i style="left:{random.randint(20, 980)}px;top:{random.choice([random.randint(0, 50), random.randint(345, 372)])}px;background:{random.choice(cols)};transform:rotate({random.randint(0, 90)}deg);width:{random.choice([8, 10, 12, 14])}px;height:{random.choice([8, 12, 16])}px"></i>' for _ in range(34))
svc = ''.join(f'<span class="chip">{s}</span>' for s in ['Páginas web', 'Apps', 'Mercado Libre', 'Amazon', 'Automatización', 'Branding', 'Redes sociales'])
b12 = f"""<div class="yr"><div class="conf">{conf}</div><div class="flip o">2026</div>{I['right'].replace('width="30" height="30"', 'width="54" height="54"')}<div class="flip n">2027</div></div>
<p class="thanks">Gracias a cada negocio que confió en nosotros este año, <b>estés donde estés.</b> En 2027 seguimos contigo:</p>
<div class="svc">{svc}</div>"""
P.append(('31-2-gracias-2026', page('100% en línea', 'Gracias, 2026.<br><span class="g">Vamos por 2027.</span>', '', b12,
          'Feliz Año Nuevo de parte de Velcore.', glows('left:50%;margin-left:-310px;top:420px', 'right:-200px;top:120px'), css12)))

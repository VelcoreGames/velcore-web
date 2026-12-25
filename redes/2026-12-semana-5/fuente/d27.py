from kit import *
# 27-1 · resumen del año
post('27-1-tu-2026-en-5-datos','Tendencia','El 2026 de tu negocio,<br><span class="g">en 5 datos.</span>','El resumen del año que todos comparten, versión negocio. Llena los espacios y compártelo:',
f"""<div class="bn">
<div class="k gr a"><p class="m w">Mi mes más fuerte</p><p class="yr">2026</p><i class="ln w"></i></div>
<div class="k b"><p class="m">Mi producto estrella</p><i class="ln"></i><svg viewBox="0 0 48 48" width="58" height="58"><path d="M24 5l5.6 12 13 1.6-9.6 9 2.5 12.9L24 34l-11.500 6.500 2.500-12.900-9.600-9 13-1.600z" fill="#f0a000"/></svg></div>
<div class="k c"><p class="m">Clientes nuevos</p><p class="big">+<i class="ln sh"></i></p></div>
<div class="k d"><p class="m">Lo que más me pidieron</p><i class="ln"></i></div>
<div class="k e"><p class="m">Lo que aprendí este año</p><i class="ln"></i><i class="ln"></i></div>
</div>""",'Te ayudamos a que tu 2027 tenga mejores números.',"""
.bn{display:grid;grid-template-columns:1.05fr 1fr 1fr;grid-template-rows:200px 200px;gap:18px}
.bn>div{padding:22px 24px;display:flex;flex-direction:column;position:relative;overflow:hidden}
.a{grid-row:1/3}.a .yr{font:800 66px/1 Sora;letter-spacing:-.05em;padding-right:6px;margin:auto 0 0 -3px;background:linear-gradient(180deg,#fff,rgba(255,255,255,.35));-webkit-background-clip:text;background-clip:text;color:transparent}
.m.w{color:#fff}.ln{display:block;height:0;border-bottom:3px dashed rgba(30,61,255,.38);margin-top:auto;margin-bottom:16px}.ln.w{border-color:rgba(255,255,255,.75);margin-top:44px}
.b .ln{margin-bottom:0;width:calc(100% - 76px);margin-bottom:12px}.b svg{position:absolute;right:20px;bottom:20px}
.b{background:linear-gradient(140deg,#fff7e6,#fff)}.c{background:linear-gradient(140deg,#e8f6ff,#fff)}.d{background:linear-gradient(140deg,#fdf0ff,#fff)}.e{background:linear-gradient(140deg,#eef1ff,#fff)}
.big{font:800 74px/1 Sora;color:#0a84e0;margin-top:auto;display:flex;align-items:flex-end;gap:10px}.ln.sh{flex:1;margin:0 0 12px;border-color:rgba(0,132,224,.45)}
.e .ln{margin-top:44px;margin-bottom:0}
""")
# 27-2 · Reyes
crown='<svg viewBox="0 0 200 120" width="190"><defs><linearGradient id="cr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd257"/><stop offset="1" stop-color="#f0a000"/></linearGradient></defs><path d="M18 96L8 32l44 30L100 10l48 52 44-30-10 64z" fill="url(#cr)"/><rect x="18" y="98" width="164" height="16" rx="8" fill="#e08f00"/><circle cx="8" cy="28" r="9" fill="#e0436a"/><circle cx="100" cy="9" r="9" fill="#1e3dff"/><circle cx="192" cy="28" r="9" fill="#16a34a"/><circle cx="60" cy="84" r="6" fill="#fff" opacity=".85"/><circle cx="100" cy="80" r="8" fill="#fff" opacity=".9"/><circle cx="140" cy="84" r="6" fill="#fff" opacity=".85"/></svg>'
post('27-2-faltan-10-dias-para-reyes','Día de Reyes','Faltan 10 días<br><span class="g">para Reyes.</span>','6 de enero: todavía hay regalos por vender. Deja lista tu tienda.',
f"""<div style="display:grid;grid-template-columns:350px 1fr;gap:40px;align-items:center">
<div class="k cd">{crown}<div class="fl"><b>1</b><b>0</b></div><p class="m">días para el 6 de enero</p></div>
{checks([('Di hasta qué día aceptas pedidos','Ponlo en tu página, en tus redes y en WhatsApp.'),('Sube los regalos hasta arriba','Que sea lo primero que vean al entrar.'),('Ofrece envoltura para regalo','Con precio claro, como un extra.'),('Revisa tu inventario real','Nada peor que cancelar un regalo.'),('Ten lista la respuesta','“¿Me llega antes del 6?” te lo van a preguntar.')],18)}
</div>""",'Dejamos lista tu tienda para la temporada.',"""
.cd{padding:30px 24px 26px;text-align:center;background:linear-gradient(170deg,#fff8e8,#fff 60%)}
.fl{display:flex;justify-content:center;gap:12px;margin:20px 0 18px}.fl b{position:relative;width:118px;height:150px;border-radius:20px;background:linear-gradient(135deg,#1e3dff,#8b5cf6);display:grid;place-items:center;font:800 104px/1 Sora;letter-spacing:-.05em;color:#fff;box-shadow:0 16px 34px rgba(64,70,255,.32)}
.fl b:after{content:'';position:absolute;left:0;right:0;top:50%;height:2px;background:rgba(255,255,255,.35)}
""")
# 27-3 · color del año
drop='<svg viewBox="0 0 320 330" width="330"><defs><linearGradient id="aq" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9adcdf"/><stop offset=".5" stop-color="#85CED1"/><stop offset="1" stop-color="#6fc0c4"/></linearGradient></defs><path d="M160 8c34 58 128 118 128 196a128 118 0 0 1-256 0C32 126 126 66 160 8z" fill="url(#aq)"/><path d="M52 214a108 100 0 0 0 42 74" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".7"/></svg>'
sw=''.join(f'<i style="background:{c}"></i>' for c in ['#0a1b5e','#ffffff','#ff8a6b','#f3e3c8'])
post('27-3-el-color-del-2027','Tendencia','El color del 2027<br><span class="g">ya tiene nombre.</span>','Pantone eligió un azul verdoso, fresco y brillante, como el agua.',
f"""<div style="display:grid;grid-template-columns:340px 1fr;gap:44px;align-items:center">
<div style="position:relative;text-align:center">{drop}<div class="nm"><b>Aqua<br>Splash</b><span>14-4812</span></div></div>
<div><p class="m" style="margin-bottom:18px">Úsalo sin cambiar tu marca</p>
{nums([('Como fondo de temporada','En tus publicaciones de enero y febrero.'),('Como acento','En un botón, una etiqueta o una promoción.'),('En tu empaque','Una tarjeta, un sticker o el papel del envío.')],20)}
<div class="sw"><p class="m">Combina con</p><div>{sw}</div></div></div></div>
<p class="src">Fuente: Pantone, Color del Año 2027. El tono puede variar según la pantalla.</p>""",'Actualizamos tu marca sin perder tu esencia.',"""
.nm{position:absolute;left:0;right:0;top:158px;color:#0a1b5e}.nm b{display:block;font:800 46px/.98 Sora;letter-spacing:-.04em}.nm span{display:block;margin-top:12px;font:600 17px/1 'JetBrains Mono';letter-spacing:.1em}
.sw{margin-top:26px;display:flex;align-items:center;gap:18px}.sw div{display:flex;gap:10px}.sw i{width:46px;height:46px;border-radius:14px;border:1px solid rgba(30,40,100,.16)}
""",gl('left:-240px;top:300px','right:-160px;bottom:100px'))
# 27-4 · devoluciones
post('27-4-devoluciones-de-navidad','Después de Navidad','¿Devolvieron un regalo?<br><span class="g">Aún puedes vender.</span>','Una devolución bien atendida puede terminar en otra compra.',
f"""<div style="display:grid;grid-template-columns:400px 1fr;gap:38px;align-items:center">
<div class="k ch"><p class="m" style="text-align:center;margin-bottom:16px">Ejemplo ilustrativo</p>
<div class="bu cl">Hola, me regalaron el suéter azul y me quedó chico</div>
<div class="bu yo">¡Hola! Claro que sí, te lo cambiamos. ¿Qué talla necesitas?</div>
<div class="bu cl">Mediana, gracias</div>
<div class="bu yo">Listo, sale mañana. Y te dejo un cupón para enero: <b>GRACIAS10</b></div></div>
{nums([('Contesta el mismo día','La rapidez calma el enojo.'),('Ofrece un cambio','Otra talla, otro color u otro modelo.'),('Anota el motivo','Si se repite, corrige tu publicación.'),('Despídete con un detalle','Un cupón los hace volver en enero.')],24)}
</div>""",'Automatizamos la atención a tus clientes.',"""
.ch{padding:22px 22px 26px;background:linear-gradient(180deg,#f6f8ff,#fff)}.bu{max-width:86%;padding:13px 16px;border-radius:18px;font:400 18px/1.4 Roboto;margin-top:12px}
.cl{background:#fff;border:1px solid rgba(30,40,100,.13);color:#0a1b5e;border-bottom-left-radius:5px}.yo{margin-left:auto;background:linear-gradient(135deg,#1e3dff,#5b4bff);color:#fff;border-bottom-right-radius:5px}.yo b{font:700 16px/1 'JetBrains Mono';background:rgba(255,255,255,.2);padding:3px 7px;border-radius:6px;white-space:nowrap}
""")
# 27-5 · carrusel
post('27-5-imagen-o-carrusel','Redes sociales','¿Una imagen o un carrusel?<br><span class="g">Gana el carrusel.</span>','En Instagram, los carruseles consiguen más interacciones que una imagen sola.',
f"""<div style="display:grid;grid-template-columns:350px 1fr;gap:44px;align-items:center">
<div class="k bars"><p class="x">3.4×</p><p class="s" style="text-align:center">más interacciones</p>
<div class="bb"><div><i style="height:62px;background:#c9d0ee"></i><span>1 imagen</span></div><div><i style="height:211px"></i><span>Carrusel</span></div></div></div>
<div><p class="m" style="margin-bottom:16px">Arma el tuyo en 5 láminas</p><div class="sl">
<div class="gr"><b>1</b><span>El gancho</span></div><div><b>2</b><span>Un punto</span></div><div><b>3</b><span>Otro punto</span></div><div><b>4</b><span>El ejemplo</span></div><div class="gr"><b>5</b><span>Tu pregunta</span></div></div>
<div class="g2" style="gap:14px;margin-top:24px">{li(OK,'Una idea por lámina')}{li(OK,'Letra grande, que se lea en el celular')}{li(OK,'La última siempre pide algo','Guardar, comentar o escribirte.')}</div></div></div>
<p class="src">Fuente: Metricool, Estudio de Redes Sociales 2027</p>""",'Planeamos y creamos el contenido de tus redes.',"""
.bars{padding:26px 24px 20px}.x{font:800 92px/1 Sora;letter-spacing:-.06em;text-align:center;background:linear-gradient(100deg,#1e3dff,#8b5cf6 60%,#d946ef);-webkit-background-clip:text;background-clip:text;color:transparent}
.bb{display:flex;justify-content:center;align-items:flex-end;gap:30px;margin-top:22px}.bb div{text-align:center}.bb i{display:block;width:96px;border-radius:14px 14px 4px 4px;background:linear-gradient(180deg,#8b5cf6,#1e3dff)}.bb span{display:block;margin-top:10px;font:600 16px/1 Sora;color:#0a1b5e}
.sl{display:grid;grid-template-columns:repeat(5,1fr);gap:9px}.sl div{height:128px;border-radius:14px;border:1px solid rgba(30,40,100,.14);background:#fff;padding:12px 8px;display:flex;flex-direction:column;justify-content:space-between;color:#0a1b5e;box-shadow:0 8px 18px rgba(20,30,90,.07)}
.sl .gr{background:linear-gradient(135deg,#1e3dff,#8b5cf6);color:#fff;border:0}.sl b{font:800 26px/1 Sora}.sl span{font:600 14.5px/1.2 Sora}
""")

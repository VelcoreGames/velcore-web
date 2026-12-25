from kit import *
# 30-1 tablero de visión
stars=''.join(f'<svg viewBox="0 0 24 24" width="27"><path d="M12 2l3 6.700 7.200.8-5.400 4.900 1.500 7.200L12 18l-6.300 3.600 1.500-7.200L1.800 9.500 9 8.700z" fill="#f0a000"/></svg>' for _ in range(5))
post('30-1-tablero-de-vision','Tendencia de fin de año','El tablero de visión<br><span class="g">de tu negocio.</span>','La tendencia para recibir el año: pega en un solo lugar todo lo que quieres lograr.',
f"""<div class="vb">
<div class="p1 gr"><i class="pn"></i><b>2027</b><span>El año de mi negocio</span></div>
<div class="p2"><i class="pn"></i><div class="hb">{''.join(f'<u style="height:{h}px"></u>' for h in (28,44,58,82,108))}</div><span>Más pedidos</span></div>
<div class="p3"><i class="pn"></i><div class="mw"><em></em><em></em><em></em><b></b></div><span>Mi propia página</span></div>
<div class="p4"><i class="pn"></i><div>{stars}</div><span>Clientes que me recomiendan</span></div>
<div class="p5"><i class="pn"></i><svg viewBox="0 0 160 92" width="100%"><circle cx="124" cy="24" r="15" fill="#f0a000"/><path d="M0 74q20-12 40 0t40 0 40 0 40 0v18H0z" fill="#0a84e0" opacity=".85"/><path d="M34 66l10-40M44 26c-22-4-34 8-34 18 12-6 40 8 66 6-2-14-14-24-32-24z" fill="#e0436a" stroke="#e0436a" stroke-width="4" stroke-linejoin="round"/></svg><span>Domingos libres</span></div>
<div class="p6"><i class="pn"></i><svg viewBox="0 0 90 80" width="84"><path d="M8 24l37-16 37 16v36L45 76 8 60z" fill="#ffd9a0"/><path d="M8 24l37 16 37-16M45 40v36" stroke="#b9782f" stroke-width="4" fill="none" stroke-linejoin="round"/></svg><span>Un producto nuevo</span></div>
</div>""",'Convertimos ese tablero en un plan.',"""
.vb{position:relative;display:grid;grid-template-columns:1.15fr 1fr 1fr;grid-template-rows:200px 200px;gap:22px;padding:22px;border-radius:26px;background:#e9dcc6;box-shadow:inset 0 0 0 10px #b98a55,0 20px 44px rgba(20,30,90,.14)}
.vb>div{position:relative;background:#fff;border-radius:8px;padding:24px 14px 14px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;box-shadow:0 12px 22px rgba(60,40,10,.18)}
.vb span{font:700 18.5px/1.2 Sora;text-align:center;color:#0a1b5e;letter-spacing:-.01em}.pn{z-index:3;position:absolute;top:8px;left:50%;margin-left:-9px;width:18px;height:18px;border-radius:50%;background:#e0436a;box-shadow:0 4px 6px rgba(0,0,0,.25),inset 3px 3px 4px rgba(255,255,255,.5)}
.vb .p1{background:linear-gradient(135deg,#1e3dff,#8b5cf6);transform:rotate(-2deg)}.p1 b{font:800 92px/1 Sora;letter-spacing:-.07em;color:#fff;margin-top:26px}.vb .p1 span{color:#fff}
.p2{transform:rotate(1.4deg)}.p3{transform:rotate(-1.200deg)}.p4{transform:rotate(1.500deg)}.p5{transform:rotate(-1.400deg)}.p6{transform:rotate(1.200deg)}
.hb{display:flex;align-items:flex-end;gap:9px;height:112px}.hb u{width:24px;border-radius:7px 7px 2px 2px;background:linear-gradient(180deg,#8b5cf6,#1e3dff)}
.mw{width:100%;height:112px;border-radius:12px;border:2px solid #cfd7f7;padding:32px 12px 10px;position:relative;background:linear-gradient(#eef1ff 22px,#fff 22px);display:grid;grid-template-columns:repeat(3,1fr);gap:7px}.mw em{background:#dfe5fb;border-radius:7px}.mw b{grid-column:1/4;height:18px;border-radius:9px;background:#1e3dff}
.p4 div{display:flex;gap:3px;margin-top:38px}
""")
# 30-2 san valentin
heart='<svg viewBox="0 0 200 180" width="250"><defs><linearGradient id="ht" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5c8a"/><stop offset="1" stop-color="#c02a55"/></linearGradient></defs><path d="M100 172C40 128 10 96 10 58A44 44 0 0 1 100 42 44 44 0 0 1 190 58c0 38-30 70-90 114z" fill="url(#ht)"/><text x="100" y="104" text-anchor="middle" font-family="Sora" font-weight="800" font-size="72" letter-spacing="-4" fill="#fff">46</text><text x="100" y="128" text-anchor="middle" font-family="Sora" font-weight="700" font-size="16" fill="#fff">días</text></svg>'
def tl(d,t,s): return f'<div class="tl"><span class="dt">{d}</span><div><p class="t">{t}</p><p class="s">{s}</p></div></div>'
post('30-2-46-dias-para-san-valentin','San Valentín','Faltan 46 días<br><span class="g">para San Valentín.</span>','El que vende bien el 14 de febrero empieza a prepararse desde enero.',
f"""<div style="display:grid;grid-template-columns:310px 1fr;gap:44px;align-items:center"><div class="k hc">{heart}<p class="t">14 de febrero</p><p class="s">Cae en domingo: calcula bien tus entregas.</p></div>
<div class="tw">{tl('1–15 ene','Elige qué vas a vender','Arma tus regalos y pide inventario.')}{tl('16–31 ene','Fotos y publicaciones','Deja todo listo antes de anunciar.')}{tl('1–7 feb','Abre pedidos','Con anticipo y fecha de entrega.')}{tl('8–12 feb','Últimos envíos','Avisa cuál es el último día.')}{tl('13–14 feb','Entregas y detalles','Suma una tarjeta escrita a mano.')}</div></div>""",'Preparamos tu campaña de San Valentín.',"""
.hc{padding:26px 22px 24px;text-align:center;background:linear-gradient(170deg,#fff0f4,#fff 70%)}.hc .t{margin-top:12px;font-size:25px}.hc .s{margin-top:6px}
.tw{position:relative;display:grid;gap:20px}.tw:before{content:'';position:absolute;left:116px;top:14px;bottom:30px;width:3px;border-radius:2px;background:linear-gradient(180deg,#1e3dff,#8b5cf6 50%,#e0436a)}
.tl{display:grid;grid-template-columns:104px 1fr;gap:34px;position:relative}.tl:before{content:'';position:absolute;left:109px;top:6px;width:17px;height:17px;border-radius:50%;background:#fff;border:4px solid #8b5cf6;box-sizing:border-box}
.dt{font:700 16px/1.6 Sora;color:#7c3aed;text-align:right;white-space:nowrap}
""")
# 30-3 mensajes
def ms(q,c,t): return f'<div class="k mm"><span class="pill {c}">{q}</span><p class="mt">{t}</p></div>'
post('30-3-3-mensajes-de-ano-nuevo','Año Nuevo','3 mensajes de Año Nuevo<br><span class="g">listos para mandar.</span>','Con nombre y sin sonar a cadena. Cópialos y cámbiales lo que quieras:',
f"""<div class="g2" style="gap:16px">
{ms('A tu cliente de siempre','pb','Hola, <b>[nombre]</b>. Gracias por elegirnos otra vez este 2026. Que el 2027 te llegue con salud y muchas buenas noticias.')}
{ms('A quien te compró una vez','pp','Hola, <b>[nombre]</b>. ¿Cómo te salió tu <b>[producto]</b>? Gracias por darnos la oportunidad. ¡Feliz Año Nuevo!')}
{ms('A tu equipo','pg','<b>[nombre]</b>, gracias por tu trabajo de este año. Mucho de lo que logramos fue por ti. Descansa y disfruta con los tuyos.')}
</div><div class="tip">{li(NO,'No lo mandes en grupo')}{li(NO,'No metas una promoción')}{li(OK,'Mándalo antes de las 9 pm')}</div>""",'Automatizamos tus mensajes sin que suenen a robot.',"""
.mm{padding:20px 26px 22px;display:grid;gap:12px;justify-items:start;border-radius:24px 24px 24px 6px}.mt{font:400 21.5px/1.42 Roboto;color:#0a1b5e}.mt b{font-weight:600;color:#1e3dff}
.tip{display:flex;justify-content:space-between;gap:16px;margin-top:22px}.tip .li{gap:9px;align-items:center}.tip .t{font-size:16.500px;white-space:nowrap}
""")
# 30-4 buscan en redes
lens='<svg viewBox="0 0 24 24" width="30" style="flex:none"><circle cx="10.500" cy="10.500" r="6.500" fill="none" stroke="#1e3dff" stroke-width="2.600"/><path d="M15.500 15.500L21 21" stroke="#1e3dff" stroke-width="2.600" stroke-linecap="round"/></svg>'
post('30-4-tambien-te-buscan-en-redes','Tendencia','Ya no solo te buscan<br><span class="g">en Google.</span>','Cada vez más gente hace sus búsquedas directo en las redes.',
f"""<div class="sb">{lens}<span>regalos de Reyes baratos</span><i></i></div>
<div style="display:grid;grid-template-columns:290px 1fr;gap:42px;align-items:center;margin-top:24px">
<div class="k pc"><div class="im"><span class="n1">Regalos de Reyes<br>desde $99 <b class="mk">2</b></span><svg viewBox="0 0 120 90" width="150"><rect x="16" y="34" width="88" height="52" rx="7" fill="#fff"/><path d="M60 34v52M10 34h100" stroke="#ffd257" stroke-width="11"/><path d="M60 32C44 6 22 14 32 30zM60 32c16-26 38-18 28-2z" fill="none" stroke="#ffd257" stroke-width="8" stroke-linejoin="round"/></svg></div>
<div class="cp"><b>Juguetería Luna</b> <b class="mk">1</b><br>Regalos de Reyes baratos y con envío <b class="mk">3</b><br><em>#regalosdereyes <b class="mk">4</b></em></div><p class="m" style="text-align:center;padding:0 0 14px;font-size:11.500px">Ejemplo ilustrativo</p></div>
<div><p class="m" style="margin-bottom:16px">Dónde poner lo que la gente busca</p>
{nums([('En tu nombre de perfil','Di qué vendes, no solo cómo te llamas.'),('Escrito en la imagen o el video','Con las palabras que usa tu cliente.'),('En la primera línea del texto','Antes de los emojis y el saludo.'),('En pocos hashtags','Que describan el producto.')],19)}</div></div>
<p class="src">Fuente: Hootsuite, Tendencias de Redes Sociales 2027</p>""",'Hacemos que te encuentren en Google y en redes.',"""
.sb{display:flex;align-items:center;gap:14px;padding:15px 24px;border-radius:40px;background:#fff;border:2px solid rgba(30,61,255,.32);box-shadow:0 14px 34px rgba(64,70,255,.13)}.sb span{font:500 24px/1 Roboto;color:#0a1b5e}.sb i{width:2.5px;height:28px;background:#1e3dff;margin-left:-8px}
.pc{overflow:hidden}.im{height:206px;background:linear-gradient(140deg,#1e3dff,#8b5cf6 60%,#d946ef);display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:18px 14px 14px}.n1{font:800 23px/1.12 Sora;letter-spacing:-.02em;color:#fff;text-align:center}
.cp{padding:14px 18px 10px;font:400 16.500px/1.5 Roboto;color:#0a1b5e}.cp em{font-style:normal;color:#1e3dff}
.mk{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;background:#0a1b5e;color:#fff;font:700 12.500px/1 Sora;letter-spacing:0;vertical-align:2px}
""")
# 30-5 rosca
import math
def rosca():
    o='<svg viewBox="0 0 400 330" width="400"><defs><radialGradient id="rs" cx=".5" cy=".45" r=".6"><stop offset=".45" stop-color="#f2b768"/><stop offset="1" stop-color="#c97a2b"/></radialGradient></defs><ellipse cx="200" cy="292" rx="180" ry="24" fill="#dfe5fb"/><path fill-rule="evenodd" d="M200 22c104 0 184 58 184 136s-80 136-184 136S16 236 16 158 96 22 200 22zm0 88c-46 0-78 20-78 46s32 46 78 46 78-20 78-46-32-46-78-46z" fill="url(#rs)"/>'
    cs=['#e0436a','#fff4df','#16a34a','#fff4df']
    for i in range(16):
        a=i/16*2*math.pi+.2; x=200+132*math.cos(a); y=158+91*math.sin(a); r=math.degrees(math.atan2(91*math.sin(a),132*math.cos(a)))
        o+=f'<rect x="{x-31:.0f}" y="{y-9:.0f}" width="62" height="18" rx="8" fill="{cs[i%4]}" transform="rotate({r:.0f} {x:.0f} {y:.0f})" opacity=".96"/>'
    # muñeco asomado
    o+='<g transform="translate(200 150)"><ellipse cx="0" cy="34" rx="30" ry="9" fill="#a85f1f" opacity=".28"/><path d="M-20 34c-4-24 4-34 20-34s24 10 20 34z" fill="#fff" stroke="#c7d0f3" stroke-width="2.500"/><circle cx="0" cy="-14" r="20" fill="#fff" stroke="#c7d0f3" stroke-width="2.500"/><circle cx="-7" cy="-16" r="2.700" fill="#0a1b5e"/><circle cx="7" cy="-16" r="2.700" fill="#0a1b5e"/><path d="M-6-7q6 5 12 0" fill="none" stroke="#0a1b5e" stroke-width="2.500" stroke-linecap="round"/><path d="M-20 14l-14-14M20 14l14-14" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>'
    return o+'</svg>'
post('30-5-te-salio-el-muneco','Rosca de Reyes','¿Le salió el muñeco<br><span class="g">a tu página?</span>','Pártela antes que tus clientes y revisa si trae una de estas sorpresas:',
f"""<div style="display:grid;grid-template-columns:390px 1fr;gap:38px;align-items:center"><div style="text-align:center">{rosca()}<div class="k tam"><p class="t">Si te salió, no pagas tamales.</p><p class="s">Pero sí puedes perder ventas.</p></div></div>
{checks([('Un botón que no abre','Pruébalos todos desde tu celular.'),('Un WhatsApp equivocado','Mándate un mensaje a ti mismo.'),('Un precio del año pasado','Revisa lo que más vendes.'),('Una foto que no carga','Entra con datos, no con wifi.'),('Un carrito que se traba','Haz una compra de prueba.')],20,NO)}</div>""",'Revisamos y arreglamos tu página web.',"""
.tam{margin-top:12px;padding:16px 18px;background:linear-gradient(100deg,#fff7e6,#fff)}.tam .t{font-size:19px}
""")

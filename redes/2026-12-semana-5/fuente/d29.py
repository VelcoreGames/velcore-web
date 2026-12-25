from kit import *
# 29-1
post('29-1-faltan-3-dias','Cierre de año','Faltan 3 días.<br><span class="g">¿Tu página sigue en 2026?</span>','Cinco cosas que se quedan viejas a la medianoche del 31:',
f"""<div style="display:grid;grid-template-columns:390px 1fr;gap:40px;align-items:center">
<div class="k br"><div class="bar"><i></i><i></i><i></i><span>tunegocio.com</span></div><div class="pgx"><div class="ban"><s>Promo de Navidad</s></div><div class="ro"><i></i><i></i><i></i></div><div class="ro2"><i></i><i style="width:66%"></i></div><div class="ft">© <s>2026</s> <b>2027</b></div></div><p class="m" style="text-align:center;padding:0 0 16px">Ejemplo ilustrativo</p></div>
{checks([('El año al pie de tu página','El “© 2026” dice que nadie la cuida.'),('Las promos de Navidad','Quítalas o cámbialas por las de Reyes.'),('Tus precios nuevos','En tu página, tu catálogo y tus redes.'),('Tus horarios','Regresa a los normales después de fiestas.'),('La fecha de tu dominio','Revisa cuándo vence y quién lo paga.')],19)}
</div>""",'Le damos mantenimiento a tu página web.',"""
.br{overflow:hidden}.bar{display:flex;align-items:center;gap:7px;padding:14px 18px;background:#eef1ff}.bar i{width:11px;height:11px;border-radius:50%;background:#c6cdee}.bar span{margin-left:10px;flex:1;background:#fff;border-radius:20px;padding:7px 14px;font:500 14.500px/1 Roboto;color:#0a1b5e}
.pgx{padding:18px}.ban{height:104px;border-radius:14px;background:linear-gradient(120deg,#16a34a,#0c7a37);display:grid;place-items:center;color:#fff;font:700 24px/1 Sora}.ban s{text-decoration-thickness:4px;text-decoration-color:#ffb3c6}
.ro{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px}.ro i{height:82px;border-radius:12px;background:#e6eafb}.ro2{margin-top:14px}.ro2 i{display:block;height:10px;border-radius:6px;background:#e6eafb;margin-top:8px}
.ft{margin-top:18px;padding:16px;border-radius:14px;background:#0a1b5e;color:#fff;text-align:center;font:600 25px/1 Sora}.ft s{opacity:.55;text-decoration-color:#ff6b8f;text-decoration-thickness:3px}.ft b{color:#85CED1;font-weight:800;margin-left:4px}
""")
# 29-2 pastel de logros
def fl(x,y,base,t,c,side=1):
    w=len(t)*10.2+34
    if side>0: p,tx,an=f'M{x} {y}h{w}l-11 18 11 18H{x}z',x+13,'start'
    else: p,tx,an=f'M{x} {y}h-{w}l11 18-11 18H{x}z',x-13,'end'
    return f'<path d="M{x} {y}V{base}" stroke="#b98a55" stroke-width="5" stroke-linecap="round"/><path d="{p}" fill="{c}"/><text x="{tx}" y="{y+24}" text-anchor="{an}" font-family="Sora" font-weight="700" font-size="17.500" fill="#fff">{t}</text>'
def ice(x,y,w,h,c,drops):
    n=len(drops); s=w/n; d=f'M{x} {y+h}V{y+20}a20 20 0 0 1 20-20h{w-40}a20 20 0 0 1 20 20V{y+h}'
    for k in drops: d+=f'c0 {k*1.3:.0f} -{s:.2f} {k*1.3:.0f} -{s:.2f} 0'
    return f'<path d="{d}z" fill="{c}"/>'
nums27=''.join(f'<rect x="{378+i*27}" y="132" width="24" height="62" rx="7" fill="{c}"/><text x="{390+i*27}" y="172" text-anchor="middle" font-family="Sora" font-weight="800" font-size="23" fill="#fff">{d}</text><path d="M{390+i*27} 104c8 11 8 22 0 22s-8-11 0-22z" fill="#f0a000"/>' for i,(d,c) in enumerate(zip('2026',['#1e3dff','#8b5cf6','#d946ef','#0a84e0'])))
cake=f'''<svg viewBox="0 14 860 454" width="100%"><ellipse cx="430" cy="446" rx="350" ry="20" fill="#dfe5fb"/>
{fl(362,20,200,'Primer pedido en línea','#1e3dff',-1)}{fl(286,84,200,'Mi primera reseña','#15803d',-1)}{fl(498,20,200,'Clientes que volvieron','#e0436a')}{fl(574,84,200,'Mi página nueva','#7c3aed')}
{fl(176,206,320,'No me rendí','#0a78cf',-1)}{fl(684,206,320,'Tu logro aquí','#965a00')}{nums27}
<rect x="130" y="306" width="600" height="138" rx="22" fill="#fff" stroke="#d8def6" stroke-width="2"/>{ice(130,306,600,20,'#8b5cf6',[24,40,20,46,26,36,18,44,24,38,20,42])}
<rect x="230" y="190" width="400" height="118" rx="20" fill="#fff" stroke="#d8def6" stroke-width="2"/>{ice(230,190,400,18,'#1e3dff',[22,38,18,42,24,34,18,36])}
<g fill="#f0a000">{''.join(f'<circle cx="{175+i*73}" cy="{404+(i%2)*10}" r="7.500"/>' for i in range(8))}</g></svg>'''
post('29-2-pastel-de-logros','Tendencia de fin de año','El pastel de logros<br><span class="g">de tu negocio.</span>','La tendencia: ponle una banderita a cada cosa que lograste en 2026.',
f"""<div style="text-align:center">{cake}</div><div class="k st"><p class="t">Hazlo tú:</p><p class="s">un pastel, palillos y papelitos. Súbele foto y agradece a tus clientes.</p></div>""",'Celebramos tus logros y planeamos los que siguen.',"""
.st{margin-top:18px;padding:18px 26px;display:flex;gap:16px;align-items:center;background:linear-gradient(100deg,#fff7e6,#fff)}.st .t{white-space:nowrap;font-size:29px}.st .s{font-size:25px;text-align:left}
""")
# 29-3 tendencias web
post('29-3-asi-seran-las-paginas-en-2027','Tendencia','Así se verán las páginas<br><span class="g">web en 2027.</span>','Cuatro tendencias que sí le sirven a un negocio:',
f"""<div class="w4">
<div class="k"><div class="sc a1"><b>Hecho<br>a mano<br>para ti.</b></div><p class="t">Letras enormes</p><p class="s">Una frase corta que se entiende en un segundo.</p></div>
<div class="k"><div class="sc a2"><i class="gr"></i><i></i><i></i><i style="background:#85CED1"></i><i class="gr" style="background:#0a1b5e"></i></div><p class="t">Todo en tarjetas</p><p class="s">Cada bloque con una sola idea, fácil de recorrer.</p></div>
<div class="k"><div class="sc a3"><svg viewBox="0 0 420 126" preserveAspectRatio="xMidYMid slice"><rect width="420" height="126" fill="#ffe9c9"/><circle cx="150" cy="40" r="21" fill="#8a5a3b"/><path d="M128 38a22 22 0 0 1 44 0c-8-9-14-11-22-11s-15 3-22 11z" fill="#2b1a12"/><path d="M142 46q8 7 16 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/><path d="M106 108c0-34 18-44 44-44s44 10 44 44z" fill="#1e3dff"/><path d="M128 78h44v30h-44z" fill="#fff"/><rect x="238" y="58" width="66" height="44" rx="7" fill="#fff"/><path d="M271 58v44M238 74h66" stroke="#e0436a" stroke-width="8"/><rect y="98" width="420" height="28" fill="#c98f55"/></svg></div><p class="t">Fotos reales</p><p class="s">Tu gente y tu producto de verdad.</p></div>
<div class="k"><div class="sc a4"><span>¿Hacen envíos?</span><b>Sí, llegan en 2 a 4 días.</b></div><p class="t">Lista para la IA</p><p class="s">Preguntas y respuestas claras.</p></div>
</div><p class="src">Fuentes: guías de tendencias web 2027 de WPBakery, Showit y Siter</p>""",'Diseñamos tu página lista para 2027.',"""
.w4{display:grid;grid-template-columns:1fr 1fr;gap:18px}.w4>div{padding:14px 14px 18px}.w4 .t{margin:14px 8px 4px}.w4 .s{margin:0 8px;font-size:18px}.w4 .t{font-size:23px}
.sc{height:122px;border-radius:14px;overflow:hidden}.a1{background:#0a1b5e;padding:12px 18px}.a1 b{font:800 37px/.9 Sora;letter-spacing:-.05em;color:#fff}
.a2{display:grid;grid-template-columns:1.4fr 1fr 1fr;grid-template-rows:1fr 1fr;gap:8px;background:#eef1ff;padding:10px}.a2 i{border-radius:10px;background:#fff}.a2 i:first-child{grid-row:1/3}
.a3 svg{width:100%;height:100%;display:block}.a4{background:linear-gradient(135deg,#eef1ff,#f6efff);padding:18px;display:flex;flex-direction:column;gap:12px;justify-content:center}.a4 span{align-self:flex-start;background:#fff;border-radius:16px 16px 16px 4px;padding:11px 16px;font:500 17px/1 Roboto;color:#0a1b5e}.a4 b{align-self:flex-end;background:linear-gradient(135deg,#1e3dff,#8b5cf6);color:#fff;border-radius:16px 16px 4px 16px;padding:11px 16px;font:500 17px/1 Roboto}
""")
# 29-4 horarios
post('29-4-abres-el-31-y-el-1','Año Nuevo','¿Abres el 31 y el 1?<br><span class="g">Avísalo hoy.</span>','Que nadie se quede esperando una respuesta en plena fiesta.',
f"""<div style="display:grid;grid-template-columns:360px 1fr;gap:42px;align-items:center">
<div class="lt"><svg viewBox="0 0 320 66" width="320"><path d="M160 8L40 64M160 8l120 56" stroke="#0a1b5e" stroke-width="4" stroke-linecap="round"/><circle cx="160" cy="9" r="8" fill="#0a1b5e"/></svg>
<div class="k le"><p class="m">Horario de fiestas</p>
<div class="rw"><b>Jue 31</b><span>Hasta las 2 pm</span></div><div class="rw"><b>Vie 1</b><span class="cx">Cerrado</span></div><div class="rw"><b>Sáb 2</b><span>Normal</span></div><p class="gz">¡Feliz 2027!</p></div><p class="m" style="text-align:center;margin-top:16px">Ejemplo ilustrativo</p></div>
<div><p class="m" style="margin-bottom:18px">Ponlo en estos 4 lugares</p>
{nums([('En tu página','Un aviso arriba, a la vista de todos.'),('En WhatsApp','Con un mensaje de ausencia que se manda solo.'),('En tus redes','Una publicación fijada y una historia.'),('En tu tienda en línea','Di qué día vuelven a salir los envíos.')],24)}</div></div>""",'Tu negocio contesta aunque tú estés brindando.',"""
.lt svg{display:block;margin:0 auto -4px}.le{padding:26px 26px 22px;text-align:center;border:3px solid #0a1b5e;border-radius:24px}.rw{display:flex;justify-content:space-between;align-items:center;padding:15px 0;border-bottom:1.5px dashed rgba(30,40,100,.22);font:500 19px/1 Roboto;color:#0a1b5e}.rw b{font:800 23px/1 Sora;letter-spacing:-.02em}.rw .cx{color:#c02a55;font-weight:700}
.gz{margin-top:20px;font:800 29px/1 Sora;letter-spacing:-.03em;background:linear-gradient(100deg,#1e3dff,#8b5cf6 60%,#d946ef);-webkit-background-clip:text;background-clip:text;color:transparent}
""")
# 29-5 cuesta de enero
hill='''<svg viewBox="0 -22 860 272" width="100%"><defs><linearGradient id="hl" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#1e3dff"/><stop offset="1" stop-color="#d946ef"/></linearGradient></defs>
<path d="M0 248h860V26c-70-6-120 26-190 34S560 104 470 112 330 158 240 168 90 212 0 218z" fill="url(#hl)" opacity=".14"/><path d="M0 218c90-6 150-40 240-50s140-48 230-56 130-44 200-52 120-40 190-34" fill="none" stroke="url(#hl)" stroke-width="7" stroke-linecap="round"/>
<g transform="translate(796 -18)"><path d="M0 46V2" stroke="#0a1b5e" stroke-width="5" stroke-linecap="round"/><path d="M0 2h50l-12 12 12 12H0z" fill="#16a34a"/></g>
<g font-family="Sora" font-weight="800" font-size="23" fill="#fff" text-anchor="middle"><circle cx="110" cy="202" r="25" fill="#1e3dff"/><text x="110" y="210">1</text><circle cx="320" cy="143" r="25" fill="#5b4bff"/><text x="320" y="151">2</text><circle cx="530" cy="100" r="25" fill="#8b5cf6"/><text x="530" y="108">3</text><circle cx="718" cy="54" r="25" fill="#c04cf0"/><text x="718" y="62">4</text></g>
<text x="24" y="150" font-family="Sora" font-weight="700" font-size="17" fill="#0a1b5e">Enero</text></svg>'''
post('29-5-la-cuesta-de-enero','Cuesta de enero','La cuesta de enero<br><span class="g">se sube con ofertas.</span>','No tienes que bajar todos tus precios. Prueba con estas cuatro:',
f"""<div style="text-align:center;margin-bottom:22px">{hill}</div><div class="tp">
<div class="li"><span class="nn">1</span><div><p class="t">Arma un paquete</p><p class="s">Lo que más vendes con lo que se quedó.</p></div></div>
<div class="li"><span class="nn">2</span><div><p class="t">Segundo con descuento</p><p class="s">Rebajas uno, pero vendes dos.</p></div></div>
<div class="li"><span class="nn">3</span><div><p class="t">Envío incluido desde…</p><p class="s">Un monto que haga crecer el pedido.</p></div></div>
<div class="li"><span class="nn">4</span><div><p class="t">Cupón para volver</p><p class="s">Compra en enero, ahorra en febrero.</p></div></div></div>
<div class="k wn"><p class="t">Antes de lanzarla:</p><p class="s">saca la cuenta. Costo, comisión y envío también cuentan.</p></div>""",'Planeamos tus campañas para vender todo el año.',"""
.tp{display:grid;grid-template-columns:1fr 1fr;gap:22px 34px}.wn{margin-top:24px;padding:16px 24px;display:flex;gap:12px;align-items:center;background:linear-gradient(100deg,#fff7e6,#fff);border-color:rgba(240,160,0,.3)}.wn .t{white-space:nowrap}
""")

"""Extra: 'Todo lo digital, en un solo equipo' (reemplaza la version con GDL y CDMX). Sin ciudades."""
import posts
from base import page
ic = {
 'bag':'<path d="M6 8h12l-1 12H7L6 8z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/>',
 'cube':'<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3z"/><path d="M4 7.5l8 4.5 8-4.5M12 12v9"/>',
 'code':'<path d="M8.5 7L3.5 12l5 5M15.5 7l5 5-5 5M13.5 5l-3 14"/>',
 'bolt':'<path d="M13 3L5 13.5h6L10 21l8-10.5h-6L13 3z"/>',
 'spark':'<path d="M11 4l1.8 5.2L18 11l-5.2 1.8L11 18l-1.8-5.2L4 11l5.2-1.8L11 4z"/><path d="M18.5 15.5v5M16 18h5"/>',
 'chat':'<path d="M20 11.5a8 8 0 0 1-11.6 7.1L4 20l1.4-4.4A8 8 0 1 1 20 11.5z"/>'}
S=[('bag','Mercado Libre','Publicaciones, envíos Full y campañas','#0079f2,#00a8ff'),
   ('cube','Amazon','Tu cuenta, tus listings y tus anuncios','#1e3dff,#5b78ff'),
   ('code','Páginas web','Sitios y tiendas en línea que venden','#6d3df2,#8b5cf6'),
   ('bolt','Apps y automatización','Herramientas hechas a tu medida','#a33df0,#d946ef'),
   ('spark','Branding','Una marca que la gente reconoce','#1e3dff,#00a8ff'),
   ('chat','Redes sociales','Contenido que te hace visible','#8b5cf6,#d946ef')]
css="""
.sv{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.sc{display:flex;align-items:center;gap:18px;padding:22px 22px}
.sc i{flex:none;width:60px;height:60px;border-radius:17px;display:grid;place-items:center}
.sc i svg{width:32px;height:32px;fill:none;stroke:#fff;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.sc b{display:block;font:700 23px/1.2 Sora,sans-serif;letter-spacing:-.015em;color:#f3f5ff}
.sc span{display:block;font:400 18px/1.35 Roboto,sans-serif;color:rgba(243,245,255,.72);margin-top:5px}
.ln{display:flex;align-items:center;justify-content:center;gap:14px;margin-top:22px;font:600 21px/1.3 Sora,sans-serif;color:#f3f5ff;letter-spacing:-.01em}
.ln u{text-decoration:none;font:800 21px/1 Sora,sans-serif;color:#fff;background:linear-gradient(120deg,#1e3dff,#8b5cf6);border-radius:999px;padding:11px 18px}
"""
cards=''.join(f'<div class="card sc"><i style="background:linear-gradient(135deg,{c})"><svg viewBox="0 0 24 24">{ic[k]}</svg></i><div><b>{t}</b><span>{d}</span></div></div>' for k,t,d,c in S)
body=f'<div><div class="sv">{cards}</div><div class="ln"><u>100% en línea</u> Trabajamos contigo, estés donde estés.</div></div>'
posts.P.append(('26-3-todo-en-un-equipo', page('Lo que hacemos','Todo lo digital,<br><span class="g">en un solo equipo.</span>','',body,
   'Cuéntanos de tu proyecto por WhatsApp:<br>+52 33 4721 6023', posts.glows('left:-160px;top:380px','right:-180px;top:80px'),css)))

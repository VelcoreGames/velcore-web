"""Guiones con marcas: * = palabra en amarillo. Sin voz todavía: tiempos estimados. Con voz: scripts/voz.py"""
import json,re,sys
G={'plastilina':"""¡La *plastilina
más famosa del mundo
*no *era un *juguete!
Era para
*limpiar *paredes.
Antes, muchas casas
se calentaban
con *carbón,
y el *hollín
manchaba el
*papel *tapiz.
Pasabas esta *masa
por la pared…
¡y quedaba *limpia!
Pero llegó la
*calefacción
de *gas.
Cada vez había
*menos hollín…
y se *desplomaron
las *ventas.
Hasta que una *maestra
les dio esa masa
a sus *alumnos,
para hacer *adornos
de *Navidad.
¡Y *no la *soltaban!
En *1956
salió a la venta
con *otro *nombre:
*Play-Doh.
Casi la *misma *masa…
¡otro *cliente!
Como no tenían
para *anuncios,
le ofrecieron al
*programa *infantil
más famoso
el *2% de las *ventas,
por mostrarla.
¡Un *influencer,
en los años *cincuenta!
Hoy van más de
*3 *mil *millones
de botes.
La *lección:
a veces tu producto
*no está *mal…
se lo estás mostrando
a la persona
*equivocada.
En *Velcore
encontramos
a tu *cliente
y le mostramos
tu *producto:
*página,
*redes y
*anuncios.
¡Porque lo que hoy
*no *se *vende…
puede ser el
*regalo de *Reyes
de alguien!""",
'resumen':"""¡En un *solo *día,
la gente compartió
este anuncio
*635 *millones
de veces!
Y a nadie
le *pagaron.
Es el *resumen anual
de *Spotify.
Salió el
*2 de *diciembre
y rompió su *récord:
en *24 *horas
se compartió más
que en *toda la
campaña del *2025.
¿Cuál es
el *truco?
*Uno:
no habla de Spotify…
¡habla de *ti!
Tus *canciones,
tus *minutos,
tu *año.
*Dos:
te hace sentir *único.
Y lo que te hace
sentir único…
lo *presumes.
*Tres:
ya viene listo
para tus *historias.
Un *toque…
¡y *listo!
Nadie te *pidió
que lo anunciaras.
Te dieron algo que
*querías *enseñar.
Y esto lo puede hacer
*tu *negocio
esta misma semana:
dile a cada cliente
cuántas veces
te *compró,
cuál fue
su *favorito…
y dale las *gracias
por su *nombre.
La *lección:
la gente *no comparte
tu *marca.
Comparte lo que
tu marca
*dice de *ella.
En *Velcore
creamos contenido
que tus clientes
*sí quieren *compartir:
*diseño,
*redes y
*automatización.
¡Porque el
*mejor *anuncio…
es el que publican
tus *clientes!""",
'broma':"""¡El *correo que usas
todos los días
parecía una *broma!
Era *primero de *abril
del *2004:
el Día de los
*Inocentes en
Estados Unidos.
Ese día, *Google
anunció un
correo *gratis…
con *un *giga
de espacio.
Hoy suena a *poquito,
¿verdad?
Pero los demás
te daban
*2 o *4 *megas.
Ahí cabían
máximo *60 correos.
¡En este,
más de *13 *mil!
Era *tan *bueno…
que mucha gente
*no les *creyó.
Cuando salió
la *noticia,
los lectores *llamaron
para avisar:
"¡los *engañaron,
es una *broma!"
Pero era *real.
Solo entrabas
con *invitación…
¡y hubo quien
las vendió hasta
en *250 *dólares!
Hoy son unos
*1,800 *millones
de cuentas activas.
La *lección:
si tu oferta es
*muy *buena,
la gente *desconfía.
No basta con
*prometer:
¡hay que *demostrar!
*Reseñas,
*fotos reales,
*garantía…
y una *página que
dé *confianza.
En *Velcore hacemos
que tu negocio se vea
*tan *serio
como es.
¡Porque una gran oferta
*sin *pruebas…
parece *inocentada!"""}
def toks(i): return [(w.lstrip('*'),w.startswith('*')) for w in G[i].split()]
def lineas(i): return [[(w.lstrip('*'),w.startswith('*')) for w in l.split()] for l in G[i].split('\n')]
def guarda(i,ts):
    out=[];k=0
    for L in lineas(i): out.append([{'w':w,'k':h,'s':round(ts[k+j],3)} for j,(w,h) in enumerate(L)]); k+=len(L)
    json.dump(out,open(f'src/data/{i}.json','w'),ensure_ascii=False)
def estimado(i):
    t=.12;ts=[]
    for w,_ in toks(i):
        ts.append(t); d=.085+len(re.sub(r'\W','',w))*.047
        if re.fullmatch(r'\D*\d[\d,%]*\D*',w): d+=.45
        t+=d+(.42 if '…' in w else .40 if re.search(r'[.!?]"?$',w) else .30 if w.endswith(':') else .17 if w.endswith(',') else 0)
    return ts,t
if __name__=='__main__':
    for i in G:
        ts,t=estimado(i); guarda(i,ts); print(i,len(ts),'palabras',round(t,1),'s'); print(' / '.join(' '.join(w for w,_ in L) for L in lineas(i)))

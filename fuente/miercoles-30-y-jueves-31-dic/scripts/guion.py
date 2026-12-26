"""Guiones con marcas: * = palabra en amarillo. python3 scripts/guion.py = tiempos estimados; con voz: scripts/voz.py"""
import json,re,sys
G={'llantas':"""¡La *guía de
*restaurantes
más *famosa
del mundo la hizo…
¡una *fábrica
de *llantas!
*Francia, *1900.
Había menos de
*tres *mil coches
en *todo el país.
Y los hermanos
*Michelin
vendían *llantas.
¿A *quién?
¡Si casi *nadie
*manejaba!
Su *idea:
regalar un
*librito.
*Mapas, *talleres,
dónde *dormir
y cómo cambiar
una *llanta.
Imprimieron
*35 *mil.
¡Más de *diez
por cada *coche!
Porque mientras más
*viajaba la gente…
más *llantas
*gastaba.
La *regalaron
*veinte años.
Hasta que uno
de los hermanos
vio sus *guías…
*¡deteniendo una
*mesa de taller!
Desde entonces,
la *cobró.
La *lección:
no hables *solo
de lo que *vendes.
*¡Ayuda a tu cliente
con todo *lo *demás!
¿Vendes *pintura?
Enseña a combinar
*colores.
¿Vendes *café?
Enseña a
*prepararlo.
En *Velcore hacemos
ese *contenido:
*videos, *guías
y *publicaciones.
¡Porque antes
de *comprarte…
la gente tiene que
*querer hacer
el *viaje!""",
'preguntas':"""*¡Google ya dijo
qué *búsquedas
*crecieron más
en *2026!
En *México y en
*Estados *Unidos,
el *número *uno
fue el *mismo:
¡el *Mundial!
Pero lo *bueno
está en las
*preguntas.
¿Cuándo sale
*GTA *6?
¿Qué es
*farmear *aura?
¿Por qué *Holanda
se llama
*Países *Bajos?
¿Te *fijaste?
¡Son preguntas
*completas,
como si le hablaran
a una *persona!
Y con tu *negocio
pasa *igual.
*¿Cuánto cuesta?
¿Abren los
*domingos?
¿Hacen *envíos?
Si tu página
no *contesta…
¡contesta la de tu
*competencia!
La *lección:
apunta las
*diez *preguntas
que más te hacen
por *WhatsApp.
¡Esas son las que
tu *página
tiene que
*responder!
Y con las *mismas
*palabras
que usa tu cliente.
En *Velcore hacemos
esa *página
y la preparamos
para que te
*encuentren
en *Google.
¡Porque en *2027
alguien va a
*preguntar justo
por lo que *vendes…
y la *respuesta
puedes ser *tú!""",
'disco':"""¡Cambiaron su *logo
unos *días…
y medio *internet
se *quejó!
*Mayo de *2026.
*Spotify cumple
*veinte años
y convierte
su *ícono en…
¡una bola de
*disco!
Llovieron *críticas
y *memes.
Pero también
pasó *esto:
¡otras *marcas
empezaron a ponerle
*brillos a su
propio *logo!
¿Y *Spotify?
Contestó que
era *temporal,
y que el de *siempre
volvía la siguiente
*semana.
¡Era un *disfraz
de *cumpleaños!
Y todo el mundo
habló del *festejo.
La *lección:
tu *logo sí se puede
vestir de *fiesta.
Pero con *tres
*reglas.
*Uno: que se siga
*reconociendo.
*Dos: que tenga
*fecha de *salida.
Y *tres: que festeje
algo de *verdad.
Tu *aniversario.
El Día de
las *Madres.
¡El *Año *Nuevo!
En *Velcore
diseñamos tu *logo
y sus *versiones
de *temporada,
listas para
tus *redes
y tu *página.
¡Porque una
*buena marca
se puede *disfrazar…
y aun así todos
la *reconocen
en la *fiesta!""",
'carrito':"""¡El *carrito
del súper
fue un *fracaso!
*Nadie lo
quería usar.
*Oklahoma, *1937.
Sylvan *Goldman
tiene *supermercados
y nota *algo:
cuando la *canasta
*pesa…
la gente *deja
de *comprar.
Entonces,
¡le pone *ruedas!
¿Y qué *pasó?
Los *hombres
decían: ¡yo sí puedo
con mi *canasta!
Y las *mujeres:
¡no voy a empujar
otra *carriola!
Los *carritos,
ahí *parados.
¿Y qué *hizo?
Contrató *actores
para *pasear
por la tienda,
cada uno con
su *carrito,
como si *nada.
La gente los *veía…
¡y *agarraba *uno!
En unas *semanas
ya estaban en
*todas sus *tiendas.
La *lección:
casi nadie quiere
ser el *primero.
¡Enséñale que
*otros ya te
*compran!
Pero sin *actores:
con *reseñas reales,
*fotos de clientes
y *casos de verdad.
En *Velcore ponemos
esas *pruebas
en tu *página,
tus *anuncios
y tus *redes.
¡Porque el
*primer cliente
es el más *difícil…
y los demás
lo *siguen a él!""",
'bloques':"""*¡LEGO casi
*quiebra…
por hacer
de *todo!
*2003.
La empresa pierde
unos *300 *millones
de *dólares.
¿Vendía *poquito?
¡Al *contrario!
Tenía *parques,
*videojuegos, *ropa,
¡hasta *joyería!
Y más de
*doce *mil piezas
*distintas,
muchas usadas en
un *solo juguete.
Llega un *director
*nuevo, de 35 años.
¿Su *gran idea?
*¡Quitar!
Vendió la mayor
parte de los
*parques.
*Recortó las piezas,
más o menos
a la *mitad.
Y regresó a lo que
la gente *amaba:
¡los *bloques!
¿Y qué *pasó?
¡Las *ventas
volvieron a *crecer!
La *lección para
tu *2027:
no todos los
*propósitos
son *agregar.
¿Qué *producto
no se *mueve?
¿Qué *red tienes
*abandonada?
¿Qué *promoción
ya *nadie entiende?
*¡Suéltala!
Y ponle *todo
a lo que
*sí *funciona.
En *Velcore revisamos
tus *números contigo:
qué se *queda,
qué se *va
y qué *anunciamos
*primero.
¡Porque a veces,
para *construir
más *alto…
hay que
*quitar *piezas!""",
'mensaje':"""¡El *primer mensaje
de texto de la
*historia…
se quedó sin
*respuesta!
*3 de diciembre
de *1992.
Un *ingeniero
de *22 años
le *escribe, desde
su *computadora,
a un *directivo
que está en
una *fiesta.
¿Qué le *puso?
*¡Feliz *Navidad!
¿Y qué le
*contestó?
*Nada.
¡Esos teléfonos
todavía *no podían
*responder!
Hoy es *otra
historia.
El *31 de diciembre
de *2019,
la gente mandó más de
*cien *mil *millones
de mensajes
por *WhatsApp.
¡En un *solo *día!
Y hoy es *31.
Tu *teléfono
va a *tronar de
*felicitaciones…
y ahí, en medio,
un *cliente:
¿están *abiertos?
La *lección:
un mensaje
sin *respuesta
es una *venta
que se *va.
Deja listo un *saludo
*automático,
tu *horario
de estas fechas
y las *respuestas
que más repites.
En *Velcore
lo *configuramos
por ti,
y lo conectamos
con tu *página.
¡Para que esta noche
*tú contestes
*abrazos…
y tu *negocio
conteste *solito!""",
'maleta':"""¡El hombre
ya había pisado
la *Luna…
y las tiendas
*rechazaban
las *maletas
con *ruedas!
*1970.
Bernard *Sadow
regresa de
*vacaciones,
cargando su
*equipaje.
En el *aeropuerto
ve a un trabajador
mover una carga
*pesadísima…
¡sobre *ruedas!
¡Eso le falta
a la *maleta!
Le pone *cuatro
*rueditas
y una *correa.
Y sale a
*venderla.
¿Qué le *dijeron?
¡Que *no!
Tienda tras *tienda,
durante *semanas.
¡Que un *hombre
de verdad *carga
su maleta!
Hasta que un
*directivo
de *Macy's dijo:
*¡sí!
Y *hoy, ¿quién
compra una maleta
*sin ruedas?
La *lección:
un *no… no siempre
significa que
tu idea sea *mala.
A veces hay que
*explicarla mejor.
¡O tocar una
*puerta más!
En *Velcore
te ayudamos
a *explicarla:
con una *página
clara, un buen
*video
y *anuncios.
Y si en *Año *Nuevo
sacas tu *maleta
a dar la *vuelta
a la manzana…
¡dale las *gracias
a un *terco!""",
'papelito':"""¡El *papelito
donde vas a apuntar
tus *propósitos…
fue un *fracaso!
*1977.
La empresa *3M
lo pone a la venta
en *cuatro ciudades.
¿Y la *gente?
¡Ni *caso!
Un papel que
se *pega…
¿y se *despega?
¿Para *qué?
Casi lo *cancelan.
Pero había
algo *raro:
en sus *oficinas…
*¡todos lo usaban!
¿La *diferencia?
Que ahí ya lo
habían *probado.
Así que en *1978
llegaron a
otra *ciudad
y lo *regalaron
por *montones.
*¿Resultado?
*¡Nueve de cada *diez
dijeron que *sí
lo comprarían!
*Dos años después,
ya estaba en todo
*Estados *Unidos.
La *lección:
hay cosas que
no se *explican…
¡se *prueban!
Una *muestra,
una primera *clase,
una *probadita,
un *diagnóstico.
En *Velcore armamos
esa *campaña:
la *oferta,
la *página para
registrarse
y los *anuncios.
¡Porque un propósito
se apunta en
un *papelito…
pero un *cliente
se queda cuando
lo *prueba!""",
'rendirse':"""¡Ya se sabe *cuándo
se *abandonan
los *propósitos!
Y falta *poquito.
*Strava, una app
para *deportistas,
revisó más de
*31 *millones de
*entrenamientos
de *enero.
¿Cuándo viene la
*caída más fuerte?
¡En la *segunda
*semana!
Hasta le puso
*nombre:
el *Día de los que
se *Rinden.
Y con los *negocios
pasa *igual.
*Primero de enero:
¡este año *sí
publico *diario!
Día *dos: foto.
Día *tres: video.
Día *nueve…
*silencio.
¿Faltaron *ganas?
*¡No!
Faltó un *sistema.
La *lección:
no prometas
*diario.
Promete lo que
puedas *sostener.
Toma todas las
*fotos en un *día,
escribe *todo
*junto…
¡y déjalo
*programado!
Así, cuando llegue
la semana *pesada,
tus *redes
siguen *solas.
En *Velcore te
armamos ese
*calendario
y *publicamos por ti,
*todo el *año.
¡Porque en *enero
arrancan *todos…
pero el *cliente
se queda con el que
sigue ahí en
*marzo!""",
'cuenta':"""*¡Diez, *nueve,
*ocho!
Esta noche vas
a contar al *revés…
¡y es gracias a
una *película!
*Berlín, *1929.
El director
*Fritz *Lang
filma el despegue
de un *cohete.
Y tiene un
*problema:
si cuenta *uno,
*dos, *tres…
¡nadie sabe *cuándo
va a salir!
Entonces, le da
la *vuelta:
*seis, *cinco,
*cuatro…
¡y todos se agarran
del *asiento!
La cuenta pasó de
la *película
a los *cohetes
de *verdad.
En *1969, unos
*quinientos *millones
de personas
siguieron el
despegue a la *Luna.
¿Y en *Año *Nuevo?
¡La gente de
*Times *Square
la gritó *junta
por *primera vez
para recibir *1979!
La *lección:
una *fecha
que se *acerca
*despierta
a cualquiera.
Últimos *tres *días.
Quedan *dos *lugares.
Eso sí…
¡que sea *verdad!
En *Velcore armamos
tu *lanzamiento:
la *cuenta *regresiva,
la *página
y los *anuncios.
Y ahora sí,
todos *juntos:
*¡tres, *dos, *uno…
*feliz *2027!"""}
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

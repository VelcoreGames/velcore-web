"""Guiones con marcas: * = palabra en amarillo. python3 scripts/guion.py = tiempos estimados; con voz: scripts/voz.py"""
import json,re,sys
G={'reloj':"""*¡Casi *todos
los *relojes
de los *anuncios
marcan la *misma
*hora!
Búscalo:
las *diez y *diez.
¿Casualidad?
¡Para *nada!
En los años
*veinte y *treinta
era *otra:
casi siempre marcaban
las *ocho y *veinte.
Pero *mira bien.
Con las manecillas
hacia *abajo…
el reloj parece
*triste.
*Súbelas a las
*diez y *diez…
¡y *sonríe!
En *2017, unos
*investigadores lo
pusieron a *prueba.
Enseñaron el *mismo
reloj con *distinta
*hora.
¿Cuál *gustó más?
¡El de la *sonrisa!
Y dio más *ganas
de *comprarlo
que uno a las
*once y *media.
*Mismo reloj…
¡y solo cambió
la *foto!
La *lección:
tu cliente *decide
con los *ojos,
y muchas veces
ni *cuenta se da.
Buena *luz,
fondo *limpio
y un *detalle
que *caiga bien.
En *Velcore hacemos
las *imágenes
de tu producto,
listas para
tu *página,
tus *redes
y tu *tienda en línea.
¡Porque este *31
todos vamos a ver
el *reloj…
y tú ya sabes
por qué *sonríe!""",
'aliados':"""¡Más de *setenta
*marcas anunciaron
la *misma *película!
*Avengers: *Doomsday
acaba de lograr
el *mejor *estreno
de la historia
en Estados Unidos
y Canadá:
*365 *millones
de *dólares en
un *fin de *semana.
Pero hay *otro
*récord
del que casi
*nadie habla.
Sus marcas *aliadas
le dieron promoción
valuada en más de
*355 *millones.
*¡Ninguna película
había juntado *tanto!
Una cadena de *pollo
sacó el *menú
del *villano
en unos
*cien *países.
Una marca de *autos
le hizo su propio
*comercial.
Y una cadena de
*videojuegos…
¡hasta se cambió
el *nombre
en más de
*240 *locales!
¿Por *qué?
Porque ganan
los *dos:
la *película llega
a más *gente,
y la *marca se sube
al *tema del
momento.
La *lección:
¡no tienes que
anunciarte *solo!
Busca un *aliado
con tus *mismos
*clientes.
La *cafetería
con la *librería.
La *florería
con la *pastelería.
En *Velcore armamos
esa *campaña:
la *idea,
el *diseño
y los *anuncios.
¡Porque hasta
los *superhéroes…
necesitan *equipo!""",
'resorte':"""¡Este *juguete
no se *vendía…
hasta que lo vieron
*moverse!
*1943.
A un *ingeniero
*naval se le cae
un *resorte…
¡y el resorte baja
*caminando!
Su *esposa le busca
*nombre en el
*diccionario:
*Slinky.
Con dinero *prestado,
hacen *400.
*Navidad de *1945:
una *tienda
los acepta.
¿Y qué *pasó?
*¡Nada!
Envueltos en *papel,
entre tantos juguetes
de *colores,
*nadie los volteaba
a ver.
Así pasaron
*semanas.
Hasta que *él
se paró en la tienda,
puso una *tabla
*inclinada…
y *soltó uno.
¡Se *acabaron
los *400 en
*90 *minutos!
El mismo *resorte.
El mismo *dólar.
¿Qué *cambió?
¡Que lo vieron
*funcionando!
La *lección:
no *digas que tu
producto es bueno.
*¡Enséñalo
en *acción!
Y hazlo *ya,
que vienen
los *Reyes.
En *Velcore hacemos
ese *video contigo:
*guion,
*edición
y *anuncios.
¡Porque una *foto
enseña *qué es…
pero un *video
enseña *por *qué
lo *quieres!""",
'sabanas':"""¡Las *rebajas
de *enero
empezaron…
con *sábanas!
*Filadelfia,
enero de *1878.
John *Wanamaker tiene
una tienda *enorme
y un *problema
que te va a *sonar:
se acabó
la *Navidad…
¡y ya *nadie compra!
¿Remató *toda
la tienda?
*¡No!
Escogió *una
sola cosa:
la *ropa de *cama.
Y como las sábanas
eran *blancas,
le puso *nombre:
¡la *Venta *Blanca!
Un *mes,
un *tema
y un *pretexto
para *volver.
¡Y *pegó!
Casi *150 *años
después,
en Estados Unidos
*enero sigue siendo
el mes de las
*sábanas en *oferta.
La *lección:
un mes *flojo
no se arregla bajando
*todos los precios.
Escoge un *producto,
ponle *nombre
y ponle *fecha.
La *Semana del
*Escritorio Nuevo.
Los *Lunes de
*Segunda Pieza.
¿Cómo se llamaría
la *tuya?
En *Velcore
la armamos contigo:
la *idea,
el *diseño,
la *página
y los *anuncios.
¡Porque *enero
no está *muerto…
solo le falta un
buen *pretexto!""",
'cartera':"""¡La historia
más *famosa
de las *tarjetas
de *crédito…
es *mentira!
Cuentan que en *1949
un *empresario
invitó a *cenar.
Llegó la *cuenta…
¡y había *olvidado
la *cartera!
Su *esposa tuvo
que ir a *pagar.
Y de esa *vergüenza
nació *Diners *Club:
una *sola tarjeta
para *muchos
restaurantes.
¡Qué *buena historia!
Solo que,
años *después,
su propio *publicista
*confesó…
¡que la había
*inventado!
Una tarjeta nueva
era *aburrida.
¿Un señor
sin *cartera?
¡Eso sí *se *cuenta!
Y se contó *tanto,
que hasta *hoy
la siguen *repitiendo.
En *1959, el club
ya pasaba del
*millón de *socios.
La *lección:
la gente olvida
los *datos…
pero *repite
las *historias.
Eso sí,
¡que la tuya
sea *verdad!
¿Por qué *empezaste?
¿Quién fue tu
*primer *cliente?
En *Velcore llevamos
tu *historia *real
a tu *página,
tus *videos
y tus *redes.
¡Porque la *cartera
se *olvida…
pero una *buena
*historia, *no!"""}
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

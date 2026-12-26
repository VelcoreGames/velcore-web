"""Guiones con marcas: * = palabra en amarillo. Sin voz todavía: tiempos estimados. Con voz: scripts/voz.py"""
import json,re,sys
G={'zurdos':"""*¡Miles de personas
fueron a pedir
una *hamburguesa…
que *no *existía!
*Primero de *abril
de *1998:
el Día de los
*Inocentes en
Estados Unidos.
*Burger *King pagó
una *página *completa
en el periódico.
¿El *anuncio?
¡Una hamburguesa
para *zurdos!
Los mismos
*ingredientes…
pero *girados
*180 *grados.
Según ellos,
así la *lechuga
ya no se caía del
lado *equivocado.
Al día siguiente
*confesaron:
¡era *broma!
Una hamburguesa
es *redonda…
¡no tiene *lado!
Pero *miles ya
habían ido
por la suya.
Y muchos otros…
¡la *exigieron
para *diestros!
¿Por qué
les *creyeron?
Porque, por fin,
alguien había
*pensado en *ellos.
La *lección:
*"para *todos"
no emociona a *nadie.
*"Para *ti"…
*¡sí!
*Elige a quién
le hablas,
y háblale de lo que
*solo a *él le pasa.
En *Velcore hacemos
*páginas,
*anuncios
y *contenido
que le hablan a tu
*cliente *ideal.
¡Porque el que quiere
venderle a *todos…
cae de *inocente!""",
'uvas':"""¡Las *12 *uvas
de Año Nuevo
se hicieron *famosas…
porque *sobraban
uvas!
En *Madrid ya se
comían desde antes.
Primero, los *ricos:
uvas con *champaña.
Luego la gente
los *imitó…
¡para *burlarse!
Pero cuentan
que en *1909,
en *Alicante,
la *cosecha
fue *enorme.
¡Había uva *de *más!
¿Y qué hicieron
los *productores?
Le inventaron
un *motivo.
Una *campaña por
todo el país:
*una *uva por cada
*campanada…
¡y *doce *meses
de buena *suerte!
Más de *cien *años
después,
millones seguimos con
la *boca *llena
a la *medianoche.
No vendieron
*fruta…
¡vendieron *suerte!
La *lección:
un producto *común,
con un *ritual,
se vuelve *tradición.
¿Cuál puede ser
el *tuyo?
El *café
de los lunes.
El *pastel
de fin de mes.
El *corte
antes de la quincena.
En *Velcore
le damos a
tu producto
una *historia y
una *fecha:
*campañas,
*redes y
*diseño.
¡Porque nadie se come
doce uvas por *hambre…
se come doce
*deseos!""",
'langosta':"""¡Una *ensalada de
*54 *dólares
es el *chisme
del mes!
Una *heredera contó
en un *podcast
que le dio *pena
cuando su *niñera
se la pidió:
ensalada
de *langosta.
¡Internet *explotó!
Unos decían:
"¡qué *abusada
la niñera!"
Y otros:
"¡qué *coda
la patrona!"
¿Y el *restaurante?
*No *regañó
a nadie.
Subió un *video:
un *mesero,
el *plato en
la mano…
y una sola
*pregunta:
"¿Alguien quiere
ensalada de
*langosta?"
¡Y se llenaron
de *llamadas!
Solo la vendían en
*fin de *semana,
y la regresaron al
menú de *diario.
En un solo *día
sirvieron
*más de *cien.
La *lección:
cuando *todos
hablan de lo tuyo,
no des un *discurso…
*¡sirve el *plato!
*Rápido,
con *humor
y sin *atacar
a nadie.
En *Velcore cuidamos
tus *redes,
para que contestes
*a *tiempo
y se note:
*contenido,
*diseño y
*anuncios.
¡Porque el *chisme
dura una *semana…
pero un buen *cliente
se queda *años!""",
'gimnasio':"""¡Tu *gimnasio
gana *más…
cuando tú *no *vas!
Una *radio de
Estados Unidos
visitó uno.
Ahí caben
*300 personas.
¿Sabes cuántos
*socios tenía?
*¡Seis *mil!
Si llegaran
todos *juntos,
necesitaría
*veinte *veces
más *espacio.
Pero no llegan:
le contaron
que la *mitad…
*¡nunca se para ahí!
¿Y por qué
siguen *pagando?
Porque en *enero
nadie compra
un *gimnasio.
Compra a su
*nuevo *yo:
ese que va
*tres *veces
por semana.
Es buen negocio…
hasta que el cliente
se *acuerda,
¡y *cancela!
La *lección:
vende la *mejor
*versión de
tu cliente…
¡y *ayúdale a *llegar!
Un *recordatorio.
Un "ya vas a
la *mitad".
Un *premio
por volver.
Eso convierte
un *cobro…
en un *cliente *fiel.
En *Velcore
*automatizamos
ese *seguimiento:
*mensajes,
*recordatorios
y *promociones,
sin escribir
*uno por *uno.
¡Porque vender
en *enero es fácil…
lo *difícil es
que vuelvan
en *febrero!""",
'bola':"""¡La *fiesta de
*Año *Nuevo
más *famosa
del mundo…
empezó como
*publicidad de
un *periódico!
*Nueva *York,
*1904.
El *New *York *Times
estrena *edificio,
y su dueño logra
que la *plaza
lleve su nombre:
*Times *Square.
Pero todos festejaban
en *otro *lado.
¿Su *idea?
*¡Fuegos *artificiales
desde el *techo!
Y llegaron
*200 *mil
personas.
*Tres *años después,
la ciudad los
*prohibió:
¡a la gente le llovía
*ceniza *caliente!
Otro habría
*cancelado.
*Él *no.
Mandó hacer
una *bola
de más de
*300 *kilos,
con *cien *focos…
¡y la *bajó justo a
la *medianoche!
Era *1907.
El periódico ya
se *mudó de ahí…
¡y la *plaza sigue
llevando su *nombre!
La *lección:
no solo te *anuncies.
¡Regala un *momento
que la gente
quiera *vivir!
Y si te cierran
una *puerta,
cambia el *show,
*no la *fecha.
En *Velcore creamos
*campañas que
se *recuerdan:
*ideas,
*diseño y
*redes.
¡Porque un anuncio
se *olvida…
pero una *tradición
regresa cada *año!"""}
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

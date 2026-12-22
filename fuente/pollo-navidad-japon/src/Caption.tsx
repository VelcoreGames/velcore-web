import React from 'react';
import {spring} from 'remotion';
import words from './words.json';
import {C, FPS, cl} from './art';

// Cada renglón: palabras en el orden del guion. Un * antes de la palabra la pinta de amarillo.
const LINES = `¡En *Japón,
la cena de *Navidad
es… *pollo *frito!
Y todo por una
*campaña de *marketing.
En *1970 abrió
el primer *Kentucky
de Japón.
Allá no había *pavo,
ni una *cena *típica
de Navidad.
Cuentan que una
clienta extranjera
llegó buscando *pavo…
y como no encontró,
se llevó *pollo.
Ahí vieron la
*oportunidad:
si no hay *tradición…
¡la *inventamos!
En *1974 lanzaron
una *frase en
todo el país:
"En Navidad,
*¡Kentucky!".
¡Y *pegó!
Hoy hay *familias
que *apartan su cubeta
con *semanas de
anticipación,
y el *24 venden
hasta *10 *veces *más
que un día normal.
En *2018,
en solo *5 *días,
hicieron cerca
del *10% de sus
ventas del año.
No cambiaron
el *pollo:
le pusieron
una *fecha.
La *lección:
cuando tu producto
tiene un *momento,
la gente se
*acuerda *sola.
En *Velcore
planeamos tus
*campañas de
*temporada:
*contenido,
*anuncios y
*promociones.
¡Porque el que
se *adueña de
la *fecha…
se queda con
la *venta!`.split('\n').map((l) => l.split(' '));

type W = {w: string; k: boolean; s: number};
const lines: {ws: W[]; a: number; b: number}[] = [];
let i = 0;
for (const l of LINES) {
  const ws = l.map((x) => { const k = x.startsWith('*'); const w = x.replace(/^\*/, ''); const src = (words as {w: string; s: number}[])[i++]; if (src.w !== w) throw new Error(`Subtítulo no coincide: "${w}" vs "${src.w}" (#${i})`); return {w, k, s: src.s}; });
  lines.push({ws, a: ws[0].s, b: 0});
}
lines.forEach((l, k) => (l.b = k + 1 < lines.length ? lines[k + 1].a : 99));
if (i !== words.length) throw new Error('Faltan palabras en los subtítulos');

export const Caption: React.FC<{t: number; until: number}> = ({t, until}) => {
  const L = lines.find((l) => t >= l.a - 0.06 && t < l.b - 0.06);
  if (!L || t > until) return null;
  const len = L.ws.map((w) => w.w).join(' ').length;
  const size = len > 19 ? 78 : len > 14 ? 86 : 96;
  const cur = L.ws.reduce((m, w, k) => (t >= w.s - 0.06 ? k : m), 0);
  return (
    <div style={{position: 'absolute', top: 236, left: 40, right: 40, height: 130, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: size * 0.24, fontFamily: 'Sora', fontWeight: 800, fontSize: size, letterSpacing: '-0.035em', whiteSpace: 'nowrap', opacity: cl((until - t) * 6)}}>
      {L.ws.map((w, k) => {
        const p = t < w.s - 0.06 ? 0 : spring({frame: (t - w.s + 0.06) * FPS, fps: FPS, config: {damping: 13, stiffness: 210, mass: 0.5}});
        return <span key={k} style={{display: 'inline-block', color: w.k ? C.yel : k === cur ? '#fff' : '#a9b1d8', opacity: cl(p * 2), transform: `translateY(${(1 - p) * 26}px) scale(${0.82 + p * 0.18})`, textShadow: '0 6px 24px rgba(3,4,20,.75)'}}>{w.w.replace(/"\.$/, '"')}</span>;
      })}
    </div>
  );
};

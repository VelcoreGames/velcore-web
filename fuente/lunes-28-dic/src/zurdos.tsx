import React from 'react';
import {useCurrentFrame} from 'remotion';
import L0 from './data/zurdos.json';
import {At, Burst, C, Calendar, Check, cl, Confetti, eio, eo, FPS, lerp, Person, Pill, pop, pr, Rays, shake, soft, Sticker, T, wob, X} from './art';
import {ANA, Bubble, Card, cues, Cursor, Film, Heart, Hearts, IcAds, IcSocial, IcWeb, LEO, Lesson, Lines, LUIS, MIA, roll, SARA, Sc, Studio, Tag, TEO} from './kit';
import {Av, Burger, BurgerGhost, BurgerTop, Doll, Lineas, Mega, News} from './piezas';
const L = L0 as Lines, q = cues(L);
const END = q('inocente') + 1.25; export const LEN = END + 3.6;
const GENTE = [ANA, LUIS, SARA, TEO, LEO, MIA];
const GRIS = {hair: '#262c58', coat: '#3a4275', coat2: '#2d3463', skin: '#7680b5'};

const Hook: React.FC<{t: number}> = ({t}) => { const no = q('no'), g = eio(pr(t, no - 0.12, 0.35));
  return <g><At x={540} y={880}><Rays t={t} r={860} o={0.2} /><circle r={470} fill="url(#glowY)" opacity={0.7 * (1 - g)} /></At>
    <At x={540} y={880 + wob(t, 0.6, 10) + shake(t, no, 8)} s={1.62 * (0.82 + 0.18 * pop(t, 0))} r={wob(t, 0.5, 2)}><g opacity={1 - g}><Burger /></g><g opacity={g}><BurgerGhost /></g></At>
    {[0, 1, 2, 3, 4].map((i) => { const p = eo(pr(t, 0.05 + i * 0.1, 1.3)); return <At key={i} x={lerp(1250 + i * 160, 128 + i * 206, p)} y={1545} s={0.6}><Person t={t + i} look={GENTE[i]} walk={p < 0.98 ? 1 : 0} mood={t > no ? -1 : 1} look2={0} /></At>; })}
    <At x={540} y={900} s={pop(t, no + 0.05, {damping: 8})} r={-5}><Sticker text="¡No existía!" size={104} w={760} bg={C.pink} fg="#fff" /></At>
  </g>; };

const April: React.FC<{t: number}> = ({t}) => { const y = q('1998'), d = q('día'), a = eio(pr(t, d - 0.4, 0.4)), i0 = q('Inocentes');
  return <g><circle cx={540} cy={960} r={620} fill="url(#glowB)" /><g opacity={1 - a}><At x={540} y={880} s={1.55 * pop(t, q('primero') - 0.2)} r={wob(t, 0.4, 1.5)}><Calendar num="1" month="ABRIL" /></At><At x={540} y={880}><Burst t={t} s={q('abril')} r={390} n={18} /></At><At x={540} y={1370} s={pop(t, y - 0.05)}><T size={190} fill={C.yel} ls={-0.05} y={60}>{roll(t, y - 0.05, 1998, 0.55, 1970)}</T></At></g>
    {a > 0 && <g opacity={a}><At x={540} y={950}><Rays t={t} r={760} o={0.18} /></At><At x={540} y={960} s={3.1 * pop(t, d - 0.15)} r={wob(t, 0.9, 7)}><Doll /></At>{[[-330, -240, 1.1, -18], [330, -200, 1.2, 16], [-320, 260, 1, 12], [330, 280, 0.95, -12]].map(([x, y1, s, r], i) => <At key={i} x={540 + x} y={960 + y1} s={s * pop(t, i0 - 0.1 + i * 0.12)} r={r + wob(t, 1.1, 8, i)}><Doll /></At>)}<At x={540} y={940}><Confetti t={t} s={i0} sp={1000} n={46} /></At><At x={540} y={1480} s={pop(t, q('Estados') - 0.1)}><Pill text="Día de las bromas en EE. UU." size={46} bg="#fff" /></At></g>}</g>; };

const Ad: React.FC<{t: number}> = ({t}) => { const p = q('página'), a = q('anuncio'), h = q('hamburguesa', 2), z = q('zurdos');
  return <g><circle cx={540} cy={960} r={640} fill="url(#glowB)" /><At x={540} y={980} s={lerp(0.25, 1.06, eo(pr(t, q('Burger') - 0.3, 0.5)))} r={lerp(320, -2, eo(pr(t, q('Burger') - 0.3, 0.5)))}><News date="Miércoles 1 de abril de 1998">
      <g opacity={1 - pr(t, h - 0.3, 0.25)}><rect x={-330} y={-270} width={660} height={690} rx={18} fill="#ece5d2" opacity={pr(t, p - 0.1, 0.3)} /><Lineas x={-330} y={-250} w={310} n={8} /><Lineas x={20} y={-250} w={310} n={8} /><At y={110} s={pop(t, p)}><rect x={-330} y={-380} width={660} height={690} rx={18} fill={C.blue} /><T y={-60} size={60}>1 página</T><T y={16} size={60}>completa</T><At y={170} s={pop(t, a - 0.05, {damping: 8})}><T size={190} fill={C.yel} y={40}>?</T></At></At></g>
      <g opacity={pr(t, h - 0.3, 0.25)}><rect x={-330} y={-270} width={660} height={690} rx={18} fill="#ffe08a" /><T y={-180} size={74} fill="#14162e">¡NUEVA!</T><At y={90} s={1.3 * pop(t, h - 0.2, {damping: 9})}><Burger /></At></g></News></At>
    <At x={540} y={1470} s={pop(t, z - 0.05, {damping: 8})} r={-4}><Sticker text="Para zurdos" size={98} w={720} bg={C.pink} fg="#fff" /></At></g>; };

const Same: React.FC<{t: number}> = ({t}) => { const i0 = q('ingredientes'), g = q('girados'), n = q('180'), l = q('lechuga'), eq = q('equivocado'), sp = 74 * (eo(pr(t, i0 - 0.25, 0.4)) - eio(pr(t, g - 0.2, 0.35))), ang = eio(pr(t, g + 0.1, 1.0)) * 180, a = eio(pr(t, q('según') - 0.35, 0.4)), sx = Math.cos((ang * Math.PI) / 180);
  const N: [string, number, string][] = [['Pan', -268, '#f0a44c'], ['Lechuga', -140, '#4cc463'], ['Tomate', -20, '#ef4b4b'], ['Queso', 88, '#ffc93d'], ['Carne', 206, '#a8643c'], ['Pan', 350, '#e0953f']]; const lab = cl(pr(t, i0 + 0.05, 0.2)) * (1 - pr(t, g - 0.35, 0.15));
  const fall = eo(pr(t, l - 0.1, 0.6));
  return <g><circle cx={540} cy={960} r={640} fill="url(#glowB)" /><g opacity={1 - a}><At x={540} y={930} sx={1.24 * (Math.abs(sx) < 0.06 ? 0.06 : sx)} sy={1.24 * pop(t, q('los', 2) - 0.2)}><Burger sp={sp} /></At>
      {lab > 0 && N.map(([w, y, c], i) => <At key={i} x={i % 2 ? 182 : 898} y={930 + y * 1.24} s={0.95 * pop(t, i0 + 0.02 + i * 0.06)} o={lab}><Pill text={w} size={36} bg={c} fg={i === 4 ? '#fff' : '#14162e'} w={210} /></At>)}
      <At x={540} y={930} o={pr(t, g, 0.2)}><path d="M-360 40A360 130 0 0 0 330 100" stroke={C.yel} strokeWidth={18} fill="none" strokeLinecap="round" transform="translate(0 190)" /><path d="M0 -34L52 6L-14 38Z" fill={C.yel} transform="translate(340 280) rotate(-24)" /></At>
      <At x={540} y={1430} s={pop(t, g + 0.05)}><T size={180} fill={C.yel} y={60} ls={-0.05}>{Math.round(ang)}°</T></At></g>
    {a > 0 && <g opacity={a}>{([[290, 'Normal', true], [790, 'Zurda', false]] as [number, string, boolean][]).map(([x, n1, bad], i) => <g key={i}><At x={x} y={930}><Card w={460} h={760} fill={bad ? '#1b2358' : '#fff'} stroke={bad ? '#59629c' : C.yel} /><T y={-290} size={56} fill={bad ? '#aab4e6' : C.blue}>{n1}</T><At y={20} s={0.94}><Burger lean={bad ? 92 * fall : 0} tilt={bad ? 20 * fall : 0} /></At><At y={280} s={1.2}>{bad ? <X p={pr(t, eq - 0.05, 0.4)} r={46} /> : <Check p={pr(t, eq + 0.1, 0.4)} r={62} />}</At></At></g>)}<At x={540} y={1455} s={pop(t, eq, {damping: 9})}><Pill text="“Según ellos”, claro" size={50} bg="#fff" /></At></g>}</g>; };

const Reveal: React.FC<{t: number}> = ({t}) => { const b = q('broma'), u = q('una', 4), r = q('redonda'), l = q('lado', 2), a = eio(pr(t, u - 0.4, 0.4));
  return <g><circle cx={540} cy={960} r={640} fill="url(#glowB)" /><g opacity={1 - a}><At x={540} y={980 + shake(t, b, 10)} s={1.02 * pop(t, q('día', 2) - 0.2)} r={-3}><News date="Jueves 2 de abril de 1998"><T y={-190} size={56} fill="#14162e">La hamburguesa</T><T y={-126} size={56} fill="#14162e">para zurdos…</T><At y={90} s={0.98}><Burger /></At><Lineas x={-330} y={330} w={310} n={3} /><Lineas x={20} y={330} w={310} n={3} /></News></At>
      <At x={540} y={1040} s={lerp(2.5, 1, eo(pr(t, b - 0.05, 0.16)))} r={-12} o={pr(t, b - 0.05, 0.08)}><rect x={-440} y={-130} width={880} height={260} rx={36} fill="#fff" stroke={C.pink} strokeWidth={20} /><T y={42} size={118} fill={C.pink} ls={-0.03}>¡ERA BROMA!</T></At><At x={540} y={1040}><Burst t={t} s={b + 0.05} r={460} n={22} /></At></g>
    {a > 0 && <g opacity={a}><At x={540} y={930} s={1.12 * pop(t, u - 0.15)} r={t * 50}><BurgerTop /></At><At x={540} y={930} o={pr(t, r - 0.1, 0.25)}><circle r={356} fill="none" stroke={C.yel} strokeWidth={14} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - eio(pr(t, r - 0.1, 0.7))} strokeLinecap="round" transform="rotate(-90)" /></At>
      {([[170, '¿Izquierda?'], [910, '¿Derecha?']] as [number, string][]).map(([x, w], i) => <g key={i}><At x={[230, 850][i]} y={[590, 1290][i]} s={pop(t, r + 0.25 + i * 0.15)} r={[-6, 6][i]}><Sticker text={w} size={50} w={360} bg="#fff" /></At><At x={[230, 850][i]} y={[590, 1290][i]} s={1.2}><X p={pr(t, l - 0.1 + i * 0.1, 0.4)} r={46} /></At><g>{x < 0 && null}</g></g>)}
      <At x={540} y={1475} s={pop(t, l, {damping: 8})} r={-3}><Sticker text="¡No tiene lado!" size={76} w={760} /></At></g>}</g>; };

const Queue: React.FC<{t: number}> = ({t}) => { const m = q('miles', 2), h = q('habían'), o = q('otros'), e = q('exigieron'), a = eio(pr(t, o - 0.3, 0.35)), n = Math.round(eo(pr(t, m - 0.1, 1.3)) * 1000);
  return <g><circle cx={540} cy={960} r={640} fill="url(#glowB)" /><rect x={760} y={670} width={330} height={790} rx={26} fill="#1b2468" /><At x={925} y={612}><rect x={-165} y={-60} width={330} height={120} rx={24} fill={C.pink} /><T y={18} size={48}>Pedidos</T></At><At x={930} y={1290} s={1.02}><Person t={t} look={{...LEO, hat: undefined}} mood={t > e ? -1 : 0.2} look2={-14} /></At><rect x={700} y={1180} width={400} height={290} rx={20} fill="#e6a35a" /><rect x={690} y={1160} width={420} height={40} rx={18} fill="#ffd9a0" />
    {[0, 1, 2, 3].map((i) => { const mv = eo(pr(t, m - 0.3 + i * 0.08, 1.0)); return <At key={i} x={lerp(-420, 540 - i * 170, mv)} y={1470} s={0.98 - i * 0.04}><Person t={t + i * 1.4} look={[TEO, SARA, LUIS, ANA][i]} walk={mv < 0.98 ? 1 : 0} mood={1} look2={14} wave={i === 0 && t > h && t < o ? 1 : i === 1 && t > e ? 1 : 0} /></At>; })}<rect x={0} y={1468} width={1080} height={16} rx={8} fill="#fff" />
    <g opacity={1 - a}><At x={440} y={690} s={pop(t, h - 0.1)}><Bubble text={['¡Una para', 'zurdos, porfa!']} size={58} tail={1} /></At></g>
    <At x={400} y={690} s={pop(t, e - 0.15, {damping: 9})} r={shake(t, e, 3)}><Bubble text={['¿Y la de', 'diestros?', '¡La exijo!']} size={58} tail={-1} bg={C.yel} /></At>
    <At x={300} y={1552} s={pop(t, m) * (1 - a)}><Pill text={`+${n} pedidos`} size={42} bg="#fff" /></At></g>; };

const Why: React.FC<{t: number}> = ({t}) => { const f = q('fin'), e = q('ellos', 2);
  return <g><path d="M540 380L200 1460H880Z" fill="url(#beam)" opacity={0.75 * pr(t, q('porque') - 0.2, 0.3)} /><ellipse cx={540} cy={1450} rx={360} ry={48} fill={C.yel} opacity={0.35} />{[[150, 0], [330, 1], [750, 2], [930, 3]].map(([x, i]) => <At key={i} x={x} y={1420} s={0.78} o={0.55}><Person t={t + i} look={{...GRIS, style: i % 2 ? 'bob' : 'short'}} mood={0} look2={0} /></At>)}
    <At x={540} y={1450} s={1.35 * pop(t, q('qué') - 0.2)}><Person t={t} look={SARA} mood={t > f - 0.2 ? 1 : 0} look2={0} wave={t > f - 0.1 ? 1 : 0} /></At>
    <At x={300} y={640} s={pop(t, q('qué') - 0.05) * (1 - pr(t, f - 0.35, 0.15))}><T size={250} fill={C.yel}>?</T></At><At x={262} y={590} s={pop(t, f - 0.1, {damping: 8})}><Bubble text={['¡Por fin', 'alguien!']} size={68} tail={1} /></At><At x={700} y={860}><Hearts t={t} s={e - 0.3} n={9} w={360} h={360} /></At><At x={540} y={1525} s={pop(t, e, {damping: 9})}><Pill text="Pensaron en ellos" size={50} /></At></g>; };

const Les: React.FC<{t: number}> = ({t}) => { const td = q('para', 3), n = q('nadie'), ti = q('para', 4), s = q('sí'), a = eio(pr(t, ti - 0.35, 0.35));
  return <g><Lesson t={t} s={q('lección') - 0.1} /><circle cx={540} cy={1000} r={600} fill="url(#glowB)" />
    {[0, 1, 2, 3, 4].map((i) => { const me = i === 2; return <At key={i} x={130 + i * 205} y={1480} s={me ? lerp(0.8, 1.15, a) : 0.8} o={me ? 1 : lerp(1, 0.3, a)}><Person t={t + i} look={me && a > 0.4 ? TEO : {...GRIS, style: i % 2 ? 'bob' : 'short'}} mood={me && a > 0.4 ? 1 : 0} look2={0} wave={me && t > s ? 1 : 0} /></At>; })}
    <g opacity={1 - a}><At x={250} y={790} s={0.95 * pop(t, td - 0.3)} r={-8 + wob(t, 3, 3)}><Mega /></At><At x={700} y={770} s={pop(t, td - 0.05)}><Card w={560} h={190} fill="#59629c" /><T y={24} size={70}>“Para todos”</T></At>{[0, 1, 2].map((i) => <At key={i} x={330 + i * 200} y={985 + wob(t, 0.7, 10, i)} s={pop(t, n - 0.2 + i * 0.12)}><T size={64} fill="#aab4e6">zzz</T></At>)}</g>
    {a > 0 && <g opacity={a}><At x={540} y={690} s={pop(t, ti - 0.1, {damping: 8})}><Card w={620} h={220} fill={C.yel} /><T y={34} size={104} fill="#14162e">“Para ti”</T></At><At x={760} y={960}><Hearts t={t} s={s - 0.1} n={8} w={240} h={260} /></At></g>}</g>; };

const Pick: React.FC<{t: number}> = ({t}) => { const e = q('elige'), h = q('háblale'), s = q('solo'), k = 4, c = eio(pr(t, e, 0.75)), on = t > q('quién'), up = eio(pr(t, h - 0.25, 0.4));
  return <g><circle cx={540} cy={960} r={640} fill="url(#glowB)" /><g transform={`translate(0 ${lerp(0, -120, up)})`}>{GENTE.map((l, i) => <Av key={i} id={`zp${i}`} x={210 + (i % 3) * 330} y={760 + Math.floor(i / 3) * 330} r={132} look={l} t={t + i} mood={1} s={pop(t, e - 0.25 + i * 0.05) * (on && i === k ? 1.1 : 1)} o={on && i !== k ? 0.32 : 1} ring={on && i === k ? C.yel : undefined} bg={['#ffd6e3', '#dfe5ff', '#d9f7e4', '#fff4cc', '#d9f7e4', '#eadcff'][i]} />)}</g>
    {up < 0.6 && <Cursor x={lerp(980, 580, c)} y={lerp(1500, 1120, c)} p={pr(t, q('quién'), 0.4)} />}
    <At x={540} y={1370} s={soft(t, h - 0.15)}><Card w={900} h={300} fill="#fff" /><T y={-70} size={48} fill="#6a7196" w={700}>Háblale de su problema:</T><T y={14} size={62} fill="#14162e">“¿Se te cae la lechuga</T><T y={86} size={62} fill="#14162e">del lado malo?”</T></At><At x={945} y={1230} s={pop(t, s, {damping: 8})}><Heart s={1.9} /></At></g>; };

const Vel: React.FC<{t: number}> = ({t}) => { const i0 = q('ideal'), p = eio(pr(t, q('Velcore') - 0.1, 0.9));
  return <Studio t={t} title="Háblale a tu cliente ideal" rows={[['Páginas', 'Con las palabras de tu cliente', q('páginas'), C.blue2, IcWeb], ['Anuncios', 'Solo para quien sí te compra', q('anuncios'), C.yel, IcAds], ['Contenido', 'De lo que solo a él le pasa', q('contenido'), C.pink, IcSocial]]}>
    {[LUIS, ANA, TEO, SARA, LEO].map((l, i) => { const me = i === 2; return <Av key={i} id={`zv${i}`} x={180 + i * 180} y={820} r={78} look={l} t={t + i} s={soft(t, q('Velcore') - 0.4 + i * 0.05) * (me ? lerp(1, 1.36, p) : 1)} o={me ? 1 : lerp(1, 0.35, p)} ring={me && p > 0.5 ? C.yel : undefined} />; })}<At x={540} y={968} s={pop(t, i0 - 0.05)}><Pill text="¡Es él!" size={38} /></At></Studio>; };

const Punch: React.FC<{t: number}> = ({t}) => { const td = q('todos', 2), i0 = q('inocente');
  return <g><At x={540} y={1000}><Rays t={t} r={860} o={0.2} /><circle r={540} fill="url(#glowB)" /></At><At x={540} y={1450} s={1.45 * pop(t, q('porque', 2) - 0.05)}><Person t={t} look={LUIS} mood={t > i0 ? -1 : 1} look2={0} /></At><At x={540} y={1450} s={1.45 * pop(t, q('porque', 2) - 0.05)}><g transform="translate(6 -272)"><rect x={-116} y={-60} width={232} height={120} rx={14} fill="#fff" stroke="#c3cdf3" strokeWidth={5} /><T y={-8} size={34} fill="#14162e">Vendo</T><T y={34} size={34} fill="#14162e">para todos</T></g></At>
    {[0, 1, 2, 3].map((i) => <At key={i} x={[190, 890, 230, 860][i]} y={[760, 700, 1140, 1100][i]} s={pop(t, td - 0.3 + i * 0.12) * (1 - pr(t, i0 - 0.25, 0.15))}><T size={110} fill="#8b93bd">?</T></At>)}
    {[0, 1, 2].map((i) => <At key={i} x={[760, 250, 830][i]} y={[1010, 850, 690][i]} s={lerp(2.2, [1.5, 1.1, 0.9][i], cl(pop(t, i0 - 0.05 + i * 0.12)))} o={cl(pop(t, i0 - 0.05 + i * 0.12) * 3)} r={[14, -16, 10][i] + wob(t, 1.1, 6, i)}><Doll /></At>)}
    <At x={540} y={950}><Confetti t={t} s={i0} sp={1050} n={52} /></At><At x={540} y={1490} s={pop(t, i0, {damping: 8})} r={-3}><Sticker text="¡Inocente palomita!" size={76} w={880} /></At></g>; };

export const Zurdos: React.FC = () => { const t = useCurrentFrame() / FPS; const b = [0, q('primero'), q('Burger'), q('los', 2), q('al'), q('pero', 2), q('por', 2), q('lección') - 0.18, q('elige'), q('en', 4), q('porque', 2)];
  const S = [Hook, April, Ad, Same, Reveal, Queue, Why, Les, Pick, Vel, Punch], K = ['zoom', 'up', 'left', 'up', 'left', 'left', 'up', 'up', 'left', 'up', 'zoom'] as const, O = ['up', 'left', 'up', 'left', 'left', 'up', 'up', 'left', 'up', 'zoom', 'zoom'] as const;
  return <Film t={t} L={L} end={END} tail={['Háblale a', 'tu', 'cliente']}>{S.map((X1, i) => <Sc key={i} t={t} a={b[i]} b={i < 10 ? b[i + 1] : END + 0.3} k={K[i]} out={O[i]}>{() => <X1 t={t} />}</Sc>)}</Film>; };

import React from 'react';
import {useCurrentFrame} from 'remotion';
import L0 from './data/resumen.json';
import {At, back, C, Calendar, Check, cl, Confetti, eio, eo, FPS, lerp, Person, Pill, pop, pr, Rays, rnd, shake, soft, Sticker, T, wob, X, Burst} from './art';
import {Card, cues, Cursor, Film, Heart, Hearts, IcAuto, IcBrush, IcSocial, Lesson, LEO, Lines, LUIS, miles, MIA, Phone, SARA, ANA, Sc, Star, Studio, Tag, TEO, Bubble} from './kit';
const L = L0 as Lines, q = cues(L);
const END = q('clientes', 2) + 1.05; export const LEN = END + 3.6;

// tarjeta tipo "tu año" (diseño propio)
const Disc: React.FC<{t: number; r?: number}> = ({t, r = 90}) => <g transform={`rotate(${t * 60})`}><circle r={r} fill="#14162e" />{[0.86, 0.72, 0.58].map((k) => <circle key={k} r={r * k} fill="none" stroke="#3a4488" strokeWidth={3} />)}<circle r={r * 0.4} fill={C.yel} /><circle r={r * 0.09} fill="#14162e" /><path d={`M${r * 0.2} ${-r * 0.2}L${r * 0.3} ${-r * 0.28}`} stroke="#14162e" strokeWidth={6} /></g>;
const Year: React.FC<{t: number; id: string; big?: string}> = ({t, id, big = '2026'}) => <g><defs><linearGradient id={id} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#ff5c8a" /><stop offset=".5" stopColor="#a04bff" /><stop offset="1" stopColor="#1e3dff" /></linearGradient></defs><rect x={-210} y={-400} width={420} height={800} fill={`url(#${id})`} /><circle cx={-150 + wob(t, 0.2, 20)} cy={-260} r={150} fill={C.yel} opacity={0.9} /><circle cx={170} cy={250 + wob(t, 0.25, 20)} r={170} fill="#22c55e" opacity={0.85} /><T y={-150} size={48}>Tu año</T><T y={-30} size={150} ls={-0.07}>{big}</T><At y={130}><Disc t={t} /></At>{[0, 1, 2, 3, 4].map((i) => <rect key={i} x={-96 + i * 42} y={300 - 44 * Math.abs(Math.sin(t * 5 + i * 1.3)) - 14} width={26} height={44 * Math.abs(Math.sin(t * 5 + i * 1.3)) + 14} rx={9} fill="#fff" />)}</g>;
const Mini: React.FC<{i: number}> = ({i}) => <g><rect x={-34} y={-58} width={68} height={116} rx={14} fill={[C.pink, '#a04bff', C.blue2, C.green, C.yel][i % 5]} stroke="#fff" strokeWidth={5} /><circle cy={14} r={17} fill="#fff" opacity={0.9} /><rect x={-20} y={-38} width={40} height={12} rx={6} fill="#fff" /></g>;

// 1. Gancho
const Hook: React.FC<{t: number}> = ({t}) => { const n = q('635'), p = q('pagaron'), c = eo(pr(t, n - 0.35, 1.25)), sh = q('compartió');
  return <g><At x={540} y={1000}><Rays t={t} r={820} o={0.16} c="#8aa6ff" /><circle r={520} fill="url(#glowB)" /></At>
    {Array.from({length: 46}, (_, i) => { const k = ((t - sh + 0.3) * 0.62 + rnd(i, 2)) % 1, a = rnd(i, 1) * 6.283, R = 160 + k * 780; return t > sh - 0.3 ? <At key={i} x={540 + Math.cos(a) * R} y={990 + Math.sin(a) * R * 0.9} s={(0.5 + k * 0.6) * cl(k * 6)} r={rnd(i, 5) * 50 - 25} o={cl((1 - k) * 3) * cl((t - sh + 0.3) * 2)}><Mini i={i} /></At> : null; })}
    <At x={540} y={950} s={0.98 * (0.86 + 0.14 * pop(t, 0))} r={wob(t, 0.5, 2) - 3}><Phone id="h1"><Year t={t} id="yg1" /></Phone></At>
    {t > n - 0.4 && <At x={540} y={1180} s={pop(t, n - 0.35, {damping: 10})}><rect x={-480} y={-108} width={960} height={216} rx={48} fill="#0b1038" stroke={C.yel} strokeWidth={8} /><T y={26} size={138} fill={C.yel} ls={-0.055}>{miles(Math.round(c * 635) * 1000000)}</T><T y={78} size={36} w={700}>veces compartido en 1 día</T></At>}
    <At x={540} y={1430} s={pop(t, p - 0.15, {damping: 8})} r={-3}><Sticker text="Pagado: $0" size={74} w={560} /></At></g>; };

// 2. Récord
const Record: React.FC<{t: number}> = ({t}) => { const sp = q('Spotify'), d = q('2'), r = q('récord'), h = q('24'), y = q('2025'), g = eo(pr(t, h, 1.0)), z = eo(pr(t, q('toda') - 0.1, 0.6)), sw = eio(pr(t, d - 0.6, 0.4)), sw2 = eio(pr(t, h - 0.55, 0.4));
  return <g><circle cx={540} cy={960} r={640} fill="url(#glowB)" />
    <g opacity={1 - sw}><At x={540} y={950} s={1.05 * pop(t, q('resumen') - 0.35)} r={wob(t, 0.5, 2)}><Phone id="r1"><Year t={t} id="yg2" /></Phone></At><At x={540} y={1450} s={pop(t, sp - 0.05)}><Pill text="Resumen anual de Spotify" size={46} bg="#fff" /></At></g>
    {sw > 0 && sw2 < 1 && <g opacity={sw * (1 - sw2)}><At x={540} y={1020} s={1.75 * pop(t, d - 0.35)} r={wob(t, 0.4, 1.5)}><Calendar num="2" c={C.blue2} /></At><At x={540} y={1020}><Burst t={t} s={d} r={400} n={18} /></At><At x={540} y={1452} s={pop(t, r - 0.1, {damping: 8})} r={-4}><Sticker text="¡Récord!" size={90} w={560} /></At><At x={540} y={1000}><Confetti t={t} s={r} sp={1000} n={50} /></At></g>}
    {sw2 > 0 && <g opacity={sw2}><At x={540} y={980}><Card w={920} h={960} fill="#131a4a" stroke="#3a47a8" /></At><T x={540} y={590} size={46} w={700} fill="#c9d2ff">Veces que se compartió</T><rect x={160} y={1310} width={760} height={8} rx={4} fill="#5b6cf0" />
      <rect x={600} y={1310 - 590 * g} width={230} height={590 * g} rx={28} fill="url(#yelg)" /><T x={715} y={1376} size={42}>2026</T><T x={715} y={1420} size={32} f="Roboto" w={500} fill="#c9d2ff" ls={0}>solo 24 horas</T>
      <rect x={250} y={1310 - 500 * z} width={230} height={500 * z} rx={28} fill="#5b6cf0" /><g opacity={pr(t, y - 0.7, 0.3)}><T x={365} y={1376} size={42}>2025</T><T x={365} y={1420} size={32} f="Roboto" w={500} fill="#c9d2ff" ls={0}>toda la campaña</T></g>
      <At x={715} y={1310 - 590 * g - 40} s={pop(t, h + 0.6)}><Pill text="+635 millones" size={36} bg="#fff" /></At></g>}
    <At x={540} y={1520} s={soft(t, h + 0.3)}><Tag text="Datos de Spotify vía Forbes, dic 2026" /></At></g>; };

// 3. El truco
const Trick: React.FC<{t: number}> = ({t}) => { const s = q('cuál'), k = q('truco'); return <g><At x={540} y={1000}><Rays t={t} r={760} o={0.18} /><circle r={480} fill="url(#glowY)" opacity={0.6} /></At><At x={540 + wob(t, 0.7, 60)} y={980 + wob(t, 0.9, 34, 1)} s={1.7 * pop(t, s - 0.1)} r={-8}><circle r={170} fill="#0d1238" stroke="#fff" strokeWidth={34} /><rect x={-26} y={184} width={52} height={190} rx={26} fill={C.yel} transform="rotate(-40)" /><T y={92} size={270} fill={C.yel}>?</T></At><At x={540} y={1452} s={pop(t, k, {damping: 8})} r={-3}><Sticker text="El truco está en 3 cosas" size={56} w={860} /></At></g>; };
const Num: React.FC<{t: number; s: number; n: number; text: string}> = ({t, s, n, text}) => { const u = eio(pr(t, s + 0.42, 0.35)); return <At x={lerp(540, 150, u)} y={lerp(960, 510, u)} s={lerp(3.2, 0.92, u) * pop(t, s - 0.12, {damping: 9})}><circle r={82} fill={C.yel} /><T y={40} size={112} fill="#14162e">{n}</T><At x={104} o={pr(u, 0.8, 0.2)}><T y={22} size={62} a="start">{text}</T></At></At>; };

// 4. Uno: habla de ti
const One: React.FC<{t: number}> = ({t}) => { const u = q('uno'), no = q('Spotify', 2), ti = q('ti'), ch: [string, string, number, React.ReactNode][] = [['Tus canciones', '#ff5c8a', q('canciones'), <path key="a" d="M-10 22V-24L24 -30V14" stroke="#fff" strokeWidth={8} fill="none" strokeLinejoin="round" />], ['Tus minutos', C.blue2, q('minutos'), <g key="b"><circle r={26} fill="none" stroke="#fff" strokeWidth={8} /><path d="M0 -14V2L12 10" stroke="#fff" strokeWidth={7} fill="none" strokeLinecap="round" /></g>], ['Tu año', C.green, q('año'), <Star key="c" r={24} c="#fff" />]], f = pr(t, ti - 0.15, 0.3);
  return <g><circle cx={540} cy={960} r={600} fill="url(#glowB)" />{t > u + 0.42 && <g>
      <At x={540} y={900} s={0.94} o={pr(t, u + 0.5, 0.25)}><Phone id="o1" h={680}><rect x={-210} y={-400} width={420} height={800} fill="#1b2358" /><g opacity={1 - f}><T y={-20} size={64}>Spotify</T><T y={40} size={32} f="Roboto" w={500} fill="#aab4e6" ls={0}>Somos la mejor app</T></g><At y={170} s={1.3 * pop(t, no + 0.05) * (1 - f)}><X p={pr(t, no + 0.05, 0.4)} r={52} /></At>
        <g opacity={f}><rect x={-210} y={-400} width={420} height={800} fill={C.yel} /><At y={350} s={1.12}><Person t={t} look={ANA} mood={1} look2={0} wave={1} /></At></g></Phone></At>
      <At x={800} y={690} s={pop(t, ti - 0.08, {damping: 8})} r={8}><Sticker text="TÚ" size={130} w={290} bg="#fff" /></At>
      {ch.map(([n, c, s, ic], i) => <At key={n} x={[270, 810, 540][i]} y={[1330, 1330, 1470][i] + wob(t, 0.5, 5, i)} s={pop(t, s - 0.05)}><rect x={-235} y={-58} width={470} height={116} rx={58} fill="#fff" /><At x={-172}><circle r={46} fill={c} />{ic}</At><T x={28} y={15} size={42} fill="#14162e" w={700}>{n}</T></At>)}</g>}
    <Num t={t} s={u} n={1} text="Habla de ti" /></g>; };

// 5. Dos: te hace sentir único
const Two: React.FC<{t: number}> = ({t}) => { const d = q('dos'), un = q('único'), pre = q('presumes'), on = pr(t, un - 0.1, 0.3), pz = eio(pr(t, pre - 0.35, 0.4)), g = {...LUIS, coat: '#3a4275', coat2: '#2d3463', hair: '#262c58', skin: '#7680b5'};
  return <g>{t > d + 0.42 && <g><path d="M540 380L230 1440H850Z" fill="url(#beam)" transform="translate(0 0)" opacity={on * 0.7} /><ellipse cx={540} cy={1430} rx={330} ry={46} fill={C.yel} opacity={0.35 * on} />
      <g opacity={(1 - 0.45 * on) * pr(t, d + 0.45, 0.25)}>{[[130, 0.74], [330, 0.78], [750, 0.78], [950, 0.74]].map(([x, s], i) => <At key={i} x={x} y={1400} s={s}><Person t={t + i} look={{...g, style: i % 2 ? 'bob' : 'short'}} mood={0} look2={0} /></At>)}</g>
      <At x={540} y={1430} s={lerp(0.86, 1.22, on) * pop(t, d + 0.45)}><Person t={t} look={on > 0.3 ? {...SARA, coat: C.pink, coat2: '#d23a68'} : g} mood={on > 0.3 ? 1 : 0} look2={6} wave={pz > 0.5 ? 1 : 0} /></At>
      <At x={540} y={730 - (1 - cl(pop(t, un))) * 180} s={0.95 * pop(t, un, {damping: 9})}><path d="M-90 40L-106 -40L-48 0L0 -66L48 0L106 -40L90 40Z" fill="url(#yelg)" stroke="#d89a00" strokeWidth={6} strokeLinejoin="round" /></At>
      <At x={745} y={890} s={0.42 * pz} r={12 + wob(t, 1.4, 5)}><Phone id="t2"><Year t={t} id="yg3" /></Phone></At><At x={745} y={760}><Hearts t={t} s={pre} n={8} w={260} h={240} /></At>
      <At x={540} y={1500} s={pop(t, pre, {damping: 8})} r={-3}><Sticker text="¡Y lo presumes!" size={62} w={640} /></At></g>}
    <Num t={t} s={d} n={2} text="Te hace único" /></g>; };

// 6. Tres: listo para historias
const Three: React.FC<{t: number}> = ({t}) => { const s = q('tres'), hi = q('historias'), tq = q('toque'), li = q('listo', 2), fly = eio(pr(t, tq + 0.12, 0.6)), cm = eio(pr(t, hi, tq - hi));
  return <g><circle cx={540} cy={980} r={600} fill="url(#glowB)" />{t > s + 0.42 && <g opacity={pr(t, s + 0.42, 0.25)}>
      <At x={540} y={1010} s={1.02}><Phone id="t3" h={860} w={470}><rect x={-240} y={-430} width={480} height={860} fill="#0f1540" />
        {[-170, -57, 57, 170].map((x, i) => <At key={x} x={x} y={-330} s={i === 0 ? 1 + 0.28 * Math.sin(cl(pr(t, li - 0.1, 0.4)) * 3.14) : 1}><circle r={48} fill="none" stroke={i === 0 ? (fly > 0.95 ? C.yel : '#3a47a8') : '#3a47a8'} strokeWidth={8} /><circle r={38} fill={['#ff5c8a', '#5b6cf0', '#22c55e', '#a07bff'][i]} />{i === 0 && <T y={12} size={34} w={700}>Tú</T>}</At>)}
        <At x={lerp(0, -170, fly)} y={lerp(-8, -330, fly)} s={lerp(0.62, 0.08, fly)} o={1 - pr(fly, 0.85, 0.15)}><clipPath id="mc"><rect x={-210} y={-400} width={420} height={800} rx={50} /></clipPath><g clipPath="url(#mc)"><Year t={t} id="yg4" /></g></At>
        <At y={340}><rect x={-190} y={-46} width={380} height={92} rx={46} fill={t > tq ? C.green : C.blue2} /><T y={14} size={38} w={700}>{t > li ? '¡Compartido!' : 'Compartir'}</T></At></Phone></At>
      <Cursor x={lerp(980, 640, cm)} y={lerp(1500, 1364, cm)} p={pr(t, tq, 0.4)} /><At x={370} y={680}><Burst t={t} s={li} r={110} /></At><At x={540} y={1000}><Confetti t={t} s={li} sp={900} n={44} /></At>
      <At x={850} y={860} s={pop(t, li, {damping: 8})} r={8}><Check p={pr(t, li, 0.4)} r={96} /></At></g>}
    <Num t={t} s={s} n={3} text="Listo para historias" /></g>; };

// 7. Nadie te pidió / te dieron algo
const Give: React.FC<{t: number}> = ({t}) => { const p = q('pidió'), d = q('dieron'), e = q('enseñar'), a = eio(pr(t, d - 0.35, 0.4)), op = eo(pr(t, q('algo') - 0.05, 0.45));
  return <g><circle cx={540} cy={980} r={620} fill="url(#glowB)" /><g opacity={1 - a}><At x={540} y={1000} s={2.3 * pop(t, q('nadie', 2) - 0.1)} r={-10 + shake(t, p, 5)}><path d="M-120 -34L70 -110V110L-120 34Z" fill="#fff" /><rect x={-168} y={-44} width={60} height={88} rx={20} fill={C.pink} /><path d="M-104 40L-80 124H-40L-58 58Z" fill={C.pink} /><path d="M104 -50Q134 0 104 50M136 -84Q190 0 136 84" stroke={C.yel} strokeWidth={14} fill="none" strokeLinecap="round" /></At><At x={540} y={1000} s={2.6 * pop(t, p)}><X p={pr(t, p, 0.45)} r={64} /></At><At x={540} y={1450} s={pop(t, q('anunciaras') - 0.1)}><Pill text="Nadie te lo pidió" size={52} bg="#fff" /></At></g>
    {a > 0 && <g opacity={a}><At x={540} y={1010} o={op}><Rays t={t} r={760} o={0.26} /></At>
      <At x={540} y={lerp(1200, 860, op)} s={lerp(0.2, 0.68, op)} r={wob(t, 0.5, 3)}><Phone id="g1"><Year t={t} id="yg5" /></Phone></At>
      <At x={540} y={1270}><rect x={-230} y={-90} width={460} height={270} rx={24} fill={C.pink} /><rect x={-40} y={-90} width={80} height={270} fill={C.yel} /><At x={lerp(0, 270, op)} y={lerp(-120, -250, op)} r={op * 38}><rect x={-256} y={-46} width={512} height={92} rx={22} fill="#ff7da2" /><rect x={-40} y={-46} width={80} height={92} fill={C.yel} /><path d="M0 -46C-120 -160 -190 -60 0 -46C190 -60 120 -160 0 -46Z" fill="url(#yelg)" stroke="#d89a00" strokeWidth={5} /></At></At>
      <At x={540} y={1100}><Confetti t={t} s={q('algo')} sp={900} n={40} /></At><At x={540} y={1490} s={pop(t, e, {damping: 8})} r={-3}><Sticker text="Algo que quieres enseñar" size={52} w={800} /></At></g>}</g>; };

// 8. Tu negocio: la tarjeta de Ana
const Yours: React.FC<{t: number}> = ({t}) => { const neg = q('negocio'), c = q('compró'), f = q('favorito'), g = q('gracias'), n = q('nombre'), u = eio(pr(t, q('dile') - 0.35, 0.4));
  return <g><circle cx={540} cy={980} r={640} fill="url(#glowB)" /><g opacity={1 - u}><At x={540} y={1370} s={1.15 * pop(t, q('esto') - 0.05)}><rect x={-360} y={-560} width={720} height={570} rx={20} fill="#1b2468" />{Array.from({length: 9}, (_, i) => <path key={i} d={`M${-378 + i * 84} -470h84v70q-42 40 -84 0Z`} fill={i % 2 ? '#fff' : C.pink} />)}<rect x={-300} y={-640} width={600} height={130} rx={24} fill="#fff" /><T y={-554} size={66} fill={C.blue}>Tu negocio</T><rect x={-310} y={-340} width={330} height={230} rx={16} fill="#ffe9a8" /><rect x={90} y={-340} width={200} height={350} rx={12} fill="#ffdf8a" /><circle cx={262} cy={-160} r={11} fill="#8a5a3b" />{[0, 1, 2].map((i) => <At key={i} x={-240 + i * 96} y={-150}><rect x={-30} y={-46} width={60} height={86} rx={10} fill={[C.pink, C.blue2, C.green][i]} /></At>)}<rect x={-430} y={8} width={860} height={18} rx={9} fill="#fff" /></At><At x={540} y={1480} s={pop(t, q('semana') - 0.2)}><Pill text="Esta misma semana" size={50} /></At></g>
    {u > 0 && <g opacity={u}><At x={540} y={960} s={lerp(0.85, 1, u)}><Card w={800} h={1010} fill="#fff" /><path d="M-400 -465q0 -40 40 -40h720q40 0 40 40v190h-800Z" fill={C.blue} /><At x={-270} y={-390}><circle r={74} fill="#fff4cc" /><clipPath id="ana"><circle r={74} /></clipPath><g clipPath="url(#ana)"><At y={310} s={0.64}><Person t={t} look={ANA} mood={1} look2={0} /></At></g></At><T x={-165} y={-396} size={38} a="start" w={600} fill="#cdd6ff">Tu 2026 con nosotros</T><T x={-165} y={-338} size={56} a="start">{t > n - 0.1 ? 'Ana' : '[nombre]'}</T>
        {[[-110, 220], [134, 200], [372, 168]].map(([y, h]) => <rect key={y} x={-350} y={y - h / 2} width={700} height={h} rx={34} fill="#f1f3fb" />)}<At y={-110} s={soft(t, c - 0.5)}><rect x={-350} y={-110} width={700} height={220} rx={34} fill="#eef1ff" /><T x={-190} y={56} size={170} fill={C.blue} ls={-0.06}>{Math.max(1, Math.round(7 * eo(pr(t, c - 0.35, 0.7))))}</T><T x={-70} y={-2} size={46} a="start" fill="#14162e">compras</T><T x={-70} y={48} size={34} a="start" fill="#5b628a" w={500} f="Roboto" ls={0}>este año</T></At>
        <At y={134} s={soft(t, f - 0.35)}><rect x={-350} y={-100} width={700} height={200} rx={34} fill="#fff4cc" /><At x={-215}><rect x={-54} y={-46} width={108} height={110} rx={18} fill="#a07bff" /><rect x={-5} y={-74} width={10} height={28} fill="#14162e" /><path d="M0 -112Q20 -84 0 -66Q-20 -84 0 -112Z" fill="#ff9a3d" /></At><T x={-110} y={-12} size={34} a="start" fill="#7a5a00" w={500} f="Roboto" ls={0}>Tu favorito</T><T x={-110} y={40} size={42} a="start" fill="#14162e">Vela de lavanda</T></At>
        <At y={372} s={pop(t, g - 0.05, {damping: 9})}><rect x={-350} y={-84} width={700} height={168} rx={84} fill={C.pink} /><T y={24} size={68}>{t > n - 0.1 ? '¡Gracias, Ana!' : '¡Gracias!'}</T></At></At>
      <At x={860} y={1290}><Hearts t={t} s={n} n={8} w={200} h={420} /></At><At x={540} y={1530} s={soft(t, q('cuántas'))}><Tag text="Ejemplo ilustrativo" /></At></g>}</g>; };

// 9. Lección
const Les: React.FC<{t: number}> = ({t}) => { const m = q('marca'), m2 = q('marca', 2), el = q('ella'), a = eio(pr(t, q('comparte', 2) - 0.3, 0.4));
  return <g><Lesson t={t} s={q('lección') - 0.1} /><circle cx={540} cy={980} r={560} fill="url(#glowB)" />
    <g opacity={1 - a}><At x={540} y={980} s={1.05 * pop(t, q('lección') + 0.2)}><Card w={640} h={560} fill="#fff" /><circle cy={-60} r={130} fill={C.blue} /><At y={-56}><Star r={70} c="#fff" /></At><T y={190} size={74} fill="#14162e">Tu marca</T></At><At x={800} y={760} s={1.5 * pop(t, m)}><X p={pr(t, m, 0.4)} r={54} /></At></g>
    {a > 0 && <g opacity={a}><At x={540} y={1010}><Rays t={t} r={700} o={0.18} /></At><At x={780} y={1000}><ellipse rx={212} ry={330} fill="#ffcf3f" /><ellipse rx={182} ry={298} fill="#cfe0ff" /><clipPath id="mir"><ellipse rx={182} ry={298} /></clipPath><g clipPath="url(#mir)"><At y={470} s={1.12}><Person t={t} look={{...ANA, coat: C.pink}} mood={1} look2={-6} wave={1} /></At>{[0, 1, 2, 3].map((i) => <At key={i} x={[-120, 120, -90, 110][i]} y={[-160, -190, -10, 40][i]} s={pop(t, el + i * 0.08) * (1 + wob(t, 1.2, 0.12, i))}><Star r={22} /></At>)}</g><path d="M-120 -170Q-90 -240 -40 -262" stroke="#fff" strokeWidth={14} fill="none" strokeLinecap="round" opacity={0.8} /><rect x={-20} y={322} width={40} height={150} fill="#ffcf3f" /><rect x={-120} y={462} width={240} height={26} rx={13} fill="#ffcf3f" /></At>
      <At x={290} y={1476} s={1.12}><Person t={t + 1} look={ANA} mood={1} look2={20} /></At>
      <At x={330} y={710} s={pop(t, m2 + 0.1)}><Bubble text={['Lo que tu marca', 'dice de ella']} size={44} tail={-1} /></At></g>}</g>; };

// 10. Velcore
const Vel: React.FC<{t: number}> = ({t}) => { const co = q('contenido'), sh = q('compartir'), P: [string, React.ReactNode][] = [[C.pink, <Star key="1" r={44} c="#fff" />], ['#a07bff', <Heart key="2" s={1.2} c="#fff" />], [C.green, <T key="3" y={28} size={78}>2027</T>]];
  return <Studio t={t} title="Contenido que se comparte" rows={[['Diseño', 'Piezas que dan ganas de subir', q('diseño'), C.pink, IcBrush], ['Redes', 'Plan y publicaciones del mes', q('redes'), C.blue2, IcSocial], ['Automatización', 'Una tarjeta para cada cliente', q('automatización'), C.yel, IcAuto]]}>
    {P.map(([c, ic], i) => { const n = Math.round(eo(pr(t, sh - 0.3 + i * 0.1, 0.9)) * [128, 246, 97][i]); return <At key={i} x={256 + i * 284} y={820} s={soft(t, co - 0.4 + i * 0.12)}><rect x={-126} y={-136} width={252} height={272} rx={30} fill="#fff" /><rect x={-112} y={-122} width={224} height={176} rx={22} fill={c} /><At y={-34}>{ic}</At><path d="M-84 98q22 -30 44 -4M-52 78l16 14l-18 14" stroke="#14162e" strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" /><T x={24} y={110} size={38} fill="#14162e">{n}</T></At>; })}
  </Studio>; };

// 11. Remate
const Punch: React.FC<{t: number}> = ({t}) => { const m = q('mejor'), c = q('clientes', 2), P = [LUIS, SARA, LEO, ANA, TEO, MIA];
  return <g><At x={540} y={1000}><Rays t={t} r={860} o={0.2} /><circle r={560} fill="url(#glowB)" /></At>
    {P.map((l, i) => { const x = 210 + (i % 3) * 330, y = 760 + Math.floor(i / 3) * 420, s = q('publican') - 0.35 + i * 0.1; return <g key={i}><At x={x} y={y} s={pop(t, s)}><circle r={132} fill={['#fff4cc', '#ffd6e3', '#d9f7e4', '#dfe5ff', '#ffe2c2', '#eadcff'][i]} /><clipPath id={`pu${i}`}><circle r={132} /></clipPath><g clipPath={`url(#pu${i})`}><At y={440} s={0.92}><Person t={t + i} look={l} mood={1} look2={0} /></At></g></At><At x={x + 104} y={y - 92} s={0.17 * pop(t, s + 0.2)} r={10 + wob(t, 1, 5, i)}><Phone id={`pp${i}`}><Year t={t} id={`yp${i}`} big="Tú" /></Phone></At></g>; })}
    <At x={540} y={970} s={1.5 * pop(t, q('porque') + 0.05) * (1 - eio(pr(t, q('publican') - 0.55, 0.3)))}><path d={`M-200 -80H200V80H-200Z`} fill="none" /><Star r={200} /><T y={4} size={52} fill="#14162e">El mejor</T><T y={58} size={52} fill="#14162e">anuncio</T></At>
    <At x={540} y={1000}><Confetti t={t} s={c} sp={1050} n={54} /></At><At x={540} y={1440} s={pop(t, c, {damping: 8})} r={-3}><Sticker text="Publicado por tus clientes" size={52} w={860} /></At></g>; };

export const Resumen: React.FC = () => { const t = useCurrentFrame() / FPS; const b = {rec: q('es'), tri: q('cuál'), one: q('uno'), two: q('dos'), thr: q('tres'), giv: q('nadie', 2), you: q('Y', 5), les: q('lección') - 0.18, vel: q('en', 4), pun: q('porque')};
  return <Film t={t} L={L} end={END} tail={['Haz que', 'te', 'compartan']}>
    <Sc t={t} a={0} b={b.rec} out="up">{() => <Hook t={t} />}</Sc><Sc t={t} a={b.rec} b={b.tri} k="up" out="left">{() => <Record t={t} />}</Sc><Sc t={t} a={b.tri} b={b.one} k="left">{() => <Trick t={t} />}</Sc>
    <Sc t={t} a={b.one} b={b.two} k="fade" out="up">{() => <One t={t} />}</Sc><Sc t={t} a={b.two} b={b.thr} k="fade" out="up">{() => <Two t={t} />}</Sc><Sc t={t} a={b.thr} b={b.giv} k="fade" out="left">{() => <Three t={t} />}</Sc>
    <Sc t={t} a={b.giv} b={b.you} k="left" out="up">{() => <Give t={t} />}</Sc><Sc t={t} a={b.you} b={b.les} k="up">{() => <Yours t={t} />}</Sc><Sc t={t} a={b.les} b={b.vel} k="up" out="up">{() => <Les t={t} />}</Sc><Sc t={t} a={b.vel} b={b.pun} k="up">{() => <Vel t={t} />}</Sc><Sc t={t} a={b.pun} b={END + 0.3}>{() => <Punch t={t} />}</Sc>
  </Film>; };

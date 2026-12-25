import React from 'react';
import {useCurrentFrame} from 'remotion';
import L0 from './data/plastilina.json';
import {At, back, blob, C, Calendar, Check, cl, Confetti, eio, eo, FPS, lerp, Person, Pill, pop, pr, Rays, rnd, shake, Snow, soft, Sticker, T, wob, X, Burst} from './art';
import {Box, Card, cues, Cursor, Dust, Film, Heart, Hearts, IcAds, IcSocial, IcWeb, Lesson, LEO, Lines, LUIS, miles, MIA, roll, SARA, ANA, Sc, Skyline, Star, Studio, Tag, TEO} from './kit';
const L = L0 as Lines, q = cues(L);
export const DUR = (s: number) => s;
const END = q('alguien') + 0.95; export const LEN = END + 3.6;
const COL = ['#ff5c8a', '#ffd84d', '#3d63ff', '#22c55e', '#a07bff', '#ff9a3d'];

// ---- masa y botes (sin marca) ----
const Dough: React.FC<{r?: number; c?: string; seed?: number}> = ({r = 80, c = '#e9dcc6', seed = 3}) => <g><path d={blob(seed, r, r * 0.8, 14, 0.07)} fill={c} /><path d={blob(seed, r, r * 0.8, 14, 0.07)} fill="#000" opacity={0.12} transform="translate(0 6) scale(.98 .96)" clipPath="inset(55% 0 0 0)" /><path d={`M${-r * 0.55} ${-r * 0.3}Q${-r * 0.25} ${-r * 0.62} ${r * 0.18} ${-r * 0.56}`} stroke="#fff" strokeWidth={r * 0.12} strokeLinecap="round" fill="none" opacity={0.6} /></g>;
const Can: React.FC<{c: string; label?: string; open?: number; old?: boolean}> = ({c, label, open = 0, old}) => <g><ellipse cy={104} rx={104} ry={18} fill="url(#shadow)" />{open > 0 && <At y={-84 - open * 24}><Dough r={78} c={c} seed={5} /></At>}
  <path d="M-84 -78H84V84Q0 116 -84 84Z" fill={old ? '#d9cfb6' : '#fff'} /><path d="M-84 -44H84V54Q0 84 -84 54Z" fill={old ? '#8d7a55' : c} />{open < 0.1 && <g><path d="M-94 -96H94V-62Q0 -36 -94 -62Z" fill={old ? '#6e5d3d' : c} /><ellipse cy={-96} rx={94} ry={20} fill={old ? '#857149' : c} /><ellipse cy={-98} rx={78} ry={14} fill="#fff" opacity={0.25} /></g>}
  {label ? <T y={18} size={label.length > 8 ? 21 : 34} fill="#fff" ls={-0.01}>{label}</T> : <g transform="translate(0 6)"><Star r={24} c="#fff" /></g>}</g>;
const Shape: React.FC<{k: number; c: string; r?: number}> = ({k, c, r = 60}) => k % 4 === 0 ? <Star r={r} c={c} /> : k % 4 === 1 ? <Heart s={r / 38} c={c} /> : k % 4 === 2 ? <g><path d={`M0 ${-r}L${r * 0.55} ${-r * 0.2}H${r * 0.3}L${r * 0.8} ${r * 0.5}H${-r * 0.8}L${-r * 0.3} ${-r * 0.2}H${-r * 0.55}Z`} fill={c} stroke={c} strokeWidth={12} strokeLinejoin="round" /><rect x={-r * 0.14} y={r * 0.5} width={r * 0.28} height={r * 0.34} rx={5} fill="#8a5a3b" /></g> : <g><circle r={r * 0.82} fill={c} /><circle cx={-r * 0.28} cy={-r * 0.12} r={r * 0.1} fill="#14162e" /><circle cx={r * 0.28} cy={-r * 0.12} r={r * 0.1} fill="#14162e" /><path d={`M${-r * 0.32} ${r * 0.2}Q0 ${r * 0.52} ${r * 0.32} ${r * 0.2}`} stroke="#14162e" strokeWidth={r * 0.11} fill="none" strokeLinecap="round" /></g>;

// ---- pared con papel tapiz; clean = trazos ya limpios ----
const Paper: React.FC<{w: number; h: number; dirt: number; id: string; clean?: string; cw?: number}> = ({w, h, dirt, id, clean, cw = 170}) => <g>
  <clipPath id={id}><rect width={w} height={h} rx={44} /></clipPath><g clipPath={`url(#${id})`}><rect width={w} height={h} fill="#f3d9b8" />
    {Array.from({length: Math.ceil(w / 118)}, (_, i) => <rect key={i} x={i * 118} width={59} height={h} fill="#f8e6cd" />)}
    {Array.from({length: 40}, (_, i) => { const x = (i % 8) * 118 + 58, y = Math.floor(i / 8) * 190 + (i % 2) * 95 + 60; return y < h + 40 ? <g key={i} transform={`translate(${x} ${y})`}>{[0, 72, 144, 216, 288].map((a) => <ellipse key={a} cy={-17} rx={10} ry={16} transform={`rotate(${a})`} fill="#e2738c" />)}<circle r={9} fill="#ffd84d" /><path d="M0 26Q-2 46 -14 56M0 40Q8 44 14 36" stroke="#5a9a68" strokeWidth={6} fill="none" strokeLinecap="round" /></g> : null; })}
    <mask id={`${id}m`}><rect width={w} height={h} fill="#fff" />{clean && <path d={clean} stroke="#000" strokeWidth={cw} strokeLinecap="round" strokeLinejoin="round" fill="none" />}</mask>
    <g mask={`url(#${id}m)`} opacity={dirt}><rect width={w} height={h} fill="#231c25" opacity={0.7} />{Array.from({length: 16}, (_, i) => <path key={i} d={blob(i + 4, 90 + rnd(i, 1) * 110, 60 + rnd(i, 2) * 90, 12, 0.2)} transform={`translate(${rnd(i, 3) * w} ${rnd(i, 4) * h})`} fill="#120d16" opacity={0.34} />)}</g>
  </g><rect width={w} height={h} rx={44} fill="none" stroke="#3346c9" strokeWidth={6} /></g>;
const zig = (p: number, w: number, y0: number, dy: number, n: number) => { const pts: [number, number][] = []; for (let i = 0; i <= n; i++) pts.push([i % 2 ? w - 90 : 90, y0 + i * dy]); const f = p * n, k = Math.min(n - 1, Math.floor(f)), u = f - k; const end: [number, number] = [lerp(pts[k][0], pts[k + 1][0], u), lerp(pts[k][1], pts[k + 1][1], u)]; return {d: 'M' + [...pts.slice(0, k + 1), end].map((x) => x.map((v) => v.toFixed(1)).join(' ')).join('L'), end}; };
const Hand: React.FC<{c: string}> = ({c}) => <g><Dough r={92} c={c} /><path d="M20 56Q70 20 96 50L190 190" stroke="#2f52ff" strokeWidth={92} strokeLinecap="round" fill="none" /><path d="M-66 -6Q-66 -56 -34 -52Q-10 -76 14 -54Q44 -66 60 -34Q104 -10 92 50Q60 92 10 66Q-60 60 -66 -6Z" fill="#ffd2ae" /><path d="M-30 -46Q-34 -10 -22 12M14 -48Q8 -12 18 12M58 -30Q46 0 54 22" stroke="#e8a982" strokeWidth={6} fill="none" strokeLinecap="round" /></g>;
const Spark: React.FC<{t: number; s: number; n?: number; w: number; h: number}> = ({t, s, n = 9, w, h}) => <g>{Array.from({length: n}, (_, i) => { const p = pr(t, s + i * 0.07, 0.7); return p > 0 && p < 1 ? <path key={i} d="M0 -34Q4 -4 34 0Q4 4 0 34Q-4 4 -34 0Q-4 -4 0 -34Z" fill="#fff" transform={`translate(${rnd(i, 8) * w} ${rnd(i, 9) * h}) scale(${Math.sin(p * 3.14) * 1.1}) rotate(${p * 60})`} /> : null; })}</g>;

// 1. Gancho: juguete que no era juguete -> limpiar paredes
const Hook: React.FC<{t: number}> = ({t}) => { const no = q('no'), lim = q('limpiar'), w = eio(pr(t, q('era', 2) - 0.1, 0.4)), z = zig(eio(pr(t, lim - 0.15, 1.0)), 920, 170, 210, 3);
  return <g><At x={80} y={450} o={w}><Paper w={920} h={980} dirt={1} id="hk" clean={w > 0.5 ? z.d : undefined} cw={210} /><Spark t={t} s={lim + 0.35} w={920} h={820} /></At>
    <g opacity={1 - w}><At x={540} y={1010}><Rays t={t} r={800} o={0.2} /><circle r={460} fill="url(#glowY)" opacity={0.8} /></At>
      {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => { const a = -Math.PI * (0.06 + 0.125 * i), R = 370 + (i % 2) * 40; return <At key={i} x={540 + Math.cos(a) * R} y={1060 + Math.sin(a) * R * 1.02 + wob(t, 0.6, 12, i)} s={pop(t, 0.1 + i * 0.07) * 1.05} r={wob(t, 0.4, 10, i)}><Shape k={i} c={COL[i % 6]} r={62} /></At>; })}
      <At x={540} y={1180 + shake(t, no, 8)} s={2.15 * (0.8 + 0.2 * pop(t, 0))} r={wob(t, 0.5, 1.5)}><Can c="#ff5c8a" open={1} /></At>
      <At x={540} y={1452} s={1 - pr(t, no + 0.1, 0.15)}><Pill text="¿Un juguete?" size={50} bg="#fff" /></At><At x={540} y={1130} s={2.1}><X p={pr(t, no, 0.45)} r={62} /></At></g>
    {w > 0.1 && <At x={80 + z.end[0]} y={450 + z.end[1]} s={1.25 * w}><Hand c="#e9dcc6" /></At>}
    <At x={540} y={1452} s={pop(t, q('paredes') - 0.1, {damping: 8})} r={-3}><Sticker text="Limpiador de paredes" size={62} w={800} /></At>
  </g>; };

// 2. Carbón y hollín
const Coal: React.FC<{t: number}> = ({t}) => { const c = q('carbón'), h = q('hollín'), d = eio(pr(t, h - 0.1, 1.6));
  return <g><At x={80} y={450}><Paper w={920} h={860} dirt={d} id="co" /></At><rect x={50} y={1300} width={980} height={150} rx={20} fill="#5b3a26" />{[0, 1, 2, 3].map((i) => <rect key={i} x={50 + i * 245} y={1300} width={6} height={150} fill="#3d2517" />)}
    {/* cuadro y lámpara */}<At x={270} y={690}><rect x={-100} y={-120} width={200} height={240} rx={14} fill="#b9782f" /><rect x={-78} y={-98} width={156} height={196} fill="#9fd4ff" /><path d="M-78 60L-20 -20L24 30L52 0L78 40V98H-78Z" fill="#4f9d62" /><circle cx={36} cy={-52} r={18} fill={C.yel} /><rect x={-100} y={-120} width={200} height={240} rx={14} fill="#120d16" opacity={d * 0.45} /></At>
    {/* estufa de carbón */}<At x={640} y={1300} s={1.1 * (0.9 + 0.1 * pop(t, q('casas')))}><rect x={-40} y={-762} width={80} height={402} fill="#30343f" /><path d="M-150 -340Q-150 -390 0 -390Q150 -390 150 -340V-20H-150Z" fill="#30343f" /><rect x={-170} y={-352} width={340} height={26} rx={12} fill="#555b6b" /><path d="M-130 -20l-20 40M130 -20l20 40" stroke="#30343f" strokeWidth={24} strokeLinecap="round" /><rect x={-100} y={-260} width={200} height={170} rx={24} fill="#140a08" />
      <circle cy={-170} r={210} fill="url(#glowY)" opacity={0.7 + wob(t, 2.3, 0.18)} />{[-50, 0, 48].map((x, i) => <path key={i} d={`M${x} -196Q${x + 26 + wob(t, 3, 9, i)} -150 ${x} -104Q${x - 28 + wob(t, 3, 9, i)} -146 ${x} -196Z`} fill={i === 1 ? '#ffd84d' : '#ff8a3d'} />)}{[-66, -22, 24, 66].map((x, i) => <path key={i} d={blob(i + 60, 30, 20, 8, 0.2)} transform={`translate(${x} -100)`} fill="#221a1c" />)}</At>
    {/* humo */}{Array.from({length: 14}, (_, i) => { const p = (t * 0.32 + i / 14) % 1; return <circle key={i} cx={640 + wob(t, 0.3, 60, i) * (0.4 + p) + (rnd(i, 4) - 0.5) * 620 * p} cy={800 - p * 250 + (rnd(i, 5)) * 120} r={50 + p * 90} fill="#241d27" opacity={(1 - p) * 0.55 * pr(t, h - 0.5, 0.8)} />; })}
    <At x={270} y={1452} s={pop(t, c)}><Pill text="Carbón" size={48} bg="#fff" /></At><At x={690} y={1452} s={pop(t, h + 0.05)} r={-3}><Sticker text="Hollín en la pared" size={46} w={500} bg={C.pink} fg="#fff" /></At>
  </g>; };

// 3. Pasabas la masa
const Wipe: React.FC<{t: number}> = ({t}) => { const a = q('pasabas'), b = q('limpia'), z = zig(eio(pr(t, a + 0.1, b - a + 0.1)), 920, 150, 190, 4);
  return <g><At x={80} y={450}><Paper w={920} h={980} dirt={1} id="wi" clean={z.d} cw={230} /><Spark t={t} s={b - 0.1} n={14} w={920} h={900} /></At><At x={80 + z.end[0]} y={450 + z.end[1]} s={1.35} r={wob(t, 2.2, 5)}><Hand c={t > a + 1.2 ? '#cbbda6' : '#e9dcc6'} /></At>
    <At x={540} y={1470} s={pop(t, b, {damping: 8})} r={-4}><Sticker text="¡Limpia!" size={86} w={500} bg={C.green} fg="#fff" /></At></g>; };

// 4. Llega el gas y caen las ventas
const Gas: React.FC<{t: number}> = ({t}) => { const g = q('gas'), m = q('menos'), d = q('desplomaron'), f = eio(pr(t, d - 0.1, 0.9)), P: [number, number][] = [[0, 90], [130, 60], [260, 80], [390, 30], [520, 70], [600, 330], [700, 470]];
  const path = P.map((p, i) => `${i ? 'L' : 'M'}${p[0]} ${p[1]}`).join(''), gr = pr(t, m - 0.15, 0.35);
  return <g>{gr < 1 && <g opacity={1 - gr}><circle cx={540} cy={960} r={600} fill="url(#glowB)" />
      <At x={540 + eio(pr(t, g - 0.45, 0.45)) * -700} y={1340} s={1.35} r={eio(pr(t, g - 0.45, 0.45)) * -18}><rect x={-34} y={-640} width={68} height={280} fill="#30343f" /><path d="M-150 -340Q-150 -390 0 -390Q150 -390 150 -340V-20H-150Z" fill="#30343f" /><rect x={-170} y={-352} width={340} height={26} rx={12} fill="#555b6b" /><rect x={-100} y={-260} width={200} height={170} rx={24} fill="#140a08" /><path d="M0 -210Q30 -150 0 -100Q-30 -150 0 -210Z" fill="#ff8a3d" opacity={1 - pr(t, g - 0.7, 0.2)} /></At>
      <At x={540} y={1010} s={1.25 * pop(t, g - 0.25)}><rect x={-240} y={-230} width={480} height={420} rx={40} fill="#fff" /><rect x={-240} y={-230} width={480} height={90} rx={40} fill="#dfe5ff" />{[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={-206 + i * 72} y={-110} width={50} height={190} rx={24} fill="#c9d4ff" />)}<rect x={-200} y={104} width={400} height={56} rx={26} fill="#14162e" />{[-140, -70, 0, 70, 140].map((x, i) => <path key={i} d={`M${x} ${96 + wob(t, 4, 4, i)}Q${x + 18} 126 ${x} 150Q${x - 18} 126 ${x} ${96 + wob(t, 4, 4, i)}Z`} fill="#4fb4ff" />)}</At>
      <At x={540} y={1400} s={pop(t, g)}><Pill text="Gas: casi sin hollín" size={46} bg="#fff" /></At></g>}
    {gr > 0 && <g opacity={gr}><At x={540} y={940}><Card w={900} h={820} fill="#131a4a" stroke="#3a47a8" /></At><T x={140} y={620} size={44} a="start" fill="#c9d2ff" w={700}>Ventas del limpiador</T>{[700, 830, 960, 1090, 1220].map((y) => <path key={y} d={`M140 ${y}H940`} stroke="#2b3470" strokeWidth={3} />)}
      <g transform="translate(170 710)"><path d={path} stroke={f > 0.6 ? C.pink : C.green} strokeWidth={20} fill="none" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - lerp(0.42, 1, f)} />{f > 0.98 && <path d="M660 400L706 476L620 470" stroke={C.pink} strokeWidth={20} fill="none" strokeLinecap="round" strokeLinejoin="round" />}</g>
      <At x={300} y={1290 + shake(t, d + 0.7, 10)} s={0.92 * pop(t, m)}><Can c="#8d7a55" old label="LIMPIADOR" /></At><At x={500} y={1300} s={0.8 * pop(t, m + 0.12)} r={f * 84}><Can c="#8d7a55" old label="LIMPIADOR" /></At>
      <At x={540} y={1470} s={pop(t, q('ventas') - 0.05, {damping: 8})} r={-3}><Sticker text="Ventas en picada" size={62} w={670} bg={C.pink} fg="#fff" /></At></g>}
  </g>; };

// 5. La maestra
const Teacher: React.FC<{t: number}> = ({t}) => { const m = q('maestra'), al = q('alumnos'), ad = q('adornos'), so = q('soltaban'), give = eio(pr(t, q('dio'), 0.5));
  return <g><rect x={60} y={450} width={960} height={860} rx={44} fill="#1c2670" /><At x={800} y={620}><rect x={-130} y={-110} width={260} height={230} rx={20} fill="#0d1450" stroke="#7f97ff" strokeWidth={12} /><clipPath id="ven"><rect x={-124} y={-104} width={248} height={218} rx={14} /></clipPath><g clipPath="url(#ven)"><circle cx={60} cy={-40} r={26} fill="#fff6d2" /><At x={-130} y={-110}><Snow t={t} w={260} h={230} n={24} /></At></g><path d="M0 -110V120M-130 4H130" stroke="#7f97ff" strokeWidth={10} /></At><At x={350} y={640} s={soft(t, m - 0.4)}><rect x={-240} y={-140} width={480} height={280} rx={18} fill="#1f6b48" stroke="#b9782f" strokeWidth={16} /><T y={-30} size={52} w={600} fill="#eafff2">Hoy: adornos</T><g opacity={pr(t, ad - 0.2, 0.3)}>{[0, 2, 1].map((k, i) => <At key={i} x={-130 + i * 130} y={64} s={0.62}><Shape k={k} c="#eafff2" r={50} /></At>)}</g></At>
    <At x={790} y={1330} sx={-1.06 * (0.9 + 0.1 * pop(t, m))} sy={1.06 * (0.9 + 0.1 * pop(t, m))}><Person t={t} look={SARA} mood={1} look2={10} hold={give * (1 - pr(t, al + 0.3, 0.3))}><path d="M-46 -330H46V-160Q0 -146 -46 -160Z" fill="#fff" opacity={0.92} /><Heart s={0.01} /></Person><g transform="translate(10 -482)" stroke="#14162e" strokeWidth={6} fill="none"><circle cx={-26} cy={4} r={22} /><circle cx={30} cy={4} r={22} /></g></At>
    {give > 0 && t < al + 0.25 && <At x={lerp(640, 480, give)} y={lerp(980, 1130, give)} s={0.9}><Can c="#8d7a55" old label="LIMPIADOR" /></At>}
    <rect x={40} y={1290} width={1000} height={44} rx={20} fill="#e6a35a" /><rect x={90} y={1330} width={34} height={130} fill="#b9782f" /><rect x={956} y={1330} width={34} height={130} fill="#b9782f" />
    <clipPath id="desk"><rect x={0} y={700} width={1080} height={594} /></clipPath><g clipPath="url(#desk)">{([[190, TEO, 0], [410, MIA, 0.12]] as [number, typeof TEO, number][]).map(([x, k, d], i) => <At key={i} x={x} y={1486 + (1 - eo(pr(t, al - 0.25 + d, 0.4))) * 420 - (t > so ? Math.abs(Math.sin((t - so) * 9 + i)) * 22 : 0)} s={0.82}><Person t={t + i * 2} look={k} mood={1} look2={8} wave={t > so ? 1 : 0} /></At>)}</g>
    {[0, 1, 2, 3, 4].map((i) => <At key={i} x={150 + i * 122} y={1254 - Math.abs(wob(t, 1.1, t > so ? 22 : 0, i))} s={0.74 * pop(t, ad + i * 0.11)} r={wob(t, 0.8, 7, i)}><Shape k={i} c={COL[i]} r={50} /></At>)}
    <At x={300} y={1060}><Hearts t={t} s={so} n={8} w={420} h={300} /></At>
    <At x={540} y={1462} s={pop(t, so - 0.1, {damping: 8})} r={-3}><Sticker text="¡No la soltaban!" size={66} w={660} /></At>
  </g>; };

// 6. 1956: otro nombre, otro cliente
const Rename: React.FC<{t: number}> = ({t}) => { const y = q('1956'), n = q('nombre'), pd = q('Play-Doh'), o = q('misma') - 0.25, fl = pr(t, pd - 0.22, 0.4), split = eio(pr(t, o, 0.4)), sx = Math.abs(Math.cos(fl * Math.PI)), cl2 = q('cliente');
  return <g><circle cx={540} cy={980} r={620} fill="url(#glowB)" /><At x={540} y={640} s={pop(t, y) * (1 - split)}><T size={240} fill={C.yel} ls={-0.05} y={40}>{roll(t, y, 1956, 0.6, 1890)}</T></At>
    <g opacity={1 - split}><At x={540} y={1120} o={pr(t, pd, 0.2)}><Rays t={t} r={640} o={0.24} /></At><At x={540} y={1130} s={2.7 * (0.85 + 0.15 * pop(t, y + 0.1))}><At sx={Math.max(0.03, sx)} sy={1}><Can c={C.pink} old={fl < 0.5} label={fl < 0.5 ? 'LIMPIADOR' : 'Play-Doh'} /></At></At><At x={540} y={1130}><Burst t={t} s={pd} r={360} n={18} /><Confetti t={t} s={pd} sp={900} n={40} /></At>
      <At x={540} y={1470} s={pop(t, n) * (1 - pr(t, pd - 0.1, 0.15))}><Pill text="Nuevo nombre…" size={48} bg="#fff" /></At></g>
    {split > 0 && <g opacity={split}><At x={lerp(540, 290, eio(pr(t, cl2 - 0.5, 0.4)))} y={960} r={-2} s={lerp(1.12, 1, eio(pr(t, cl2 - 0.5, 0.4))) * (0.9 + 0.1 * pop(t, o))}><Card w={420} h={820} fill="#1b2358" stroke="#59629c" /><At y={-190}><g transform="translate(-150 -150)"><Paper w={300} h={300} dirt={0.9} id="rn" /></g></At><T y={36} size={38} fill="#aab4e6" w={700}>Antes</T><At y={210} s={1.15}><Can c="#8d7a55" old label="LIMPIADOR" /></At></At>
      <At x={790} y={960} r={2} s={pop(t, cl2 - 0.15)}><Card w={420} h={820} fill="#fff" stroke={C.yel} /><clipPath id="kid"><rect x={-196} y={-396} width={392} height={350} rx={30} /></clipPath><rect x={-196} y={-396} width={392} height={350} rx={30} fill="#cfe0ff" /><g clipPath="url(#kid)"><At y={180} s={0.86}><Person t={t} look={TEO} mood={1} look2={0} wave={1} /></At></g><T y={36} size={38} fill={C.blue} w={700}>Después</T><At y={210} s={1.15}><Can c={C.pink} label="Play-Doh" /></At></At>
      <At x={540} y={960} s={pop(t, cl2)}><circle r={52} fill={C.yel} /><path d="M-22 0H20M4 -18L22 0L4 18" stroke="#14162e" strokeWidth={11} fill="none" strokeLinecap="round" strokeLinejoin="round" /></At>
      <At x={540} y={1470} s={pop(t, cl2 + 0.1, {damping: 8})} r={-3}><Sticker text="Misma masa, otro cliente" size={52} w={800} /></At></g>}
  </g>; };

// 7. El programa infantil y el 2 %
const Tv: React.FC<{t: number}> = ({t}) => { const an = q('anuncios'), pg = q('programa'), p2 = q('2%'), inf = q('influencer'), a = eio(pr(t, pg - 0.35, 0.4)), live = pop(t, inf);
  return <g><circle cx={540} cy={960} r={640} fill="url(#glowB)" />
    <g opacity={1 - a}><At x={540} y={1000} s={1.35 * pop(t, q('tenían') - 0.2)} r={shake(t, an, 5)}><path d="M-170 -90H150Q180 -90 180 -60V90Q180 120 150 120H-150Q-180 120 -180 90V-80Z" fill="#8a5a3b" /><path d="M-170 -90L110 -170Q140 -176 146 -146L156 -90Z" fill="#a8734e" /><rect x={90} y={-20} width={110} height={76} rx={22} fill="#6e4429" /><circle cx={124} cy={18} r={14} fill={C.yel} /></At>{[0, 1, 2].map((i) => <path key={i} d="M0 0q14 -12 26 0q12 -12 26 0" stroke="#aab4e6" strokeWidth={6} fill="none" strokeLinecap="round" transform={`translate(${500 + wob(t, 0.8, 70, i * 2)} ${760 - i * 60 + wob(t, 0.6, 20, i)})`} />)}<At x={540} y={1330} s={pop(t, an)}><Pill text="Presupuesto: $0" size={52} bg="#fff" /></At></g>
    {a > 0 && <At x={540} y={930} s={lerp(0.8, 1.06, a)} o={a}><path d="M-40 -330L-160 -450M40 -330L170 -460" stroke="#c9d2ee" strokeWidth={12} strokeLinecap="round" /><circle cx={-160} cy={-450} r={15} fill={C.yel} /><circle cx={170} cy={-460} r={15} fill={C.yel} /><rect x={-440} y={-340} width={880} height={690} rx={74} fill="#8a5a3b" stroke="#5e3a22" strokeWidth={10} /><rect x={-396} y={-296} width={640} height={600} rx={66} fill="#ffb84d" />
      <clipPath id="tv"><rect x={-396} y={-296} width={640} height={600} rx={66} /></clipPath><g clipPath="url(#tv)"><At x={-76} y={40}><Rays t={t} r={560} o={0.35} c="#fff" /></At><At x={-190} y={440} s={1.02}><Person t={t} look={{...LUIS, coat: '#c92a4b', coat2: '#9b1c38', hair: '#e7e0d2'}} mood={1} look2={14} hold={1} /></At><At x={76} y={86 + wob(t, 0.8, 8)} s={1.15 * pop(t, pg + 0.2)}><Can c={C.pink} open={1} label="Play-Doh" /></At><rect x={-396} y={210} width={640} height={94} fill="#1c2670" /><T x={-76} y={272} size={42} w={700}>La hora de los niños</T>
        {live > 0 && <g><At x={-300} y={-236} s={live}><rect x={-76} y={-30} width={152} height={60} rx={16} fill="#ff2e4d" /><T y={13} size={32} w={700}>EN VIVO</T></At><At x={150} y={180}><Hearts t={t} s={inf + 0.1} n={10} w={120} h={380} /></At></g>}</g>
      <circle cx={344} cy={-170} r={48} fill="#f3e4cf" /><path d="M344 -170V-210" stroke="#5e3a22" strokeWidth={11} strokeLinecap="round" /><circle cx={344} cy={-40} r={36} fill="#f3e4cf" />{[60, 98, 136, 174].map((y) => <rect key={y} x={300} y={y} width={88} height={13} rx={6} fill="#5e3a22" />)}<path d="M-300 350l-46 90M300 350l46 90" stroke="#5e3a22" strokeWidth={34} strokeLinecap="round" /></At>}
    <At x={800} y={600} s={pop(t, p2, {damping: 8}) * (1 - pr(t, inf - 0.1, 0.15))} r={8}><circle r={128} fill={C.yel} /><T y={20} size={96} fill="#14162e">2%</T><T y={62} size={29} fill="#14162e" w={700}>de las ventas</T></At>
    <At x={540} y={1470} s={pop(t, inf + 0.05, {damping: 8})} r={-3}><Sticker text="Influencer de los 50" size={62} w={740} /></At>
  </g>; };

// 8. 3 mil millones
const Billions: React.FC<{t: number}> = ({t}) => { const s = q('3'), n = pr(t, s - 0.25, 1.1);
  return <g>{Array.from({length: 42}, (_, i) => { const c = i % 6, r = Math.floor(i / 6), p = pop(t, q('van') - 0.2 + r * 0.17 + c * 0.03, {damping: 13}); return <At key={i} x={130 + c * 164} y={1440 - r * 150} s={0.72 * p}><Can c={COL[(i * 5 + r) % 6]} /></At>; })}
    <rect x={0} y={380} width={1080} height={560} fill="url(#fadeTop)" /><defs><linearGradient id="fadeTop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#0c1140" stopOpacity="0" /><stop offset=".22" stopColor="#0c1140" stopOpacity=".94" /><stop offset=".62" stopColor="#0c1140" stopOpacity=".9" /><stop offset="1" stopColor="#0c1140" stopOpacity="0" /></linearGradient></defs>
    <At x={540} y={620} s={pop(t, s - 0.1)}><T size={112} fill={C.yel} ls={-0.05}>+{miles(Math.round(eo(n) * 3000) * 1000000)}</T><T y={74} size={46}>botes vendidos</T></At><At x={540} y={1510} s={soft(t, s + 0.4)}><Tag text="Fuente: Smithsonian Magazine" /></At></g>; };

// 9. La lección
const Les: React.FC<{t: number}> = ({t}) => { const p = q('producto'), mal = q('mal'), e = q('equivocada'), pe = q('persona'), up = eio(pr(t, q('mostrando') - 0.35, 0.45)), mv = eio(pr(t, e + 0.12, 0.38)), ok = t > e + 0.35;
  return <g><Lesson t={t} s={q('lección') - 0.1} /><circle cx={540} cy={960} r={560} fill="url(#glowB)" />
    <At x={540} y={lerp(1000, 820, up) + wob(t, 0.45, 8)} s={lerp(1.85, 1.15, up) * pop(t, q('lección') + 0.2)}>{ok && <Rays t={t} r={330} o={0.24} n={12} />}<Box /><At x={112} y={-96} s={1.2}><Check p={pr(t, mal, 0.4)} r={34} /></At></At>
    <T x={540} y={lerp(1330, 1040, up)} size={lerp(66, 46, up)} o={pr(t, p, 0.2)}>Tu producto</T>
    <clipPath id="lz"><rect x={0} y={1040} width={1080} height={440} /></clipPath><g clipPath="url(#lz)">
      <At x={300 - mv * 60} y={1700 + (1 - eo(pr(t, q('mostrando') - 0.1, 0.4))) * 440} s={0.95 - mv * 0.12} o={1 - mv * 0.55}><Person t={t} look={{...LUIS, coat: '#5a6289', coat2: '#454c70'}} mood={-1} look2={-14} /></At>
      <At x={790 - mv * 60} y={1700 + (1 - mv) * 460} s={1.02}><Person t={t + 1} look={ANA} mood={1} look2={-12} wave={ok ? 1 : 0} /></At></g>
    <rect x={60} y={1476} width={960} height={10} rx={5} fill="#5b6cf0" opacity={up} /><At x={420} y={1130} s={pop(t, pe, {damping: 8}) * (1 - mv)}><X p={pr(t, pe, 0.4)} r={46} /></At>
    <At x={730} y={1080}><Hearts t={t} s={e + 0.4} n={6} h={260} /></At></g>; };

// 10. Velcore
const Vel: React.FC<{t: number}> = ({t}) => { const s = q('encontramos'), c = q('cliente', 2), P = [LUIS, SARA, ANA, LEO, TEO], k = 2, x = (i: number) => 178 + i * 181, cp = eio(pr(t, s, c - s + 0.05)), hit = pop(t, c + 0.05);
  return <Studio t={t} title="Tu cliente ideal" rows={[['Página web', 'Tu producto, bien explicado', q('página'), C.blue2, IcWeb], ['Redes sociales', 'Contenido para esa persona', q('redes'), C.pink, IcSocial], ['Anuncios', 'Solo a quien le interesa', q('anuncios', 2), C.yel, IcAds]]}>
    {P.map((l, i) => { const on = i === k && hit > 0.2; return <At key={i} x={x(i)} y={830} s={soft(t, s - 0.6 + i * 0.07) * (on ? 1 + 0.16 * cl(hit) : 1)} o={hit > 0.2 && !on ? 0.42 : 1}><circle r={84} fill={on ? '#fff4cc' : '#232b63'} stroke={on ? C.yel : '#3a47a8'} strokeWidth={8} /><clipPath id={`av${i}`}><circle r={80} /></clipPath><g clipPath={`url(#av${i})`}><At y={330} s={0.68}><Person t={t + i} look={l} mood={on ? 1 : 0} look2={0} /></At></g></At>; })}
    <At x={x(k)} y={972} s={hit}><Pill text="¡Aquí está!" size={34} /></At><g opacity={1 - pr(t, c + 0.6, 0.2)}><Cursor x={lerp(980, x(k) + 30, cp)} y={lerp(1010, 850, cp)} p={pr(t, c, 0.4)} /></g>
  </Studio>; };

// 11. Remate: de "sin vender" a regalo de Reyes
const Gift: React.FC<{t: number}> = ({t}) => { const v = q('vende'), g = q('regalo'), r = q('Reyes'), on = t > g, p = pop(t, g, {damping: 9});
  return <g><circle cx={540} cy={1000} r={640} fill="url(#glowB)" />{on && <At x={540} y={1050}><Rays t={t} r={780} o={0.26} /><circle r={470} fill="url(#glowY)" /></At>}
    {!on ? <At x={540} y={1100} s={2.1} r={shake(t, v, 3)}><g opacity={0.75}><Box /><path d="M0 -120L120 -62V74L0 136L-120 74V-62Z" fill="#3b3f63" opacity={0.6} /></g>{[0, 1, 2].map((i) => <path key={i} d="M-130 -70Q-80 -30 -120 40M-150 -20Q-110 -20 -70 -90M-140 20Q-110 -10 -100 -80" stroke="#dfe5ff" strokeWidth={2.5} fill="none" opacity={0.5} />)}</At>
      : <At x={540} y={1130} s={lerp(1.6, 1, cl(p))}><rect x={-250} y={-150} width={500} height={390} rx={26} fill={C.pink} /><rect x={-280} y={-220} width={560} height={110} rx={24} fill="#ff7da2" /><rect x={-42} y={-220} width={84} height={460} fill={C.yel} /><path d="M0 -220C-170 -390 -260 -240 0 -220C260 -240 170 -390 0 -220Z" fill="url(#yelg)" stroke="#d89a00" strokeWidth={6} />
        <At y={-370 - (1 - cl(pop(t, r))) * 160} s={1.35 * pop(t, r)}><path d="M-110 50L-130 -50L-60 0L0 -80L60 0L130 -50L110 50Z" fill="url(#yelg)" stroke="#d89a00" strokeWidth={6} strokeLinejoin="round" />{[-130, 0, 130].map((x, i) => <circle key={i} cx={x} cy={i === 1 ? -88 : -58} r={15} fill={[C.pink, C.blue2, C.green][i]} />)}</At></At>}
    <At x={540} y={1100}><Burst t={t} s={g} r={400} n={20} /><Confetti t={t} s={g} sp={1050} n={54} /></At>
    <At x={540} y={1440} s={pop(t, v) * (on ? 0 : 1)}><Pill text="Sin vender" size={52} bg="#fff" /></At><At x={540} y={1470} s={pop(t, r + 0.05, {damping: 8})} r={-3}><Sticker text="¡Regalo de Reyes!" size={68} w={740} /></At></g>; };

export const Plastilina: React.FC = () => { const t = useCurrentFrame() / FPS; const b = {coal: q('antes'), wipe: q('pasabas'), gas: q('pero'), tea: q('hasta'), ren: q('en', 1), tv: q('como'), bil: q('hoy'), les: q('la', 7), vel: q('en', 3), gift: q('porque')};
  return <Film t={t} L={L} end={END} tail={['Encuentra', 'a tu', 'cliente']}>
    <Sc t={t} a={0} b={b.coal} out="up">{() => <Hook t={t} />}</Sc><Sc t={t} a={b.coal} b={b.wipe} k="up" out="fade">{() => <Coal t={t} />}</Sc><Sc t={t} a={b.wipe} b={b.gas} k="fade" out="left">{() => <Wipe t={t} />}</Sc>
    <Sc t={t} a={b.gas} b={b.tea} k="left" out="up">{() => <Gas t={t} />}</Sc><Sc t={t} a={b.tea} b={b.ren} k="up">{() => <Teacher t={t} />}</Sc><Sc t={t} a={b.ren} b={b.tv} out="left">{() => <Rename t={t} />}</Sc><Sc t={t} a={b.tv} b={b.bil} k="left" out="up">{() => <Tv t={t} />}</Sc>
    <Sc t={t} a={b.bil} b={b.les} k="up">{() => <Billions t={t} />}</Sc><Sc t={t} a={b.les} b={b.vel} k="up" out="up">{() => <Les t={t} />}</Sc><Sc t={t} a={b.vel} b={b.gift} k="up">{() => <Vel t={t} />}</Sc><Sc t={t} a={b.gift} b={END + 0.3}>{() => <Gift t={t} />}</Sc>
  </Film>; };
export const MARKS = {};

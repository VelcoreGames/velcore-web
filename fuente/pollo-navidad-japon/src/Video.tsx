import React from 'react';
import {AbsoluteFill, useCurrentFrame, staticFile, delayRender, continueRender} from 'remotion';
import japon from './japon.json';
import {Caption} from './Caption';
import {At, back, blob, Bucket, Burst, C, Calendar, Check, cl, Cloche, Confetti, Defs, eio, eo, FPS, lerp, Lights, Look, Person, Pill, pop, pr, Rays, rnd, shake, Snow, Snowflake, soft, Steam, Sticker, T, Turkey, wob, X} from './art';

export const DUR = 63.2;

const wait = delayRender('fuentes');
Promise.all([['Sora', 'Sora.ttf'], ['Roboto', 'Roboto.ttf'], ['JetBrains Mono', 'JetBrainsMono.ttf'], ['Noto JP', 'NotoJP.ttf']].map(([n, f]) => new FontFace(n, `url(${staticFile(f)})`, {weight: '100 900'}).load().then((x) => (document.fonts as unknown as Set<FontFace>).add(x)))).then(() => continueRender(wait));

// Escena con entrada y salida
type K = 'zoom' | 'left' | 'up' | 'fade';
const Sc: React.FC<{t: number; a: number; b: number; k?: K; out?: K; children: () => React.ReactNode}> = ({t, a, b, k = 'zoom', out = 'zoom', children}) => {
  const IN = 0.36, OUT = 0.24; if (t < a || t > b + OUT) return null;
  const i = a <= 0 ? 1 : eo(pr(t, a, IN)), o = eio(pr(t, b, OUT)); let x = 0, y = 0, s = 1;
  if (k === 'zoom') s *= lerp(0.86, 1, i); if (k === 'left') x += (1 - i) * 520; if (k === 'up') y += (1 - i) * 420;
  if (out === 'zoom') s *= lerp(1, 1.14, o); if (out === 'left') x -= o * 520; if (out === 'up') y -= o * 420;
  return <g opacity={i * (1 - o)} transform={`translate(${540 + x} ${960 + y}) scale(${s}) translate(-540 -960)`}>{children()}</g>;
};
const roll = (t: number, s: number, to: number, d = 0.55, from = to - 60) => Math.round(lerp(from, to, eo(pr(t, s, d))));

const CLIENTA: Look = {hair: '#7a3b1e', coat: '#e23f6d', coat2: '#b92851', scarf: '#ffd84d', hat: '#ff5c8a', style: 'bob'};
const PAPA: Look = {hair: '#1b1730', coat: '#2f52ff', coat2: '#1c38c9', scarf: '#ffd84d', style: 'short'};
const MAMA: Look = {hair: '#231a33', coat: '#19a05a', coat2: '#107a42', scarf: '#ffffff', style: 'bob'};
const NINO: Look = {hair: '#231a33', coat: '#ffb52e', coat2: '#dd8d0b', scarf: '#ff5c8a', hat: '#3d63ff', style: 'kid'};

// ---------- fondos reutilizables ----------
const Skyline: React.FC<{y: number; seed?: number; t: number; o?: number}> = ({y, seed = 1, t, o = 1}) => (
  <g opacity={o}>{Array.from({length: 15}, (_, i) => { const w = 60 + rnd(i, seed) * 54, h = 120 + rnd(i, seed + 1) * 260, x = i * 76 - 20; return <g key={i}><rect x={x} y={y - h} width={w} height={h + 40} fill={i % 2 ? '#141b52' : '#101645'} />{Array.from({length: 12}, (_, k) => { const cx = x + 12 + (k % 3) * (w - 30) / 2, cy = y - h + 18 + Math.floor(k / 3) * 34; return cy < y - 16 && rnd(i * 13 + k, seed) > 0.42 ? <rect key={k} x={cx} y={cy} width={10} height={14} rx={2} fill={C.yel} opacity={0.35 + 0.35 * Math.sin(t * 0.8 + k + i * 2) ** 2} /> : null; })}</g>; })}</g>
);
const Fuji: React.FC<{x: number; y: number; s?: number}> = ({x, y, s = 1}) => (
  <At x={x} y={y} s={s}><path d="M-360 0Q-170 -70 -70 -286Q0 -304 70 -286Q170 -70 360 0Z" fill="url(#fuji)" /><path d="M-70 -286Q0 -304 70 -286Q92 -236 120 -186L84 -204L58 -160L22 -204L-10 -154L-44 -202L-78 -164L-118 -188Q-92 -236 -70 -286Z" fill="#fff" /></At>
);
const Tag: React.FC<{text: string; w?: number}> = ({text, w}) => <Pill text={text} size={30} bg="rgba(20,26,68,.92)" fg={C.blue3} stroke="#33409a" font="JetBrains Mono" ls={0.02} w={w} />;

// ---------- 1. Gancho ----------
const Hook: React.FC<{t: number}> = ({t}) => {
  const lift = eo(pr(t, 2.42, 0.5)), b = pop(t, 2.55, {damping: 9}), z = 0.97 + t * 0.01 + 0.03 * eo(pr(t, 2.5, 0.4));
  return <g transform={`translate(540 1000) scale(${z}) translate(-540 -950)`}>
    <clipPath id="win"><rect x={80} y={430} width={920} height={1010} rx={54} /></clipPath>
    <rect x={72} y={422} width={936} height={1026} rx={60} fill="#0a0e30" stroke="#3346c9" strokeWidth={4} />
    <g clipPath="url(#win)">
      <rect x={80} y={430} width={920} height={1010} fill="url(#night)" />
      <circle cx={820} cy={590} r={54} fill="#fff6d2" /><circle cx={820} cy={590} r={120} fill="#fff6d2" opacity={0.12} />
      <Fuji x={420} y={1030} s={1.5} /><At x={80} y={340} s={0.72}><Skyline y={1060} t={t} seed={3} /></At><At x={700} y={340} s={0.72}><Skyline y={1060} t={t} seed={6} /></At>
      <At x={80} y={430}><Snow t={t + 5} w={920} h={680} n={56} /></At>
      <At x={540} y={1010} o={cl(b)}><Rays t={t} r={760} o={0.26} /><circle r={420} fill="url(#glowY)" opacity={cl(b)} /></At>
      <path d="M60 1160Q540 1106 1020 1160V1460H60Z" fill="url(#cloth)" /><path d="M60 1160Q540 1106 1020 1160V1184Q540 1130 60 1184Z" fill="#7f97ff" opacity={0.6} />
      {[380, 480, 610, 720].map((x, i) => <At key={i} x={x} y={1376 - (i % 2) * 40} r={i * 20} s={0.62} o={0.28}><Snowflake r={56} w={9} /></At>)}
      {/* velas y regalos */}
      {[190, 890].map((x, i) => <At key={x} x={x} y={1168}><rect x={-22} y={-110} width={44} height={118} rx={10} fill="#fff3de" /><ellipse cy={10} rx={48} ry={12} fill="#ffc31f" /><circle cy={-138} r={90} fill="url(#glowY)" opacity={0.7 + wob(t, 3 + i, 0.15)} /><path d={`M0 -166Q${16 + wob(t, 4, 5, i)} -138 0 -118Q${-16 + wob(t, 4, 5, i)} -138 0 -166Z`} fill={C.yel} /></At>)}
      <At x={222} y={1330} r={-6} s={1.05}><rect x={-62} y={-56} width={124} height={108} rx={12} fill={C.pink} /><rect x={-12} y={-56} width={24} height={108} fill="#fff" /><path d="M0 -56C-44 -100 -66 -62 0 -56C66 -62 44 -100 0 -56Z" fill="#fff" /></At>
      <At x={862} y={1336} r={7} s={1.05}><rect x={-70} y={-50} width={140} height={98} rx={12} fill={C.yel} /><rect x={-13} y={-50} width={26} height={98} fill={C.blue} /><path d="M0 -50C-44 -94 -66 -56 0 -50C66 -56 44 -94 0 -50Z" fill={C.blue} /></At>
      {/* plato */}
      <ellipse cx={540} cy={1236} rx={330} ry={52} fill="url(#shadow)" /><ellipse cx={540} cy={1214} rx={292} ry={48} fill="#fff" /><ellipse cx={540} cy={1206} rx={236} ry={34} fill="#dbe3ff" />
      {b > 0 && <At x={540} y={1056 + (1 - cl(b)) * 90} s={0.98 * b}><Bucket /></At>}
      {t > 2.7 && <At x={540} y={800} o={pr(t, 2.7, 0.4)}><Steam t={t} /></At>}
      <At x={540 + lift * 250} y={1200 - lift * 470 + shake(t, 1.0, 5, 0.6) * 0} r={lift * 34 + shake(t, 1.04, 2.4, 0.5) + shake(t, 2.12, 3, 0.35)} s={1.04} o={1 - pr(t, 2.75, 0.3)}><Cloche /></At>
      <At x={540} y={1000}><Burst t={t} s={2.56} r={260} n={16} /><Confetti t={t} s={2.58} sp={900} n={46} /></At>
      <At x={80} y={438}><Lights t={t} w={920} /></At>
    </g>
    {t < 2.6 && <At x={540} y={700 + wob(t, 0.6, 10)} s={pop(t, 0.35) * (1 - pr(t, 2.4, 0.15))} r={wob(t, 0.5, 5)}><circle r={74} fill={C.yel} /><T y={38} size={108} fill="#14162e">?</T></At>}
    <At x={540} y={1448} s={soft(t, 0.05) * 0.4 + 0.6} o={1 - pr(t, 2.9, 0.15)}><Pill text="Cena de Navidad en Japón" size={42} bg="#fff" /></At>
    <At x={540} y={1440} s={pop(t, 3.05, {damping: 8})} r={-4}><Sticker text="¡Pollo frito!" size={92} w={690} /></At>
  </g>;
};

// ---------- 2. Una campaña ----------
const Campaign: React.FC<{t: number}> = ({t}) => {
  const on = pr(t, 4.9, 0.18) * (t > 5.05 && t < 5.12 ? 0.3 : 1), st = pop(t, 5.52, {damping: 9, stiffness: 220});
  return <g>
    <Skyline y={1420} t={t} seed={8} /><rect x={-20} y={1420} width={1120} height={60} fill="#0c1140" />
    <rect x={320} y={1080} width={30} height={350} fill="#2b3470" /><rect x={730} y={1080} width={30} height={350} fill="#2b3470" />
    <g opacity={on}>{[250, 540, 830].map((x) => <path key={x} d={`M${x - 16} 1190L${x - 130} 560H${x + 130}L${x + 16} 1190Z`} fill="url(#beam)" opacity={0.6} />)}</g>
    <rect x={118} y={520} width={844} height={580} rx={34} fill="#0a0e30" stroke="#5b6cf0" strokeWidth={8} />
    <clipPath id="bill"><rect x={146} y={548} width={788} height={524} rx={18} /></clipPath><g opacity={0.45 + 0.55 * on} clipPath="url(#bill)"><rect x={146} y={548} width={788} height={524} fill="url(#screen)" />
      <At x={738} y={872} s={0.98}><Rays t={t} r={620} o={0.16} c="#fff" /><Bucket /></At>
      <T x={186} y={694} size={76} a="start">Esta</T><T x={186} y={778} size={76} a="start">Navidad,</T><T x={186} y={886} size={112} a="start" fill={C.yel}>pollo</T><At x={186} y={950}><rect width={210} height={16} rx={8} fill="#fff" opacity={0.5} /><rect y={34} width={150} height={16} rx={8} fill="#fff" opacity={0.3} /></At></g>
    {[250, 540, 830].map((x) => <g key={x}><rect x={x - 40} y={1180} width={80} height={40} rx={14} fill="#33409a" /><ellipse cx={x} cy={1180} rx={34} ry={9} fill={on > 0.5 ? '#fff3b8' : '#59629c'} /></g>)}
    <At x={540 + shake(t, 5.56, 10)} y={1300} s={lerp(2.3, 1, cl(st))} r={-5} o={cl(st * 3)}><Sticker text="Campaña de marketing" size={66} w={800} /></At>
    <At x={540} y={1300}><Burst t={t} s={5.6} r={330} n={18} /></At>
  </g>;
};

// ---------- 3. 1970, la tienda ----------
const Shop: React.FC<{t: number; sign: number; open: number}> = ({t, sign, open}) => (
  <g>
    <rect x={-400} y={-560} width={800} height={590} rx={20} fill="#1b2468" /><rect x={-400} y={-560} width={800} height={590} rx={20} fill="url(#panelg)" opacity={0.35} />
    <path d="M-430 -560Q-420 -604 -380 -600H380Q420 -604 430 -560Q300 -536 160 -556Q0 -530 -170 -554Q-300 -536 -430 -560Z" fill="#fff" />
    <rect x={-330} y={-520} width={660} height={126} rx={22} fill={sign > 0.5 ? '#fff' : '#39437f'} /><rect x={-330} y={-520} width={660} height={126} rx={22} fill="none" stroke={sign > 0.5 ? C.yel : '#59629c'} strokeWidth={8} />
    <T y={-430} size={86} fill={sign > 0.5 ? C.blue : '#7c86bd'} ls={0}>KENTUCKY</T>{sign > 0.5 && <ellipse cy={-456} rx={520} ry={190} fill="url(#glowY)" opacity={0.45 * sign} />}
    {/* toldo */}
    {Array.from({length: 10}, (_, i) => <path key={i} d={`M${-400 + i * 80} -356h80l0 74q-40 40 -80 0Z`} fill={i % 2 ? '#fff' : C.blue2} />)}<rect x={-404} y={-370} width={808} height={20} rx={8} fill="#dfe6ff" />
    {/* ventanas */}
    <rect x={-350} y={-226} width={210} height={190} rx={14} fill="#ffe9a8" opacity={0.35 + 0.65 * open} /><At x={-245} y={-92} s={0.42}><Bucket /></At><rect x={140} y={-226} width={210} height={190} rx={14} fill="#ffe9a8" opacity={0.35 + 0.65 * open} /><At x={245} y={-92} s={0.42}><Bucket /></At>
    <rect x={-96} y={-240} width={192} height={270} rx={10} fill="#ffdf8a" opacity={0.25 + 0.75 * open} />
    <rect x={-96 - open * 74} y={-240} width={96} height={270} fill="#2c3896" stroke="#5b6cf0" strokeWidth={4} /><rect x={0 + open * 74} y={-240} width={96} height={270} fill="#2c3896" stroke="#5b6cf0" strokeWidth={4} />
    {['営', '業', '中'].map((c, i) => <g key={i} transform={`translate(${-64 + i * 64} -250) skewX(${wob(t, 0.7, 4, i)})`}><rect x={-30} width={60} height={92} fill={C.pink} /><T y={60} size={40} f="Noto JP" w={800}>{c}</T></g>)}
    {[-372, 372].map((x, i) => <g key={x} transform={`translate(${x} -340) rotate(${wob(t, 0.6, 5, i)})`}><circle cy={70} r={80} fill="url(#glowY)" opacity={0.7} /><path d="M0 0V28" stroke="#0a0e30" strokeWidth={5} /><ellipse cy={72} rx={36} ry={46} fill="#ff7a5c" /><path d="M-34 60h68M-36 76h72M-32 92h64" stroke="#c9432a" strokeWidth={3} /><rect x={-18} y={24} width={36} height={10} rx={4} fill="#2b1020" /></g>)}
    <rect x={-560} y={28} width={1120} height={20} rx={10} fill="#fff" />
  </g>
);
const Y1970: React.FC<{t: number}> = ({t}) => {
  const sg = t > 8.78 ? (t > 8.9 && t < 8.97 ? 0.2 : 1) : 0;
  return <g>
    <Fuji x={760} y={1370} s={1.15} /><Skyline y={1390} t={t} seed={5} o={0.7} />
    <At y={420}><Snow t={t} w={1080} h={1000} n={40} o={0.55} /></At>
    <At x={540} y={640} s={pop(t, 6.62)}><T size={250} fill={C.yel} ls={-0.05}>{t < 6.7 ? 1910 : roll(t, 6.7, 1970, 0.7)}</T></At>
    <At x={540} y={1390 + (1 - eo(pr(t, 7.3, 0.5))) * 700} s={1.04}><Shop t={t} sign={sg} open={eo(pr(t, 9.0, 0.5))} /></At>
    <At x={540} y={1390 - 456}><Burst t={t} s={8.8} r={390} n={16} /></At>
    <At x={540} y={1498} s={pop(t, 9.5)}><Pill text="Nagoya, Japón" size={44} bg="#fff" /></At>
  </g>;
};

// ---------- 4. No había pavo ni cena típica ----------
const NoCard: React.FC<{t: number; s: number; x: number; no: number; label: string; r: number; children: React.ReactNode}> = ({t, s, x, no, label, r, children}) => {
  const p = pop(t, s), n = pr(t, no, 0.45);
  return <At x={x} y={960 + (1 - cl(p)) * 260 + n * 14} s={p * (1 - 0.04 * n)} r={r + shake(t, no, 4)}>
    <rect x={-214} y={-270} width={428} height={560} rx={44} fill="#000" opacity={0.3} transform="translate(8 16)" /><rect x={-214} y={-270} width={428} height={560} rx={44} fill="#fff" />
    <rect x={-186} y={-242} width={372} height={370} rx={28} fill="#e7ecff" /><g opacity={1 - n * 0.55}><At y={-50}>{children}</At></g>
    <T y={222} size={54} fill={n > 0.5 ? '#8a90b0' : '#14162e'}>{label}</T>{n > 0 && <path d={`M${-label.length * 16} 206h${label.length * 32 * eo(n)}`} stroke={C.pink} strokeWidth={10} strokeLinecap="round" />}
    <At x={150} y={-220}><X p={n} r={44} /></At></At>;
};
const NoDinner: React.FC<{t: number}> = ({t}) => (
  <g><circle cx={540} cy={980} r={620} fill="url(#glowB)" opacity={0.7} />
    <At y={420}><Snow t={t} w={1080} h={1080} n={34} o={0.4} /></At>
    <NoCard t={t} s={10.02} x={298} no={10.86} label="Pavo" r={-4}><g transform="scale(.86)"><Turkey /></g></NoCard>
    <NoCard t={t} s={11.2} x={782} no={12.1} label="Cena típica" r={4}><g transform="scale(.84)"><ellipse rx={150} ry={150} fill="#fff" /><ellipse rx={112} ry={112} fill="#d5deff" /><ellipse rx={104} ry={104} fill="#eef2ff" /><g stroke="#7d8ac4" strokeWidth={12} strokeLinecap="round" fill="none"><path d="M-176 -100V110M-196 -100V-50Q-176 -26 -156 -50V-100M176 -100V110M176 -100Q204 -60 176 -10" /></g><At s={0.9}><Snowflake r={56} c="#9fb0f5" w={9} /></At></g></NoCard>
    <At x={540} y={1370} s={pop(t, 12.45)}><Pill text="Navidad = sin tradición" size={44} bg={C.panel2} fg="#fff" stroke={C.blue2} /></At>
  </g>
);

// ---------- 5. La clienta ----------
const Customer: React.FC<{t: number}> = ({t}) => {
  const w = eio(pr(t, 13.3, 1.95)), x = lerp(-180, 430, w), walking = cl(1 - pr(t, 14.95, 0.3)), no = pr(t, 16.95, 0.4), got = t >= 17.72, gb = pop(t, 17.72, {damping: 10});
  const mood = t < 16.4 ? 0.2 : t < 17.7 ? -1 : 1; const bub = pop(t, 15.7) * (1 - eo(pr(t, 17.5, 0.25)));
  return <g>
    <At x={-60 - w * 60}><Skyline y={1340} t={t} seed={12} o={0.85} /></At>
    {/* mostrador */}
    <g transform="translate(860 1372)"><rect x={-190} y={-600} width={440} height={620} fill="#1d2778" /><rect x={-170} y={-500} width={400} height={290} rx={16} fill="#ffe9a8" />{Array.from({length: 6}, (_, i) => <path key={i} d={`M${-216 + i * 80} -560h80v64q-40 36 -80 0Z`} fill={i % 2 ? '#fff' : C.blue2} />)}<At x={60} y={-318} s={0.62}><Bucket /></At><rect x={-216} y={-216} width={480} height={34} rx={10} fill="#fff" /><rect x={-190} y={-182} width={440} height={204} fill="#24309a" /><At x={20} y={-80} s={0.7} o={0.8}><Snowflake r={64} w={10} /></At></g>
    <rect x={-20} y={1372} width={1120} height={26} rx={12} fill="#fff" /><rect x={-20} y={1390} width={1120} height={70} fill="#c9d4ff" opacity={0.35} />
    <At x={x} y={1364} s={1.08}><Person t={t} look={CLIENTA} walk={walking} mood={mood} hold={got ? cl(gb) : 0} look2={12} /></At>
    {got && <g><At x={x + 128} y={1078 - (1 - cl(gb)) * 160} s={0.66 * gb}><Bucket /></At><At x={x + 120} y={1010}><Burst t={t} s={17.78} r={170} /></At>
      {[0, 1, 2].map((i) => { const p = pr(t, 17.9 + i * 0.16, 1.1); return p > 0 && p < 1 ? <At key={i} x={x - 40 + i * 74 + wob(t, 0.9, 12, i)} y={760 - p * 200} s={0.9 * back(cl(p * 4))} o={1 - p}><path d="M0 34C-56 -6 -38 -46 -16 -42Q-4 -40 0 -26Q4 -40 16 -42C38 -46 56 -6 0 34Z" fill={C.pink} /></At> : null; })}</g>}
    {bub > 0 && <g><circle cx={x + 122} cy={772} r={13 * bub} fill="#fff" /><circle cx={x + 152} cy={728} r={21 * bub} fill="#fff" />
      <At x={x + 236} y={576 + wob(t, 0.5, 8)} s={bub} r={shake(t, 17.0, 5)}><path d={blob(77, 230, 146, 13, 0.09)} fill="#fff" /><g opacity={1 - no * 0.5}><At y={-6} s={0.82}><Turkey /></At></g><At x={150} y={-92}><X p={no} r={40} /></At></At></g>}
    <At y={420}><Snow t={t} w={1080} h={960} n={46} o={0.75} seed={4} /></At>
    <At x={540} y={1500} s={soft(t, 13.5)}><Tag text="Así lo cuenta la empresa" w={560} /></At>
  </g>;
};

// ---------- 6. La oportunidad ----------
const Idea: React.FC<{t: number}> = ({t}) => {
  const on = t > 19.72 ? (t > 19.84 && t < 19.9 ? 0.35 : 1) : 0, up = eio(pr(t, 20.42, 0.4)), cal = pop(t, 20.5), inv = pop(t, 21.98, {damping: 9, stiffness: 200});
  return <g>
    <At x={540} y={lerp(960, 560, up)} s={lerp(1.25, 0.6, up) * pop(t, 18.85)}>
      <circle r={430} fill="url(#glowY)" opacity={on} />{on > 0.5 && <Rays t={t} r={430} o={0.24} n={12} />}
      <path d="M-120 -20A120 120 0 1 1 120 -20C120 40 70 66 62 120H-62C-70 66 -120 40 -120 -20Z" fill={on > 0.5 ? 'url(#yelg)' : '#2b3470'} stroke={on > 0.5 ? '#fff' : '#59629c'} strokeWidth={8} /><path d="M-40 110L-52 0L-20 30L0 -10L20 30L52 0L40 110" stroke={on > 0.5 ? '#b97500' : '#59629c'} strokeWidth={9} fill="none" strokeLinejoin="round" />
      <rect x={-60} y={130} width={120} height={26} rx={12} fill="#c9d2ee" /><rect x={-50} y={162} width={100} height={24} rx={12} fill="#9aa6d4" /><rect x={-30} y={192} width={60} height={20} rx={10} fill="#c9d2ee" />
      <Burst t={t} s={19.74} r={230} n={14} c="#fff" /></At>
    <At x={540} y={1110} s={cal * 1.02} r={wob(t, 0.4, 0.8)}>
      <rect x={-380} y={-320} width={760} height={680} rx={44} fill="#000" opacity={0.35} transform="translate(8 18)" /><rect x={-380} y={-320} width={760} height={680} rx={44} fill="#fff" /><path d="M-380 -276q0 -44 44 -44h672q44 0 44 44v94h-760Z" fill={C.pink} />
      <T y={-228} size={56} f="JetBrains Mono" w={700} ls={0.02}>24 DE DICIEMBRE</T>
      <T y={-108} size={46} fill="#6a7196" w={700}>Tradición:</T>
      <rect x={-300} y={-66} width={600} height={370} rx={34} fill={inv > 0.4 ? '#fff4cc' : '#f1f4ff'} stroke={inv > 0.4 ? C.yel : '#9fabdc'} strokeWidth={7} strokeDasharray={inv > 0.4 ? undefined : '26 20'} />
      {inv < 0.3 && <T y={150} size={150} fill="#b6bfe4" o={0.7 + wob(t, 1.4, 0.3)}>?</T>}
      {inv > 0 && <At y={176 + shake(t, 22.0, 7)} s={lerp(1.6, 0.72, cl(inv))} o={cl(inv * 3)}><Bucket bow /></At>}
      <At y={120}><Burst t={t} s={22.04} r={330} n={18} c={C.pink} /><Confetti t={t} s={22.02} sp={820} n={40} seed={6} /></At>
    </At>
  </g>;
};

// ---------- 7. Todo el país ----------
const Country: React.FC<{t: number}> = ({t}) => {
  const cs = Object.entries(japon.cities as unknown as Record<string, [number, number]>); const n0 = cs[0][1]; const ord = cs.map(([k, v]) => ({k, v, d: Math.hypot(v[0] - n0[0], v[1] - n0[1])})).sort((a, b) => a.d - b.d);
  return <g>
    <At x={300} y={600} s={pop(t, 23.38)}><T size={210} fill={C.yel} ls={-0.05}>{t < 23.44 ? 1970 : roll(t, 23.44, 1974, 0.5, 1970)}</T></At>
    <At x={180} y={620 + (1 - eo(pr(t, 23.5, 0.5))) * 160} o={pr(t, 23.4, 0.3)}>
      <circle cx={400} cy={480} r={560} fill="url(#glowB)" /><path d={japon.d} fill="#223092" stroke="#5b78ff" strokeWidth={4} strokeLinejoin="round" />
      <clipPath id="jp"><path d={japon.d} /></clipPath><g clipPath="url(#jp)"><circle cx={n0[0]} cy={n0[1]} r={eio(pr(t, 25.0, 1.9)) * 720} fill={C.blue2} /><circle cx={n0[0]} cy={n0[1]} r={eio(pr(t, 25.0, 1.9)) * 720} fill="none" stroke="#fff" strokeWidth={14} opacity={0.6} /></g>
      {ord.map(({k, v, d}, i) => { const s = 24.75 + (d / 560) * 1.75; const p = pop(t, s, {damping: 9}); return <g key={k} transform={`translate(${v[0]} ${v[1]})`}><circle r={pr(t, s, 0.7) * 70} fill="none" stroke={C.yel} strokeWidth={5} opacity={p > 0 ? 1 - pr(t, s, 0.7) : 0} /><g transform={`scale(${p * (i ? 0.92 : 1.25)})`}><path d="M0 0C-34 -40 -36 -58 -34 -70A34 34 0 0 1 34 -70C36 -58 34 -40 0 0Z" fill={C.yel} stroke="#14162e" strokeWidth={4} /><circle cy={-70} r={14} fill="#14162e" /></g></g>; })}
    </At>
    <At x={318} y={712} s={pop(t, 25.0)}><Pill text="Campaña nacional" size={36} bg="#fff" /></At>
  </g>;
};
const TV: React.FC<{t: number; p?: number; small?: boolean}> = ({t, p = 1, small}) => (
  <g><path d="M-40 -300L-150 -420M40 -300L160 -430" stroke="#c9d2ee" strokeWidth={12} strokeLinecap="round" /><circle cx={-150} cy={-420} r={14} fill={C.yel} /><circle cx={160} cy={-430} r={14} fill={C.yel} />
    <rect x={-420} y={-310} width={840} height={610} rx={70} fill="#33409a" stroke="#5b6cf0" strokeWidth={8} /><path d="M-280 300l-46 90M280 300l46 90" stroke="#33409a" strokeWidth={34} strokeLinecap="round" />
    <rect x={-374} y={-264} width={620} height={518} rx={64} fill="url(#screen)" /><At x={-64} y={0}><Rays t={t} r={330} c="#fff" o={0.12} /></At>
    <circle cx={332} cy={-150} r={46} fill="#dfe6ff" /><path d="M332 -150V-188" stroke="#33409a" strokeWidth={10} strokeLinecap="round" /><circle cx={332} cy={-24} r={34} fill="#dfe6ff" />{[70, 104, 138, 172].map((y) => <rect key={y} x={290} y={y} width={84} height={12} rx={6} fill="#1d2778" />)}
    {small ? <At x={-64} y={24} s={1.25}><Bucket /></At> : <g><T x={-64} y={-160} size={64}>"En Navidad,</T><T x={-64} y={-68} size={92} fill={C.yel} o={pr(t, 28.42, 0.12)}>¡Kentucky!"</T><At x={-64} y={112} s={0.47 * pop(t, 28.46) + 0.0001}><Bucket /></At><T x={-64} y={232} size={33} f="Noto JP" w={700} ls={0} o={0.9 * p}>クリスマスにはケンタッキー</T></g>}
    <path d="M-340 -200Q-330 -240 -286 -244" stroke="#fff" strokeWidth={12} strokeLinecap="round" fill="none" opacity={0.6} /></g>
);
const Slogan: React.FC<{t: number}> = ({t}) => {
  const z = eio(pr(t, 29.3, 0.42)), s = lerp(1.04, 0.36, z);
  return <g><circle cx={540} cy={960} r={640} fill="url(#glowB)" />
    {z > 0 && Array.from({length: 9}, (_, i) => { if (i === 4) return null; const cx = 540 + ((i % 3) - 1) * 332, cy = 960 + (Math.floor(i / 3) - 1) * 334; return <At key={i} x={cx} y={cy} s={0.36 * pop(t, 29.42 + rnd(i, 2) * 0.28)} r={wob(t, 2, 2, i)}><TV t={t} small /></At>; })}
    <At x={540 + shake(t, 28.5, 7)} y={960} s={s} r={wob(t, z > 0.5 ? 2 : 0.4, z > 0.5 ? 2 : 0.6)}><TV t={t} /></At>
    <At x={540} y={960}><Burst t={t} s={29.68} r={420} n={20} /><Confetti t={t} s={29.68} sp={1000} n={44} seed={9} /></At>
    <At x={540} y={1470} s={pop(t, 29.66, {damping: 8})} r={-4}><Sticker text="¡Y pegó!" size={84} w={470} bg={C.green} fg="#fff" /></At>
  </g>;
};

// ---------- 8. Familias y el 24 ----------
const Family: React.FC<{t: number}> = ({t}) => {
  const weeks = 6 - Math.floor(eio(pr(t, 32.7, 1.4)) * 5.99), tag = pop(t, 31.6, {damping: 7});
  return <g><circle cx={540} cy={900} r={640} fill="url(#glowB)" opacity={0.8} /><At y={420}><Snow t={t} w={1080} h={1000} n={30} o={0.45} /></At>
    <At x={290} y={640} s={0.9 * pop(t, 32.5)} r={-5 + ((t * 6) % 1 < 0.5 && t > 32.7 && t < 34.0 ? 1.5 : 0)}><Calendar num={String(Math.max(1, weeks))} month="FALTAN" w={330} c={C.blue2} /><T y={208 - 0} size={1} o={0}>.</T><At y={226}><Pill text={weeks > 1 ? 'semanas' : 'semana'} size={38} /></At></At>
    <At x={lerp(540, 748, eio(pr(t, 32.3, 0.4)))} y={770} s={0.98 * pop(t, 31.3)}><Bucket bow />
      <g transform={`translate(150 -60) rotate(${14 + (1 - cl(tag)) * -70 + wob(t, 0.8, 5)})`} opacity={cl(tag * 3)}><path d="M0 0L22 34" stroke="#fff" strokeWidth={5} /><path d="M-70 40H128a16 16 0 0 1 16 16V112a16 16 0 0 1 -16 16H-70L-104 84Z" fill={C.yel} /><circle cx={-66} cy={84} r={9} fill="#14162e" /><T x={34} y={98} size={34} fill="#14162e">APARTADA</T></g></At>
    <rect x={-20} y={1424} width={1120} height={24} rx={12} fill="#fff" />
    <clipPath id="piso"><rect x={-60} y={300} width={1200} height={1132} /></clipPath><g clipPath="url(#piso)"><At x={270} y={1412 + (1 - eo(pr(t, 30.5, 0.45))) * 500} s={0.8}><Person t={t} look={PAPA} mood={1} look2={10} /></At>
    <At x={800} y={1412 + (1 - eo(pr(t, 30.62, 0.45))) * 500} s={0.77}><Person t={t + 2} look={MAMA} mood={1} look2={-10} wave={0} /></At>
    <At x={540} y={1412 + (1 - eo(pr(t, 30.74, 0.45))) * 500} s={0.58}><Person t={t + 4} look={NINO} mood={1} look2={2} wave={1} /></At></g>
  </g>;
};
const Bars: React.FC<{t: number}> = ({t}) => {
  const n = t < 35.75 ? 1 : Math.min(10, 1 + Math.floor(pr(t, 35.78, 0.95) * 9.99)), base = 1360, h = 82;
  return <g><circle cx={760} cy={900} r={560} fill="url(#glowY)" opacity={0.35 * pr(t, 36, 0.6)} />
    <rect x={90} y={base} width={900} height={12} rx={6} fill="#5b6cf0" />
    <At x={290} y={base - 58} s={0.42 * pop(t, 34.5)}><Bucket /></At>
    {Array.from({length: n}, (_, i) => <At key={i} x={760 + (rnd(i, 5) - 0.5) * 12 + wob(t, 0.8, i * 0.7)} y={base - 58 - i * h} s={0.42 * pop(t, i === 0 ? 34.7 : 35.78 + (i / 9.99) * 0.95, {damping: 12, stiffness: 260})}><Bucket /></At>)}
    <T x={290} y={base + 76} size={44} fill={C.dim} w={700}>Día normal</T><T x={760} y={base + 76} size={48} fill={C.yel}>24 de diciembre</T>
    <At x={300} y={760} s={pop(t, 36.1, {damping: 8})} r={-5}><T y={-96} size={50} fill="#fff" w={700}>hasta</T><T y={70} size={230} fill={C.yel} ls={-0.06}>{n}×</T><T y={138} size={56}>más ventas</T></At>
    <At x={760} y={base - 9 * h - 60}><Burst t={t} s={36.75} r={190} n={14} /></At>
  </g>;
};

// ---------- 9. Cinco días, 10 % ----------
const Year: React.FC<{t: number}> = ({t}) => {
  const cols = 20, sp = 43, x0 = 540 - ((cols - 1) * sp) / 2, y0 = 620, m = eio(pr(t, 41.1, 0.5)), five = [354, 355, 356, 357, 358];
  const R = 250, L = 2 * Math.PI * R, pc = eo(pr(t, 41.8, 0.7));
  return <g>
    <At x={540} y={500} s={pop(t, 38.3)}><Pill text="2018" size={62} /></At>
    <g transform={`translate(${540} ${980}) scale(${lerp(1, 0.86, m)}) translate(-540 -980)`} opacity={1 - m}>
      {Array.from({length: 365}, (_, i) => { const hot = five.includes(i), k = five.indexOf(i), p = eo(pr(t, 38.45 + (i / 365) * 0.7, 0.2)), x = x0 + (i % cols) * sp, y = y0 + Math.floor(i / cols) * sp, h = hot ? pop(t, 39.75 + k * 0.1, {damping: 8}) : 0; return <g key={i} transform={`translate(${x} ${y}) scale(${p * (1 + h * 0.55)})`}>{hot && h > 0 && <circle r={30} fill="url(#glowY)" />}<rect x={-13} y={-13} width={26} height={26} rx={8} fill={h > 0.1 ? C.yel : hot ? '#4a5bd0' : '#3b49a8'} opacity={pr(t, 39.6, 0.4) > 0 && !hot ? 1 - 0.4 * pr(t, 39.6, 0.4) : 1} /></g>; })}
      <At x={x0 + 16 * sp} y={y0 + 17 * sp + 88} s={pop(t, 40.25)}><Sticker text="5 días" size={62} w={270} /></At>
    </g>
    {m > 0 && <At x={540} y={940} s={lerp(0.7, 1, m)} o={m} r={0}>
      <circle r={440} fill="url(#glowB)" /><circle r={R} fill="none" stroke="#263081" strokeWidth={92} /><circle r={R} fill="none" stroke={C.yel} strokeWidth={100} strokeDasharray={`${L * 0.1 * pc} ${L}`} transform="rotate(-90)" />
      <T y={42} size={150} ls={-0.06}>{Math.round(pc * 10)}%</T><T y={-90} size={36} fill={C.dim} w={600} f="Roboto" ls={0}>cerca del</T><T y={102} size={36} fill={C.dim} w={600} f="Roboto" ls={0}>de sus ventas del año</T>
      <At x={250} y={-300} s={pop(t, 42.3)} r={5}><Sticker text="5 días" size={52} w={226} /></At><At x={R * Math.sin(0.314)} y={-R * Math.cos(0.314)}><Burst t={t} s={42.4} r={120} /></At></At>}
    <At x={540} y={1500} s={soft(t, 40.9)}><Tag text="Fuente: KFC Japan, 21–25 dic 2018 (AP)" w={800} /></At>
  </g>;
};

// ---------- 10. Le pusieron una fecha ----------
const Dated: React.FC<{t: number}> = ({t}) => {
  const d = pr(t, 46.24, 0.3), hit = t > 46.54;
  return <g><circle cx={540} cy={1000} r={620} fill="url(#glowB)" /><At x={540} y={1000} o={pr(t, 46.55, 0.2)}><Rays t={t} r={720} o={0.2} /></At>
    <At x={hit ? 500 : 540} y={1070 + shake(t, 46.54, 14)} s={1.68 * (0.9 + 0.1 * pop(t, 43.9))} r={shake(t, 44.24, 1.6)}><Bucket /></At>
    <At x={540} y={1440} s={pop(t, 44.85) * (1 - pr(t, 45.6, 0.2))}><Pill text="El mismo pollo" size={52} bg="#fff" /></At>
    {d > 0 && <At x={lerp(980, 748, eo(d))} y={lerp(420, 1180, eo(d)) + shake(t, 46.54, 10)} s={lerp(1.8, 1.05, eo(d))} r={lerp(40, 9, eo(d))}><Calendar num="24" w={330} /></At>}
    <At x={748} y={1190}><Burst t={t} s={46.54} r={270} n={18} /></At>
  </g>;
};

// ---------- 11. La lección ----------
const DATES: [string, string, string][] = [['14 FEB', 'San Valentín', C.pink], ['MAYO', 'Día de las Madres', '#a07bff'], ['AGO', 'Regreso a clases', C.green], ['DIC', 'Navidad', C.blue2]];
const Lesson: React.FC<{t: number}> = ({t}) => {
  const on = pop(t, 49.8, {damping: 9}), heads: [number, number, Look, number][] = [[200, 0.6, PAPA, 50.45], [540, 0.6, CLIENTA, 50.7], [880, 0.6, MAMA, 50.95]];
  return <g>
    <At x={540} y={490} s={pop(t, 47.3)}><Pill text="La lección" size={54} /></At><circle cx={540} cy={860} r={520} fill="url(#glowB)" />
    {/* producto */}
    <At x={540} y={840 + wob(t, 0.45, 8)} s={pop(t, 47.55) * (1 + 0.12 * (pop(t, 48.7) - pr(t, 49.1, 0.5)))} r={shake(t, 48.7, 4)}><circle r={300} fill="url(#glowY)" opacity={cl(on)} />{on > 0.2 && <Rays t={t} r={330} o={0.22} n={12} />}
      <path d="M0 -120L120 -62V74L0 136L-120 74V-62Z" fill="url(#blueg)" /><path d="M0 -120L120 -62L0 0L-120 -62Z" fill="#7f97ff" /><path d="M0 0V136L120 74V-62Z" fill="#1631d8" /><path d="M-60 -91L60 -31V20L36 8V-19L-84 -79Z" fill={C.yel} /><T y={214} size={44} fill="#fff" o={pr(t, 48.55, 0.2)}>Tu producto</T><Burst t={t} s={49.84} r={210} n={16} /></At>
    {/* fechas alrededor */}
    {DATES.map(([d, n, c], i) => { const p = pop(t, 48.0 + i * 0.17), hot = i === 3, px = [196, 884, 196, 884][i], py = [700, 700, 1000, 1000][i]; return <At key={d} x={px} y={py + wob(t, 0.5, 7, i)} s={p * (hot ? 1 + 0.1 * cl(on) : 1 - 0.1 * cl(on))} o={hot ? 1 : 1 - 0.5 * cl(on)}><rect x={-150} y={-66} width={300} height={132} rx={30} fill={hot && on > 0.3 ? C.yel : C.panel2} stroke={hot && on > 0.3 ? '#fff' : c} strokeWidth={5} /><T y={-4} size={46} fill={hot && on > 0.3 ? '#14162e' : c}>{d}</T><T y={38} size={27} w={500} f="Roboto" ls={0} fill={hot && on > 0.3 ? '#14162e' : '#dfe5ff'}>{n}</T></At>; })}
    {/* gente que se acuerda */}
    <clipPath id="ppl"><rect x={0} y={1080} width={1080} height={420} /></clipPath><g clipPath="url(#ppl)">{heads.map(([x, s, L, st], i) => <At key={i} x={x} y={1690 + (1 - eo(pr(t, 50.15 + i * 0.08, 0.4))) * 420} s={0.78}><Person t={t + i * 1.7} look={L} mood={t > st ? 1 : 0} look2={[12, 0, -12][i]} /></At>)}</g>
    <rect x={60} y={1496} width={960} height={10} rx={5} fill="#5b6cf0" opacity={pr(t, 50.1, 0.3)} />
    {heads.map(([x, , , st], i) => <At key={i} x={x + [84, 100, 72][i]} y={1150 + wob(t, 0.7, 5, i)} s={pop(t, st, {damping: 8})}><path d="M20 40L-30 84L-22 36Z" fill="#fff" /><rect x={-64} y={-54} width={128} height={104} rx={34} fill="#fff" /><g transform="scale(.36) translate(0 -8)"><path d="M0 -120L120 -62V74L0 136L-120 74V-62Z" fill="url(#blueg)" /><path d="M0 -120L120 -62L0 0L-120 -62Z" fill="#7f97ff" /><path d="M0 0V136L120 74V-62Z" fill="#1631d8" /></g></At>)}
  </g>;
};

// ---------- 12. Velcore ----------
const Studio: React.FC<{t: number}> = ({t}) => {
  const rows: [string, string, number, string][] = [['Contenido', 'Fotos, videos y publicaciones', 54.82, C.pink], ['Anuncios', 'Mercado Ads, Amazon y redes', 55.55, C.yel], ['Promociones', 'Ofertas listas para la fecha', 56.35, C.green]];
  const cur = {x: lerp(860, 604, eio(pr(t, 53.0, 0.6))), y: lerp(1400, 842, eio(pr(t, 53.0, 0.6)))}; const click = pr(t, 53.62, 0.35), mk = pop(t, 53.66, {damping: 9});
  return <g><circle cx={540} cy={960} r={680} fill="url(#glowB)" />
    <rect x={70} y={450} width={940} height={1040} rx={44} fill="#000" opacity={0.4} transform="translate(0 24)" /><rect x={70} y={450} width={940} height={1040} rx={44} fill="url(#panelg)" stroke="#3a47a8" strokeWidth={4} />
    {['#ff5f57', '#febc2e', '#28c840'].map((c, i) => <circle key={c} cx={122 + i * 36} cy={502} r={11} fill={c} />)}<T x={540} y={512} size={27} f="Roboto" w={500} fill={C.dim} ls={0}>Velcore Studio</T><path d="M70 548H1010" stroke="#2b3470" strokeWidth={3} />
    <T x={122} y={630} size={52} a="start">Tu campaña de temporada</T>
    {/* calendario */}
    <At x={122} y={668}>{Array.from({length: 28}, (_, i) => { const x = (i % 7) * 122, y = Math.floor(i / 7) * 84, p = eo(pr(t, 52.25 + i * 0.012, 0.25)), hot = i === 11; return <g key={i} transform={`translate(${x + 52} ${y + 34}) scale(${p})`}><rect x={-52} y={-34} width={104} height={68} rx={16} fill={hot && mk > 0 ? C.yel : '#232b63'} transform={hot ? `scale(${1 + 0.14 * cl(mk)})` : undefined} /><T y={12} size={30} w={700} fill={hot && mk > 0 ? '#14162e' : '#aab4e6'}>{i + 1}</T></g>; })}</At>
    <At x={662} y={786}><Burst t={t} s={53.68} r={90} /></At>
    {/* filas */}
    {rows.map(([n, d, s, c], i) => { const p = soft(t, s - 0.05), y = 1090 + i * 132; return p > 0 ? <At key={n} x={540 + (1 - cl(p)) * 200} y={y} o={cl(p * 1.6)}><rect x={-418} y={-56} width={836} height={112} rx={28} fill="#1b2358" stroke="#3a47a8" strokeWidth={3} /><At x={-350} s={0.9}><rect x={-42} y={-42} width={84} height={84} rx={24} fill={c} />{i === 0 && <g><rect x={-24} y={-20} width={48} height={40} rx={7} fill="none" stroke="#fff" strokeWidth={6} /><path d="M-18 14L-4 -4L6 8L12 0L20 14Z" fill="#fff" /></g>}{i === 1 && <path d="M-24 -8L12 -26V26L-24 8ZM-24 -8V8M-16 10L-10 28M20 -10Q28 0 20 10" stroke="#14162e" strokeWidth={6} fill="none" strokeLinejoin="round" strokeLinecap="round" />}{i === 2 && <g stroke="#fff" strokeWidth={7} strokeLinecap="round" fill="none"><path d="M-18 18L18 -18" /><circle cx={-14} cy={-14} r={8} /><circle cx={14} cy={14} r={8} /></g>}</At>
      <T x={-280} y={-2} size={42} a="start">{n}</T><T x={-280} y={36} size={26} f="Roboto" w={400} a="start" fill="#b9c2ec" ls={0}>{d}</T><At x={352}><Check p={pr(t, s + 0.28, 0.4)} r={30} /></At></At> : <rect key={n} x={122} y={y - 56} width={836} height={112} rx={28} fill="#1b2358" opacity={0.35} />; })}
    <g opacity={1 - pr(t, 54.5, 0.2)}><circle cx={cur.x} cy={cur.y} r={click * 60} fill="none" stroke="#fff" strokeWidth={6} opacity={click > 0 ? 1 - click : 0} /><path d="M0 0L0 58L15 45L26 70L38 64L27 40L46 38Z" transform={`translate(${cur.x} ${cur.y}) scale(${1.15 - 0.2 * Math.sin(click * Math.PI)})`} fill="#fff" stroke="#14162e" strokeWidth={5} strokeLinejoin="round" /></g>
  </g>;
};

// ---------- 13. Remate y cierre ----------
const Flag: React.FC<{t: number}> = ({t}) => {
  const f = eo(pr(t, 58.42, 0.26)), up = t > 58.68;
  return <g><circle cx={540} cy={1000} r={640} fill="url(#glowB)" /><At x={540} y={1060} o={pr(t, 58.68, 0.2)}><Rays t={t} r={760} o={0.22} /></At>
    <At x={540} y={1120 + shake(t, 58.68, 16)} s={1.75 * (0.8 + 0.2 * pop(t, 57.25))}><Calendar num="24" w={360} c={C.blue2} /></At>
    {f > 0 && <At x={lerp(1420, 690, f)} y={lerp(860, 1000, f)} r={lerp(46, 8, f)}><rect x={-10} y={-480} width={20} height={500} rx={10} fill="#fff" /><circle cy={-488} r={20} fill={C.yel} /><path d={`M10 -466Q${120} ${-496 + wob(t, 1.4, 22)} 210 -456T330 ${-466 + wob(t, 1.4, 16, 1)}V-316Q${220} ${-286 + wob(t, 1.4, 16, 1)} 130 -326T10 -316Z`} fill={C.yel} transform="scale(-1 1)" /><T x={-172} y={-366} size={62} fill="#14162e">TÚ</T></At>}
    <At x={690} y={1000}><Burst t={t} s={58.68} r={210} n={18} /></At>{up && <At x={540} y={1000}><Confetti t={t} s={58.7} sp={900} n={36} seed={13} /></At>}
  </g>;
};
const End: React.FC<{t: number}> = ({t}) => {
  const s = 59.2;
  return <AbsoluteFill style={{opacity: pr(t, s, 0.22)}}>
    <AbsoluteFill style={{background: 'radial-gradient(70% 45% at 50% 45%,#1d2f9e 0%,#0e1448 45%,#070818 100%)'}} />
    <svg viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0}}><g transform="translate(540 860)"><Rays t={t} r={1500} n={18} c="#5b78ff" o={0.16} /></g><Snow t={t} w={1080} h={1920} n={60} o={0.5} seed={7} /></svg>
    <img src={staticFile('logo.svg')} style={{position: 'absolute', left: 540 - 330, top: 640, width: 660, transform: `scale(${0.7 + 0.3 * pop(t, s + 0.05)})`, opacity: pr(t, s + 0.05, 0.2)}} />
    <div style={{position: 'absolute', top: 970, width: 1080, textAlign: 'center', fontFamily: 'Sora', fontWeight: 800, fontSize: 88, lineHeight: 1.08, letterSpacing: '-0.035em', color: '#fff', opacity: pr(t, s + 0.35, 0.25), transform: `translateY(${(1 - soft(t, s + 0.35)) * 40}px)`}}>Aduéñate<br />de la <span style={{color: C.yel}}>fecha</span></div>
    <div style={{position: 'absolute', top: 1210, width: 1080, display: 'flex', justifyContent: 'center', transform: `scale(${pop(t, s + 0.75) * (1 + 0.025 * Math.sin((t - s) * 5))})`}}><div style={{background: 'linear-gradient(120deg,#1e3dff,#3d63ff)', color: '#fff', fontFamily: 'Sora', fontWeight: 700, fontSize: 58, padding: '24px 60px', borderRadius: 99, boxShadow: '0 18px 60px rgba(30,61,255,.55)'}}>velcore.com.mx</div></div>
  </AbsoluteFill>;
};

export const Japon: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  return <AbsoluteFill style={{background: C.bg}}>
    <AbsoluteFill style={{background: `radial-gradient(60% 38% at ${50 + wob(t, 0.05, 10)}% ${48 + wob(t, 0.04, 6)}%,#1a2a8f 0%,#10153a 45%,rgba(7,8,24,0) 100%)`}} />
    <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
      <Defs />
      <Snow t={t} w={1080} h={1920} n={34} o={0.28} seed={2} />
      <Sc t={t} a={0} b={3.72} out="zoom">{() => <Hook t={t} />}</Sc>
      <Sc t={t} a={3.86} b={6.2} k="zoom" out="up">{() => <Campaign t={t} />}</Sc>
      <Sc t={t} a={6.38} b={9.88} k="up" out="left">{() => <Y1970 t={t} />}</Sc>
      <Sc t={t} a={9.96} b={13.06} k="left" out="up">{() => <NoDinner t={t} />}</Sc>
      <Sc t={t} a={13.2} b={18.62} k="fade" out="zoom">{() => <Customer t={t} />}</Sc>
      <Sc t={t} a={18.76} b={22.98}>{() => <Idea t={t} />}</Sc>
      <Sc t={t} a={23.12} b={27.18} k="up" out="zoom">{() => <Country t={t} />}</Sc>
      <Sc t={t} a={27.3} b={30.24} out="up">{() => <Slogan t={t} />}</Sc>
      <Sc t={t} a={30.38} b={34.1} k="fade" out="left">{() => <Family t={t} />}</Sc>
      <Sc t={t} a={34.22} b={37.96} k="left" out="up">{() => <Bars t={t} />}</Sc>
      <Sc t={t} a={38.06} b={43.76} k="up">{() => <Year t={t} />}</Sc>
      <Sc t={t} a={43.86} b={47.08}>{() => <Dated t={t} />}</Sc>
      <Sc t={t} a={47.18} b={51.8} k="up" out="up">{() => <Lesson t={t} />}</Sc>
      <Sc t={t} a={51.92} b={57.02} k="up" out="zoom">{() => <Studio t={t} />}</Sc>
      <Sc t={t} a={57.14} b={59.3}>{() => <Flag t={t} />}</Sc>
    </svg>
    <Caption t={t} until={59.22} />
    {t >= 59.2 && <End t={t} />}
  </AbsoluteFill>;
};

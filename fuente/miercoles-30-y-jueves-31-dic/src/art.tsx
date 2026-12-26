import React from 'react';
import {spring, interpolate, Easing} from 'remotion';

export const FPS = 30;
export const C = {
  bg: '#070818', bg2: '#10153a', panel: '#131836', panel2: '#1a2046', line: '#2b3470',
  blue: '#1e3dff', blue2: '#3d63ff', blue3: '#8aa6ff', yel: '#ffd84d', green: '#22c55e', pink: '#ff5c8a', white: '#f5f7ff', dim: '#8b93bd',
};

// ---------- tiempo ----------
export const cl = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const lerp = (a: number, b: number, p: number) => a + (b - a) * p;
export const pr = (t: number, s: number, d: number) => cl((t - s) / d);
export const eo = (p: number) => 1 - Math.pow(1 - p, 3);
export const eio = (p: number) => (p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2);
export const back = Easing.out(Easing.back(1.7));
const rg = (k: string, s: number, x?: unknown) => { const g = globalThis as unknown as {__ev?: [string, number, unknown][]}; if (g.__ev) g.__ev.push([k, s, x]); };
export const pop = (t: number, s: number, cfg: {damping?: number; mass?: number; stiffness?: number} = {}) => (rg('pop', s, cfg.damping),
  t < s ? 0 : spring({frame: (t - s) * FPS, fps: FPS, config: {damping: 11, mass: 0.6, stiffness: 150, ...cfg}}));
export const soft = (t: number, s: number) => pop(t, s, {damping: 18, stiffness: 110, mass: 0.7});
export const wob = (t: number, f: number, a: number, ph = 0) => Math.sin(t * f * Math.PI * 2 + ph) * a;
export const rnd = (i: number, k = 0) => { const x = Math.sin(i * 127.1 + k * 311.7 + 17.3) * 43758.5453; return x - Math.floor(x); };
// sacudida que se apaga
export const shake = (t: number, s: number, a: number, d = 0.45) => (rg('sh', s, a), t < s || t > s + d ? 0 : Math.sin((t - s) * 62) * a * (1 - (t - s) / d));

type G = {x?: number; y?: number; s?: number; sx?: number; sy?: number; r?: number; o?: number; children?: React.ReactNode};
export const At: React.FC<G> = ({x = 0, y = 0, s = 1, sx, sy, r = 0, o = 1, children}) =>
  o <= 0.001 || s === 0 ? null : <g transform={`translate(${x} ${y}) rotate(${r}) scale(${sx ?? s} ${sy ?? s})`} opacity={o}>{children}</g>;

// ---------- texto ----------
export const T: React.FC<{x?: number; y?: number; size: number; fill?: string; w?: number; a?: 'start' | 'middle' | 'end'; f?: string; ls?: number; o?: number; children?: React.ReactNode}> =
  ({x = 0, y = 0, size, fill = C.white, w = 800, a = 'middle', f = 'Sora', ls = -0.03, o = 1, children}) => (
    <text x={x} y={y} fontSize={size} fontFamily={f} fontWeight={w} fill={fill} textAnchor={a} letterSpacing={`${ls}em`} opacity={o}>{children}</text>
  );
export const Pill: React.FC<{text: string; size?: number; bg?: string; fg?: string; w?: number; stroke?: string; font?: string; ls?: number}> =
  ({text, size = 40, bg = C.yel, fg = '#14162e', w, stroke, font = 'Sora', ls = -0.02}) => {
    const W = w ?? text.length * size * (font === 'Sora' ? 0.6 : 0.68) + size * 1.5; const H = size * 1.85;
    return <g><rect x={-W / 2} y={-H / 2} width={W} height={H} rx={H / 2} fill={bg} stroke={stroke} strokeWidth={stroke ? 3 : 0} />
      <T y={size * 0.35} size={size} fill={fg} w={700} f={font} ls={ls}>{text}</T></g>;
  };
export const Sticker: React.FC<{text: string; size?: number; bg?: string; fg?: string; w?: number}> = ({text, size = 56, bg = C.yel, fg = '#14162e', w}) => {
  const W = w ?? text.length * size * 0.6 + size * 1.2; const H = size * 1.75;
  return <g><rect x={-W / 2 + 6} y={-H / 2 + 12} width={W} height={H} rx={20} fill="#000" opacity={0.35} />
    <rect x={-W / 2} y={-H / 2} width={W} height={H} rx={20} fill={bg} /><T y={size * 0.36} size={size} fill={fg}>{text}</T></g>;
};

// ---------- formas orgánicas ----------
export const blob = (seed: number, rx: number, ry: number, n = 22, amp = 0.06, pear = 0) => {
  const pts: [number, number][] = [];
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2; const k = 1 + (rnd(i, seed) - 0.5) * 2 * amp;
    const p = 1 - pear * (Math.cos(a) * 0.5 + 0.5);
    pts.push([Math.cos(a) * rx * k, Math.sin(a) * ry * k * p]);
  }
  let d = `M ${((pts[0][0] + pts[n - 1][0]) / 2).toFixed(1)} ${((pts[0][1] + pts[n - 1][1]) / 2).toFixed(1)}`;
  for (let i = 0; i < n; i++) { const q = pts[(i + 1) % n]; d += ` Q ${pts[i][0].toFixed(1)} ${pts[i][1].toFixed(1)} ${((pts[i][0] + q[0]) / 2).toFixed(1)} ${((pts[i][1] + q[1]) / 2).toFixed(1)}`; }
  return d + 'Z';
};

export const Defs = () => (
  <defs>
    <radialGradient id="fried" cx="38%" cy="30%" r="80%"><stop offset="0" stopColor="#ffd98a" /><stop offset=".45" stopColor="#f0a038" /><stop offset="1" stopColor="#a9520f" /></radialGradient>
    <radialGradient id="turk" cx="40%" cy="25%" r="85%"><stop offset="0" stopColor="#f7b766" /><stop offset=".5" stopColor="#c8702a" /><stop offset="1" stopColor="#7a3a12" /></radialGradient>
    <linearGradient id="bone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#fffaf0" /><stop offset="1" stopColor="#e5d5b8" /></linearGradient>
    <linearGradient id="bucket" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#dfe5ff" /><stop offset=".28" stopColor="#ffffff" /><stop offset=".7" stopColor="#f3f1ff" /><stop offset="1" stopColor="#b9c3ee" /></linearGradient>
    <linearGradient id="bband" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#1833d6" /><stop offset=".3" stopColor="#4a6bff" /><stop offset="1" stopColor="#1226a8" /></linearGradient>
    <linearGradient id="steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#ffffff" /><stop offset=".35" stopColor="#c9d2ee" /><stop offset=".6" stopColor="#8f9cc9" /><stop offset="1" stopColor="#5b679b" /></linearGradient>
    <linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#0d1450" /><stop offset=".6" stopColor="#2a3aa8" /><stop offset="1" stopColor="#5b5fd0" /></linearGradient>
    <linearGradient id="fuji" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#3b4bc4" /><stop offset="1" stopColor="#1c2675" /></linearGradient>
    <linearGradient id="cloth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#3a56ff" /><stop offset="1" stopColor="#1a2bb8" /></linearGradient>
    <linearGradient id="blueg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#4a6bff" /><stop offset="1" stopColor="#1e3dff" /></linearGradient>
    <linearGradient id="yelg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#ffe98a" /><stop offset="1" stopColor="#ffc31f" /></linearGradient>
    <linearGradient id="screen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#2746ff" /><stop offset="1" stopColor="#7a3ff0" /></linearGradient>
    <radialGradient id="glowY"><stop offset="0" stopColor="#ffd84d" stopOpacity=".65" /><stop offset=".45" stopColor="#ffd84d" stopOpacity=".2" /><stop offset="1" stopColor="#ffd84d" stopOpacity="0" /></radialGradient>
    <radialGradient id="glowB"><stop offset="0" stopColor="#3d63ff" stopOpacity=".6" /><stop offset=".5" stopColor="#3d63ff" stopOpacity=".18" /><stop offset="1" stopColor="#3d63ff" stopOpacity="0" /></radialGradient>
    <radialGradient id="glowP"><stop offset="0" stopColor="#ff5c8a" stopOpacity=".5" /><stop offset="1" stopColor="#ff5c8a" stopOpacity="0" /></radialGradient>
    <radialGradient id="shadow"><stop offset="0" stopColor="#000" stopOpacity=".5" /><stop offset="1" stopColor="#000" stopOpacity="0" /></radialGradient>
    <linearGradient id="beam" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stopColor="#fff3b8" stopOpacity=".55" /><stop offset="1" stopColor="#fff3b8" stopOpacity="0" /></linearGradient>
    <linearGradient id="panelg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1d2452" /><stop offset="1" stopColor="#121737" /></linearGradient>
  </defs>
);

const flakes = (seed: number, rx: number, ry: number, n = 9) => Array.from({length: n}, (_, i) => {
  const a = rnd(i, seed + 5) * 6.28, k = Math.sqrt(rnd(i, seed + 6)) * 0.72;
  return <path key={i} d={blob(seed + i, 10 + rnd(i, seed + 7) * 10, 6 + rnd(i, seed + 8) * 6, 8, 0.2)} transform={`translate(${Math.cos(a) * rx * k} ${Math.sin(a) * ry * k}) rotate(${rnd(i, seed) * 180})`} fill={i % 2 ? '#ffdf9c' : '#b9641a'} opacity={i % 2 ? 0.75 : 0.45} />;
});
export const Drum: React.FC<{seed?: number}> = ({seed = 1}) => (
  <g><g transform="translate(112 0)"><rect x={-40} y={-15} width={84} height={30} rx={14} fill="url(#bone)" /><circle cx={46} cy={-13} r={19} fill="url(#bone)" /><circle cx={46} cy={13} r={19} fill="url(#bone)" /></g>
    <path d={blob(seed, 100, 74, 24, 0.06, 0.42)} fill="url(#fried)" stroke="#8a420c" strokeWidth={3} />{flakes(seed, 82, 50)}
    <path d="M-62 -30 Q-30 -58 14 -46" stroke="#fff2cf" strokeWidth={9} strokeLinecap="round" fill="none" opacity={0.65} /></g>
);
export const Piece: React.FC<{seed?: number; rx?: number; ry?: number}> = ({seed = 3, rx = 78, ry = 58}) => (
  <g><path d={blob(seed, rx, ry, 24, 0.09)} fill="url(#fried)" stroke="#8a420c" strokeWidth={3} />{flakes(seed, rx * 0.85, ry * 0.8, 10)}
    <path d={`M${-rx * 0.6} ${-ry * 0.4} Q${-rx * 0.2} ${-ry * 0.85} ${rx * 0.25} ${-ry * 0.6}`} stroke="#fff2cf" strokeWidth={8} strokeLinecap="round" fill="none" opacity={0.6} /></g>
);
export const Snowflake: React.FC<{r?: number; c?: string; w?: number}> = ({r = 40, c = '#fff', w = 7}) => (
  <g stroke={c} strokeWidth={w} strokeLinecap="round" fill="none">{[0, 60, 120, 180, 240, 300].map((a) => <g key={a} transform={`rotate(${a})`}><path d={`M0 0V${-r}M0 ${-r * 0.55}l${-r * 0.26} ${-r * 0.24}M0 ${-r * 0.55}l${r * 0.26} ${-r * 0.24}`} /></g>)}</g>
);
// cubeta genérica (sin marca): blanca con banda azul y copo de nieve
export const Bucket: React.FC<{full?: boolean; bow?: boolean}> = ({full = true, bow}) => (
  <g>
    <ellipse cx={0} cy={160} rx={170} ry={24} fill="url(#shadow)" />
    {full && <g><At x={-78} y={-150} r={-128} s={0.86}><Drum seed={11} /></At><At x={84} y={-152} r={-48} s={0.86}><Drum seed={4} /></At><At x={6} y={-196} r={-82} s={0.92}><Drum seed={7} /></At>
      <At x={-104} y={-118} s={0.92}><Piece seed={21} /></At><At x={108} y={-116} s={0.9}><Piece seed={32} /></At><At x={-34} y={-136}><Piece seed={9} rx={84} /></At><At x={50} y={-128} s={0.95}><Piece seed={14} /></At></g>}
    <path d="M-168 -108 L-122 142 Q0 176 122 142 L168 -108 Q0 -70 -168 -108Z" fill="url(#bucket)" />
    <path d="M-154 -30 L-133 84 Q0 118 133 84 L154 -30 Q0 6 -154 -30Z" fill="url(#bband)" />
    <path d="M-168 -108 Q0 -70 168 -108 L171 -90 Q0 -50 -171 -90Z" fill="#fff" /><path d="M-171 -90 Q0 -50 171 -90" fill="none" stroke="#a9b5e6" strokeWidth={3} />
    <At x={0} y={42}><circle r={52} fill="#fff" /><Snowflake r={36} c={C.blue} w={7} /></At>
    {bow && <g transform="translate(0 -72)"><path d="M0 0C-60 -52 -98 -30 -84 4C-74 30 -30 22 0 0ZM0 0C60 -52 98 -30 84 4C74 30 30 22 0 0Z" fill="url(#yelg)" stroke="#d89a00" strokeWidth={3} /><circle r={17} fill="#ffc31f" stroke="#d89a00" strokeWidth={3} /></g>}
  </g>
);
export const Steam: React.FC<{t: number; w?: number}> = ({t, w = 90}) => (
  <g stroke="#fff" strokeWidth={11} strokeLinecap="round" fill="none">{[-1, 0, 1].map((k) => { const p = (t * 0.55 + (k + 1) * 0.33) % 1; return <path key={k} d="M0 0q-22 -26 0 -54t0 -54" transform={`translate(${k * w} ${-p * 60})`} opacity={Math.sin(p * Math.PI) * 0.42} />; })}</g>
);
export const Cloche: React.FC = () => (
  <g><path d="M-236 0A236 218 0 0 1 236 0Z" fill="url(#steel)" /><path d="M-180 -40A186 168 0 0 1 -36 -186" stroke="#fff" strokeWidth={20} strokeLinecap="round" fill="none" opacity={0.75} />
    <rect x={-254} y={-10} width={508} height={26} rx={13} fill="#dfe6ff" /><circle cy={-236} r={26} fill="url(#steel)" /><rect x={-14} y={-222} width={28} height={20} fill="#aab6e0" /></g>
);
export const Turkey: React.FC<{plate?: boolean}> = ({plate = true}) => (
  <g>{plate && <g><ellipse cy={78} rx={196} ry={34} fill="#fff" /><ellipse cy={72} rx={160} ry={24} fill="#dbe3ff" />{[-130, -88, 92, 134].map((x, i) => <path key={i} d={blob(40 + i, 38, 22, 12, 0.22)} transform={`translate(${x} 62)`} fill={i % 2 ? '#2fae5f' : '#22c55e'} />)}</g>}
    <At x={-118} y={26} r={158} s={0.62}><g><rect x={60} y={-13} width={90} height={26} rx={12} fill="url(#bone)" /><circle cx={150} r={20} fill="#fff" /><path d={blob(5, 92, 60, 16, 0.02, 0.4)} fill="url(#turk)" /></g></At>
    <path d="M-150 60C-168 -40 -92 -112 4 -112C104 -112 168 -40 146 60Q0 92 -150 60Z" fill="url(#turk)" stroke="#6b3210" strokeWidth={3} />
    <At x={96} y={18} r={-34} s={0.8}><g><rect x={60} y={-13} width={90} height={26} rx={12} fill="url(#bone)" /><circle cx={150} r={20} fill="#fff" /><path d={blob(5, 92, 60, 16, 0.02, 0.4)} fill="url(#turk)" stroke="#6b3210" strokeWidth={3} /></g></At>
    <path d="M-100 -30Q-70 -84 -8 -88" stroke="#ffe2b0" strokeWidth={12} strokeLinecap="round" fill="none" opacity={0.65} /></g>
);
export const X: React.FC<{p: number; r?: number}> = ({p, r = 60}) => (p > 0 && rg('x', -1),
  <g strokeLinecap="round" fill="none"><circle r={r * 1.45} fill={C.pink} opacity={cl(p * 3)} transform={`scale(${back(cl(p * 1.6))})`} />
    <g stroke="#fff" strokeWidth={r * 0.32}><path d={`M${-r * 0.55} ${-r * 0.55}L${r * 0.55} ${r * 0.55}`} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - cl(p * 2 - 0.4)} opacity={p > 0.2 ? 1 : 0} /><path d={`M${r * 0.55} ${-r * 0.55}L${-r * 0.55} ${r * 0.55}`} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - cl(p * 2 - 0.9)} opacity={p > 0.45 ? 1 : 0} /></g></g>
);
export const Check: React.FC<{p: number; r?: number}> = ({p, r = 26}) => (p > 0 && rg('ok', -1),
  <g transform={`scale(${back(cl(p))})`}><circle r={r} fill={C.green} /><path d={`M${-r * 0.42} ${r * 0.04}L${-r * 0.1} ${r * 0.36}L${r * 0.46} ${-r * 0.32}`} stroke="#fff" strokeWidth={r * 0.24} strokeLinecap="round" strokeLinejoin="round" fill="none" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - cl(p * 2 - 0.7)} /></g>
);
export const Rays: React.FC<{t: number; n?: number; r?: number; c?: string; o?: number}> = ({t, n = 14, r = 620, c = C.yel, o = 0.16}) => (
  <g transform={`rotate(${t * 9})`} opacity={o}>{Array.from({length: n}, (_, i) => <path key={i} d={`M0 0L${-r * 0.1} ${-r}L${r * 0.1} ${-r}Z`} fill={c} transform={`rotate(${(i / n) * 360})`} />)}</g>
);
export const Confetti: React.FC<{t: number; s: number; n?: number; sp?: number; seed?: number}> = ({t, s, n = 34, sp = 620, seed = 1}) => { rg('conf', s);
  const e = t - s; if (e < 0 || e > 2) return null; const cs = [C.yel, C.blue2, C.pink, C.green, '#fff'];
  return <g>{Array.from({length: n}, (_, i) => { const a = -Math.PI / 2 + (rnd(i, seed) - 0.5) * 3.4, v = sp * (0.55 + rnd(i, seed + 1) * 0.8), k = 1 - Math.exp(-2.6 * e);
    return <rect key={i} x={-9} y={-6} width={18} height={rnd(i, 3) > 0.5 ? 18 : 10} rx={3} fill={cs[i % 5]} opacity={cl(1.9 - e)} transform={`translate(${Math.cos(a) * v * k * 0.75} ${Math.sin(a) * v * k * 0.75 + 420 * e * e}) rotate(${e * 400 * (rnd(i, 9) - 0.5) + i * 40})`} />; })}</g>;
};
export const Burst: React.FC<{t: number; s: number; r?: number; c?: string; n?: number}> = ({t, s, r = 170, c = C.yel, n = 12}) => {
  const p = pr(t, s, 0.45); if (p <= 0 || p >= 1) return null;
  return <g stroke={c} strokeWidth={10 * (1 - p) + 1} strokeLinecap="round">{Array.from({length: n}, (_, i) => { const a = (i / n) * 6.283; const r1 = r * (0.55 + eo(p) * 0.45), r2 = r * (0.62 + eo(p) * 0.85); return <path key={i} d={`M${Math.cos(a) * r1} ${Math.sin(a) * r1}L${Math.cos(a) * r2} ${Math.sin(a) * r2}`} />; })}</g>;
};
export const Lights: React.FC<{t: number; w: number; n?: number; sag?: number}> = ({t, w, n = 11, sag = 46}) => {
  const y = (u: number) => sag * (1 - Math.pow(2 * ((u * 3) % 1) - 1, 2)); const cs = [C.yel, C.pink, C.blue3, C.green];
  let d = 'M0 0'; for (let i = 1; i <= 60; i++) d += `L${((i / 60) * w).toFixed(1)} ${y(i === 60 ? 0.99999 : i / 60).toFixed(1)}`;
  return <g><path d={d} stroke="#0a0e30" strokeWidth={5} fill="none" />{Array.from({length: n}, (_, i) => { const u = (i + 0.5) / n, on = 0.55 + 0.45 * Math.sin(t * 5 + i * 1.9); return <g key={i} transform={`translate(${u * w} ${y(u) + 4})`}><circle cy={16} r={34} fill={cs[i % 4]} opacity={0.2 * on} /><path d="M-10 6Q-13 34 0 38Q13 34 10 6Z" fill={cs[i % 4]} opacity={0.5 + 0.5 * on} /><rect x={-7} y={-2} width={14} height={10} rx={2} fill="#0a0e30" /></g>; })}</g>;
};
export const Snow: React.FC<{t: number; w: number; h: number; n?: number; seed?: number; o?: number}> = ({t, w, h, n = 50, seed = 0, o = 0.8}) => (
  <g fill="#fff">{Array.from({length: n}, (_, i) => { const v = 60 + rnd(i, seed + 1) * 110; const y = (rnd(i, seed + 2) * h + t * v) % h; const x = (rnd(i, seed + 3) * w + Math.sin(t * 0.9 + i) * 24 + w) % w; return <circle key={i} cx={x} cy={y} r={2 + rnd(i, seed + 4) * 4.5} opacity={o * (0.3 + rnd(i, seed + 5) * 0.7)} />; })}</g>
);

// ---------- personaje ----------
export type Look = {skin?: string; hair: string; coat: string; coat2: string; scarf?: string; hat?: string; style?: 'bob' | 'short' | 'kid'};
export const Person: React.FC<{t: number; look: Look; walk?: number; mood?: number; hold?: number; look2?: number; children?: React.ReactNode; wave?: number}> =
  ({t, look, walk = 0, mood = 1, hold = 0, look2 = 8, children, wave = 0}) => {
    const skin = look.skin ?? '#ffd2ae'; const ph = t * 9; const sw = Math.sin(ph) * 27 * walk; const bob = Math.abs(Math.cos(ph)) * -11 * walk + wob(t, 0.45, 3) * (1 - walk);
    const leg = (a: number, bend: number, c: string) => { const A = (a * Math.PI) / 180, B = ((a - bend) * Math.PI) / 180; const kx = 96 * Math.sin(A), ky = 96 * Math.cos(A), fx = kx + 92 * Math.sin(B), fy = ky + 92 * Math.cos(B); return <g><path d={`M0 0L${kx} ${ky}L${fx} ${fy}`} stroke={c} strokeWidth={46} strokeLinecap="round" strokeLinejoin="round" fill="none" /><g transform={`translate(${fx} ${fy}) rotate(${-(a - bend) * 0.6})`}><path d="M-26 -16h46q36 8 38 38h-84Z" fill="#3a2350" /><rect x={-28} y={18} width={90} height={10} rx={4} fill="#201233" /></g></g>; };
    const arm = (a: number, b: number, c: string) => { const A = (a * Math.PI) / 180, B = (b * Math.PI) / 180; const ex = 80 * Math.sin(A), ey = 80 * Math.cos(A), hx = ex + 78 * Math.sin(B), hy = ey + 78 * Math.cos(B); return <g><path d={`M0 0L${ex} ${ey}L${hx} ${hy}`} stroke={c} strokeWidth={40} strokeLinecap="round" strokeLinejoin="round" fill="none" /><circle cx={hx} cy={hy} r={22} fill={skin} /></g>; };
    const blink = (t * 0.31) % 1 > 0.965 ? 0.12 : 1; const A1 = lerp(-sw * 1.05 + 8, 34, hold), A2 = lerp(sw * 1.05 - 4, 48, hold); const B1 = lerp(A1 + 14, 104, hold), B2 = lerp(A2 + 14, 96, hold);
    return <g>
      <ellipse cy={26} rx={120} ry={18} fill="url(#shadow)" />
      <g transform={`translate(0 ${bob})`}>
        <g transform="translate(-14 -186)">{leg(-sw, sw > 0 ? 12 * walk : 34 * walk, '#232a63')}</g>
        <g transform="translate(16 -186)">{leg(sw, sw < 0 ? 12 * walk : 34 * walk, '#2c3577')}</g>
        <g transform="translate(-52 -372)">{arm(A2, B2, look.coat2)}</g>
        <path d="M-74 -396Q0 -426 74 -396Q104 -282 98 -168Q0 -140 -98 -168Q-104 -282 -74 -396Z" fill={look.coat} /><path d="M4 -408V-152" stroke={look.coat2} strokeWidth={6} />{[-350, -290, -230].map((y) => <circle key={y} cx={24} cy={y} r={8} fill={look.coat2} />)}
        {children}
        <g transform={`translate(54 -372)`}>{wave ? arm(150 + wob(t, 2.2, 14), 172 + wob(t, 2.2, 22), look.coat2) : arm(A1, B1, look.coat2)}</g>
        <g transform={`translate(0 -482) rotate(${wob(t, 0.5, 1.6) + (mood < 0 ? 5 : 0)})`}>
          {look.style !== 'short' && <path d={look.style === 'kid' ? 'M-84 4Q-92 -88 0 -92Q92 -88 84 4Q74 40 60 44H-60Q-76 38 -84 4Z' : 'M-90 0Q-98 -96 0 -98Q98 -96 90 0Q96 70 72 90Q0 104 -72 90Q-96 70 -90 0Z'} fill={look.hair} />}
          <path d="M-72 -14Q-74 74 0 78Q74 74 72 -14Q66 -76 0 -78Q-66 -76 -72 -14Z" fill={skin} />
          <circle cx={-44 + look2} cy={28} r={14} fill="#ff8f8f" opacity={0.5} /><circle cx={48 + look2} cy={28} r={14} fill="#ff8f8f" opacity={0.5} />
          <g fill="#23182f"><ellipse cx={-25 + look2} cy={2} rx={8.5} ry={12 * blink} /><ellipse cx={31 + look2} cy={2} rx={8.5} ry={12 * blink} /></g>
          {blink === 1 && <g fill="#fff"><circle cx={-22 + look2} cy={-3} r={3.4} /><circle cx={34 + look2} cy={-3} r={3.4} /></g>}
          <g stroke={look.hair} strokeWidth={6} strokeLinecap="round" fill="none"><path d={`M${-38 + look2} ${-24 - (mood < 0 ? -2 : 4)}q12 ${mood < 0 ? -10 : -8} 24 ${mood < 0 ? -8 : 0}`} /><path d={`M${20 + look2} ${-24 - (mood < 0 ? 10 : 4)}q12 ${mood < 0 ? 0 : -8} 24 ${mood < 0 ? 8 : 0}`} /></g>
          {mood > 0.5 ? <path d={`M${-16 + look2} 34Q${3 + look2} ${64} ${22 + look2} 34Z`} fill="#8f2440" stroke="#8f2440" strokeWidth={4} strokeLinejoin="round" /> : <path d={`M${-12 + look2} ${mood < 0 ? 50 : 42}Q${3 + look2} ${mood < 0 ? 34 : 48} ${18 + look2} ${mood < 0 ? 50 : 42}`} stroke="#8f2440" strokeWidth={6} fill="none" strokeLinecap="round" />}
          {look.style === 'short' ? <path d="M-78 -8Q-92 -96 -6 -100Q92 -100 78 -8Q70 -44 44 -52Q-20 -40 -58 -52Q-74 -36 -78 -8Z" fill={look.hair} /> : <path d="M-74 -22Q-70 -76 0 -78Q70 -76 74 -22Q40 -52 -8 -48Q-54 -44 -74 -22Z" fill={look.hair} />}
          {look.hat && <g><path d="M-86 -34Q-84 -124 0 -128Q84 -124 86 -34Z" fill={look.hat} /><rect x={-94} y={-52} width={188} height={36} rx={18} fill="#fff" /><circle cy={-134} r={24} fill="#fff" /></g>}
        </g>
        {look.scarf ? <g><path d="M-64 -418Q0 -372 64 -418Q74 -388 58 -376Q0 -346 -58 -376Q-74 -388 -64 -418Z" fill={look.scarf} /><path d="M-46 -384l-14 96q22 12 42 0l10 -86Z" fill={look.scarf} /></g> : <path d="M-30 -414Q0 -388 30 -414L20 -398Q0 -384 -20 -398Z" fill={skin} />}
      </g>
    </g>;
  };
export const Calendar: React.FC<{num: string; month?: string; w?: number; c?: string}> = ({num, month = 'DICIEMBRE', w = 320, c = C.pink}) => (
  <g><rect x={-w / 2 + 8} y={-w * 0.55 + 14} width={w} height={w * 1.12} rx={30} fill="#000" opacity={0.3} /><rect x={-w / 2} y={-w * 0.55} width={w} height={w * 1.12} rx={30} fill="#fff" />
    <path d={`M${-w / 2} ${-w * 0.55 + 30}q0 -30 30 -30h${w - 60}q30 0 30 30v${w * 0.18}h${-w}Z`} fill={c} />
    {[-0.26, 0.26].map((k) => <rect key={k} x={k * w - 8} y={-w * 0.62} width={16} height={w * 0.13} rx={8} fill="#dfe5ff" />)}
    <T y={-w * 0.385} size={w * 0.115} w={700} f="JetBrains Mono" ls={0.04}>{month}</T><T y={w * 0.34} size={w * 0.56} fill="#14162e" ls={-0.06}>{num}</T></g>
);

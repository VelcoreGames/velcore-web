import React from 'react';
import {AbsoluteFill, spring, staticFile, delayRender, continueRender} from 'remotion';
import {Defs2} from './piezas2';
import {At, back, Burst, C, Check, cl, Defs, eio, eo, FPS, lerp, Look, pop, pr, Rays, rnd, shake, Snow, soft, T, wob} from './art';

const wait = delayRender('fuentes');
Promise.all([['Sora', 'Sora.ttf'], ['Roboto', 'Roboto.ttf'], ['JetBrains Mono', 'JetBrainsMono.ttf']].map(([n, f]) => new FontFace(n, `url(${staticFile(f)})`, {weight: '100 900'}).load().then((x) => (document.fonts as unknown as Set<FontFace>).add(x)))).then(() => continueRender(wait));

// ---------- tiempos amarrados a las palabras ----------
export type W = {w: string; k: boolean; s: number};
export type Lines = W[][];
const nz = (w: string) => w.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9%]/g, '');
// q('masa', 2) = segundo en que se dice "masa" por segunda vez
export const cues = (L: Lines) => { const all = L.flat(); return (w: string, n = 1) => { let c = 0; for (const x of all) if (nz(x.w) === nz(w) && ++c === n) return x.s; throw new Error(`No está "${w}" #${n}`); }; };
export type Q = ReturnType<typeof cues>;

// ---------- escena con entrada y salida ----------
type K = 'zoom' | 'left' | 'up' | 'fade';
export const Sc: React.FC<{t: number; a: number; b: number; k?: K; out?: K; children: () => React.ReactNode}> = ({t, a, b, k = 'zoom', out = 'zoom', children}) => {
  const IN = 0.34, OUT = 0.22; if (t < a - 0.12 || t > b + 0.12) return null; a -= 0.12; b -= 0.12;
  const i = a <= 0 ? 1 : eo(pr(t, a, IN)), o = eio(pr(t, b, OUT)); let x = 0, y = 0, s = 1;
  if (k === 'zoom') s *= lerp(0.86, 1, i); if (k === 'left') x += (1 - i) * 520; if (k === 'up') y += (1 - i) * 420;
  if (out === 'zoom') s *= lerp(1, 1.14, o); if (out === 'left') x -= o * 520; if (out === 'up') y -= o * 420;
  return <g opacity={i * (1 - o)} transform={`translate(${540 + x} ${960 + y}) scale(${s}) translate(-540 -960)`}>{children()}</g>;
};
export const roll = (t: number, s: number, to: number, d = 0.55, from = 0) => Math.round(lerp(from, to, eo(pr(t, s, d))));
export const miles = (n: number) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ',');

// ---------- subtítulos ----------
export const Caption: React.FC<{t: number; L: Lines; until: number}> = ({t, L, until}) => {
  const i = L.findIndex((l, k) => t >= l[0].s - 0.06 && t < (k + 1 < L.length ? L[k + 1][0].s : 999) - 0.06);
  if (i < 0 || t > until) return null; const ws = L[i];
  const len = ws.map((w) => w.w).join(' ').length, size = len > 21 ? 68 : len > 18 ? 76 : len > 14 ? 86 : 96;
  const cur = ws.reduce((m, w, k) => (t >= w.s - 0.06 ? k : m), 0);
  return <div style={{position: 'absolute', top: 236, left: 30, right: 30, height: 130, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: size * 0.24, fontFamily: 'Sora', fontWeight: 800, fontSize: size, letterSpacing: '-0.035em', whiteSpace: 'nowrap', opacity: cl((until - t) * 6)}}>
    {ws.map((w, k) => { const p = t < w.s - 0.06 ? 0 : spring({frame: (t - w.s + 0.06) * FPS, fps: FPS, config: {damping: 13, stiffness: 210, mass: 0.5}});
      return <span key={k} style={{display: 'inline-block', color: w.k ? C.yel : k === cur ? '#fff' : '#a9b1d8', opacity: cl(p * 2), transform: `translateY(${(1 - p) * 26}px) scale(${0.82 + p * 0.18})`, textShadow: '0 6px 24px rgba(3,4,20,.75)'}}>{w.w}</span>; })}
  </div>;
};

// ---------- cierre con logo ----------
const End: React.FC<{t: number; s: number; a: string; b: string; hi: string}> = ({t, s, a, b, hi}) => (
  <AbsoluteFill style={{opacity: pr(t, s, 0.22)}}>
    <AbsoluteFill style={{background: 'radial-gradient(70% 45% at 50% 45%,#1d2f9e 0%,#0e1448 45%,#070818 100%)'}} />
    <svg viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0}}><g transform="translate(540 860)"><Rays t={t} r={1500} n={18} c="#5b78ff" o={0.16} /></g><Dust t={t} n={46} /></svg>
    <img src={staticFile('logo.svg')} style={{position: 'absolute', left: 210, top: 640, width: 660, transform: `scale(${0.7 + 0.3 * pop(t, s + 0.05)})`, opacity: pr(t, s + 0.05, 0.2)}} />
    <div style={{position: 'absolute', top: 970, width: 1080, textAlign: 'center', fontFamily: 'Sora', fontWeight: 800, fontSize: 88, lineHeight: 1.08, letterSpacing: '-0.035em', color: '#fff', opacity: pr(t, s + 0.35, 0.25), transform: `translateY(${(1 - soft(t, s + 0.35)) * 40}px)`}}>{a}<br />{b} <span style={{color: C.yel}}>{hi}</span></div>
    <div style={{position: 'absolute', top: 1210, width: 1080, display: 'flex', justifyContent: 'center', transform: `scale(${pop(t, s + 0.75) * (1 + 0.025 * Math.sin((t - s) * 5))})`}}><div style={{background: 'linear-gradient(120deg,#1e3dff,#3d63ff)', color: '#fff', fontFamily: 'Sora', fontWeight: 700, fontSize: 58, padding: '24px 60px', borderRadius: 99, boxShadow: '0 18px 60px rgba(30,61,255,.55)'}}>velcore.com.mx</div></div>
  </AbsoluteFill>
);
export const Dust: React.FC<{t: number; n?: number; seed?: number}> = ({t, n = 30, seed = 2}) => <g fill="#aab8ff">{Array.from({length: n}, (_, i) => <circle key={i} cx={(rnd(i, seed) * 1080 + Math.sin(t * 0.4 + i) * 26 + 1080) % 1080} cy={(rnd(i, seed + 1) * 1920 - t * (8 + rnd(i, seed + 2) * 20) + 19200) % 1920} r={1.6 + rnd(i, seed + 3) * 3} opacity={0.12 + 0.3 * rnd(i, seed + 4)} />)}</g>;

// ---------- marco del video ----------
export const Film: React.FC<{t: number; L: Lines; end: number; tail: [string, string, string]; children: React.ReactNode}> = ({t, L, end, tail, children}) => (
  <AbsoluteFill style={{background: C.bg}}>
    <AbsoluteFill style={{background: `radial-gradient(60% 38% at ${50 + wob(t, 0.05, 10)}% ${48 + wob(t, 0.04, 6)}%,#1a2a8f 0%,#10153a 45%,rgba(7,8,24,0) 100%)`}} />
    <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{position: 'absolute', inset: 0}}><Defs /><Defs2 /><Dust t={t} />{children}</svg>
    <Caption t={t} L={L} until={end} />{t >= end && <End t={t} s={end} a={tail[0]} b={tail[1]} hi={tail[2]} />}
  </AbsoluteFill>
);

// ---------- piezas comunes ----------
export const Tag: React.FC<{text: string}> = ({text}) => { const w = text.length * 15.6 + 60; return <g><rect x={-w / 2} y={-27} width={w} height={54} rx={27} fill="rgba(20,26,68,.92)" stroke="#33409a" strokeWidth={3} /><T y={9} size={25} fill={C.blue3} w={600} f="JetBrains Mono" ls={0}>{text}</T></g>; };
export const Card: React.FC<{w: number; h: number; r?: number; fill?: string; stroke?: string; children?: React.ReactNode}> = ({w, h, r = 40, fill = '#fff', stroke, children}) => <g><rect x={-w / 2 + 8} y={-h / 2 + 18} width={w} height={h} rx={r} fill="#000" opacity={0.32} /><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={r} fill={fill} stroke={stroke} strokeWidth={stroke ? 5 : 0} />{children}</g>;
export const Heart: React.FC<{s?: number; c?: string}> = ({s = 1, c = C.pink}) => <path transform={`scale(${s})`} d="M0 34C-56 -6 -38 -46 -16 -42Q-4 -40 0 -26Q4 -40 16 -42C38 -46 56 -6 0 34Z" fill={c} />;
export const Star: React.FC<{r?: number; c?: string}> = ({r = 40, c = C.yel}) => <path d={Array.from({length: 10}, (_, i) => { const a = -Math.PI / 2 + (i * Math.PI) / 5, k = i % 2 ? r * 0.46 : r; return `${i ? 'L' : 'M'}${(Math.cos(a) * k).toFixed(1)} ${(Math.sin(a) * k).toFixed(1)}`; }).join('') + 'Z'} fill={c} stroke={c} strokeWidth={r * 0.18} strokeLinejoin="round" />;
export const Hearts: React.FC<{t: number; s: number; n?: number; w?: number; h?: number}> = ({t, s, n = 5, w = 220, h = 220}) => <g>{Array.from({length: n}, (_, i) => { const p = pr(t, s + i * 0.15, 1.2); return p > 0 && p < 1 ? <At key={i} x={(rnd(i, 3) - 0.5) * w + wob(t, 0.9, 12, i)} y={-p * h} s={0.9 * back(cl(p * 4))} o={1 - p}><Heart c={i % 2 ? C.pink : C.yel} /></At> : null; })}</g>;
export const Bubble: React.FC<{text: string[]; size?: number; tail?: number; bg?: string; fg?: string}> = ({text, size = 40, tail = -1, bg = '#fff', fg = '#14162e'}) => { const w = Math.max(...text.map((x) => x.length)) * size * 0.57 + size * 1.7, h = text.length * size * 1.2 + size * 1.1; return <g><path d={`M${tail * w * 0.18} ${h / 2 - 8}l${tail * 46} 62l${-tail * 96} -58Z`} fill={bg} /><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={size * 0.95} fill={bg} />{text.map((x, i) => <T key={i} y={-h / 2 + size * 1.36 + i * size * 1.2} size={size} w={700} fill={fg}>{x}</T>)}</g>; };
export const Cursor: React.FC<{x: number; y: number; p: number}> = ({x, y, p}) => <g><circle cx={x} cy={y} r={p * 64} fill="none" stroke="#fff" strokeWidth={6} opacity={p > 0 ? 1 - p : 0} /><path d="M0 0L0 58L15 45L26 70L38 64L27 40L46 38Z" transform={`translate(${x} ${y}) scale(${1.25 - 0.22 * Math.sin(p * Math.PI)})`} fill="#fff" stroke="#14162e" strokeWidth={5} strokeLinejoin="round" /></g>;
export const Phone: React.FC<{w?: number; h?: number; children?: React.ReactNode; id: string; bg?: string}> = ({w = 420, h = 800, children, id, bg = '#0d1238'}) => <g><rect x={-w / 2 - 12} y={-h / 2 - 12 + 22} width={w + 24} height={h + 24} rx={74} fill="#000" opacity={0.4} /><rect x={-w / 2 - 14} y={-h / 2 - 14} width={w + 28} height={h + 28} rx={72} fill="#2b3470" stroke="#6f80e6" strokeWidth={4} /><clipPath id={id}><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={58} /></clipPath><g clipPath={`url(#${id})`}><rect x={-w / 2} y={-h / 2} width={w} height={h} fill={bg} />{children}</g><rect x={-54} y={-h / 2 + 16} width={108} height={28} rx={14} fill="#05071a" /></g>;
export const Box: React.FC = () => <g><path d="M0 -120L120 -62V74L0 136L-120 74V-62Z" fill="url(#blueg)" /><path d="M0 -120L120 -62L0 0L-120 -62Z" fill="#7f97ff" /><path d="M0 0V136L120 74V-62Z" fill="#1631d8" /><path d="M-60 -91L60 -31V20L36 8V-19L-84 -79Z" fill={C.yel} /></g>;
export const Skyline: React.FC<{y: number; seed?: number; t: number; o?: number}> = ({y, seed = 1, t, o = 1}) => (
  <g opacity={o}>{Array.from({length: 15}, (_, i) => { const w = 60 + rnd(i, seed) * 54, h = 120 + rnd(i, seed + 1) * 260, x = i * 76 - 20; return <g key={i}><rect x={x} y={y - h} width={w} height={h + 40} fill={i % 2 ? '#141b52' : '#101645'} />{Array.from({length: 12}, (_, k) => { const cx = x + 12 + (k % 3) * (w - 30) / 2, cy = y - h + 18 + Math.floor(k / 3) * 34; return cy < y - 16 && rnd(i * 13 + k, seed) > 0.42 ? <rect key={k} x={cx} y={cy} width={10} height={14} rx={2} fill={C.yel} opacity={0.35 + 0.35 * Math.sin(t * 0.8 + k + i * 2) ** 2} /> : null; })}</g>; })}</g>
);

// ---------- ventana "Velcore Studio" con 3 servicios ----------
export type Row = [string, string, number, string, React.ReactNode];
export const Studio: React.FC<{t: number; title: string; rows: Row[]; children?: React.ReactNode}> = ({t, title, rows, children}) => (
  <g><circle cx={540} cy={960} r={680} fill="url(#glowB)" />
    <rect x={70} y={474} width={940} height={1040} rx={44} fill="#000" opacity={0.4} /><rect x={70} y={450} width={940} height={1040} rx={44} fill="url(#panelg)" stroke="#3a47a8" strokeWidth={4} />
    {['#ff5f57', '#febc2e', '#28c840'].map((c, i) => <circle key={c} cx={122 + i * 36} cy={502} r={11} fill={c} />)}<T x={540} y={512} size={27} f="Roboto" w={500} fill={C.dim} ls={0}>Velcore Studio</T><path d="M70 548H1010" stroke="#2b3470" strokeWidth={3} />
    <T x={122} y={630} size={50} a="start">{title}</T>{children}
    {rows.map(([n, d, s, c, ic], i) => { const p = soft(t, s - 0.05), y = 1090 + i * 132; return p > 0 ? <At key={n} x={540 + (1 - cl(p)) * 200} y={y} o={cl(p * 1.6)}><rect x={-418} y={-56} width={836} height={112} rx={28} fill="#1b2358" stroke="#3a47a8" strokeWidth={3} /><At x={-350} s={0.9}><rect x={-42} y={-42} width={84} height={84} rx={24} fill={c} />{ic}</At>
      <T x={-280} y={-2} size={42} a="start">{n}</T><T x={-280} y={36} size={26} f="Roboto" w={400} a="start" fill="#b9c2ec" ls={0}>{d}</T><At x={352}><Check p={pr(t, s + 0.28, 0.4)} r={30} /></At></At> : <rect key={n} x={122} y={y - 56} width={836} height={112} rx={28} fill="#1b2358" opacity={0.35} />; })}
  </g>
);
const IS = {stroke: '#fff', strokeWidth: 6, fill: 'none', strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const};
export const IcWeb = <g {...IS}><rect x={-25} y={-21} width={50} height={42} rx={8} /><path d="M-25 -7H25M-13 -14h.1" /></g>;
export const IcSocial = <g {...IS}><path d="M-24 -20H24V12H2L-12 26V12H-24Z" /><path d="M-10 -4h.1M0 -4h.1M10 -4h.1" strokeWidth={8} /></g>;
export const IcAds = <path d="M-24 -8L12 -26V26L-24 8ZM-24 -8V8M-16 10L-10 28M20 -10Q28 0 20 10" {...IS} stroke="#14162e" />;
export const IcBrush = <g {...IS}><path d="M22 -24L-4 4" strokeWidth={9} /><path d="M-6 4Q-22 4 -20 24Q0 26 2 12Z" fill="#fff" /></g>;
export const IcAuto = <g {...IS} stroke="#14162e"><path d="M4 -26L-18 4H0L-4 26L18 -4H0Z" fill="#14162e" /></g>;
export const Lesson: React.FC<{t: number; s: number}> = ({t, s}) => <At x={540} y={490} s={pop(t, s)}><g><rect x={-180} y={-50} width={360} height={100} rx={50} fill={C.yel} /><T y={19} size={54} fill="#14162e" w={700}>La lección</T></g></At>;

// ---------- gente ----------
export const ANA: Look = {hair: '#7a3b1e', coat: '#e23f6d', coat2: '#b92851', style: 'bob'};
export const LUIS: Look = {hair: '#1b1730', coat: '#2f52ff', coat2: '#1c38c9', style: 'short'};
export const SARA: Look = {hair: '#231a33', coat: '#19a05a', coat2: '#107a42', style: 'bob', skin: '#e8b48c'};
export const TEO: Look = {hair: '#231a33', coat: '#ffb52e', coat2: '#dd8d0b', style: 'kid', skin: '#e8b48c'};
export const MIA: Look = {hair: '#c9782f', coat: '#a07bff', coat2: '#7c57e0', style: 'kid'};
export const LEO: Look = {hair: '#4a2b17', coat: '#22c55e', coat2: '#17954a', style: 'short'};
export {Snow, Burst, shake};

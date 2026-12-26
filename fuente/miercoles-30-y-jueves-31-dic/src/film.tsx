import React from 'react';
import {useCurrentFrame} from 'remotion';
import {FPS} from './art';
import {Film, Lines, Sc} from './kit';
const K = ['zoom', 'up', 'left', 'up'] as const;
export type S = [number, React.FC<{t: number}>];
export const mk = (L: Lines, END: number, tail: [string, string, string], sc: S[]): React.FC => { const V: React.FC = () => { const t = useCurrentFrame() / FPS; return <Film t={t} L={L} end={END} tail={tail}>{sc.map(([a, X], i) => <Sc key={i} t={t} a={a} b={i < sc.length - 1 ? sc[i + 1][0] : END + 0.3} k={i === sc.length - 1 ? 'zoom' : K[i % 4]} out={i >= sc.length - 2 ? 'zoom' : K[(i + 1) % 4]}>{() => <X t={t} />}</Sc>)}</Film>; }; (V as unknown as {info: unknown}).info = {END, sc}; return V; };

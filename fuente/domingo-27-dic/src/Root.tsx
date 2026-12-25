import React from 'react';
import {Composition} from 'remotion';
import {Plastilina, LEN as L1} from './plastilina';
import {Resumen, LEN as L2} from './resumen';
import {Broma, LEN as L3} from './broma';
const F = (s: number) => Math.round(s * 30);
export const Root: React.FC = () => <><Composition id="plastilina" component={Plastilina} durationInFrames={F(L1)} fps={30} width={1080} height={1920} /><Composition id="resumen" component={Resumen} durationInFrames={F(L2)} fps={30} width={1080} height={1920} /><Composition id="broma" component={Broma} durationInFrames={F(L3)} fps={30} width={1080} height={1920} /></>;

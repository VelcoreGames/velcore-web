import React from 'react';
import {Composition} from 'remotion';
import {Japon, DUR} from './Video';
export const Root: React.FC = () => <Composition id="Japon" component={Japon} durationInFrames={Math.round(DUR * 30)} fps={30} width={1080} height={1920} />;

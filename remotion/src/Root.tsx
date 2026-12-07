import React from 'react';
import {Composition} from 'remotion';
import {Reel, ReelProps} from './Reel';

const sample: ReelProps = {
  template: 'kinetic', palette: 'emerald',
  hook: ['Biznesi yt punon 9–17.', 'AI yt punon 24/7.'],
  body: {items: [{t: 'AI Agentë', d: 'Përgjigjen klientëve.'}]},
  cta: 'Shkruaj “AI” në DM',
};

export const RemotionRoot: React.FC = () => (
  <Composition id="Reel" component={Reel as any} durationInFrames={450} fps={30} width={1080} height={1920} defaultProps={sample} />
);

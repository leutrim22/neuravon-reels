import React from 'react';
import {AbsoluteFill, Sequence, useCurrentFrame} from 'remotion';
import {Bg, Bug, EndCard, PALETTES} from './brand';
import {Kinetic} from './templates/Kinetic';
import {Chat} from './templates/Chat';
import {Split} from './templates/Split';
import {Orbit} from './templates/Orbit';
import {Countdown} from './templates/Countdown';
import {Terminal} from './templates/Terminal';
import {Showcase} from './templates/Showcase';
import {Poll} from './templates/Poll';
import {Stack} from './templates/Stack';
import {Lingo} from './templates/Lingo';
import {Flow} from './templates/Flow';
import {Sort} from './templates/Sort';
import {Calendar} from './templates/Calendar';

export type Item = {t: string; d?: string; b?: string; img?: string; img2?: string; url?: string; tags?: string[]};
export type ReelProps = {
  template: 'showcase' | 'kinetic' | 'chat' | 'split' | 'orbit' | 'countdown' | 'terminal' | 'poll' | 'stack' | 'lingo' | 'flow' | 'sort' | 'calendar';
  palette: keyof typeof PALETTES;
  hook: string[];            // 1–2 lines, the first 2–3 s
  body: {title?: string; items: Item[]; footer?: string};
  cta: string;               // e.g. 'Shkruaj “AI” në DM'
};
export const CONTENT = 345;  // 11.5 s of content, then 3.5 s end card

const T = {showcase: Showcase, kinetic: Kinetic, chat: Chat, split: Split, orbit: Orbit, countdown: Countdown, terminal: Terminal, poll: Poll, stack: Stack, lingo: Lingo, flow: Flow, sort: Sort, calendar: Calendar};
const BGMODE = {showcase: 'grid', kinetic: 'grid', chat: 'dots', split: 'plain', orbit: 'rays', countdown: 'grid', terminal: 'dots', poll: 'stripes', stack: 'rays', lingo: 'dots', flow: 'grid', sort: 'stripes', calendar: 'dots'} as const;

const Progress: React.FC<{c: string}> = ({c}) => {
  const f = useCurrentFrame();
  return <div style={{position: 'absolute', top: 0, left: 0, height: 8, width: `${(f / 450) * 100}%`, background: c}} />;
};

export const Reel: React.FC<ReelProps> = (props) => {
  const p = PALETTES[props.palette];
  const Tpl = T[props.template];
  return (
    <AbsoluteFill>
      <Bg p={p} mode={BGMODE[props.template]} />
      <Sequence from={0} durationInFrames={CONTENT}>
        <Tpl p={p} hook={props.hook} body={props.body} />
        <Bug p={p} />
      </Sequence>
      <Sequence from={CONTENT}><EndCard cta={props.cta} /></Sequence>
      <Progress c={p.accent} />
    </AbsoluteFill>
  );
};

import React from 'react';
import {AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, Rise, FadeOut, clamp} from '../brand';
import {TplProps} from './types';

const Hook: React.FC<TplProps> = ({p, hook}) => (
  <FadeOut dur={80}><AbsoluteFill style={{justifyContent: 'center', padding: '0 90px', fontFamily: FONT}}>
    <Rise><div style={{display: 'inline-block', background: p.accent, color: p.dark ? '#000' : '#fff', fontSize: 40, fontWeight: 800, padding: '12px 26px', borderRadius: 12, letterSpacing: 4}}>{hook[0]}</div></Rise>
    <Rise delay={14} style={{marginTop: 34}}><div style={{color: p.fg, fontSize: 100, fontWeight: 800, letterSpacing: -3, lineHeight: 1.05}}>{hook[1]}</div></Rise>
  </AbsoluteFill></FadeOut>
);

const Point: React.FC<TplProps & {i: number; n: number; dur: number}> = ({p, body, i, n, dur}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const flip = spring({frame: f, fps, config: {damping: 12, stiffness: 140}});
  const out = interpolate(f, [dur - 8, dur], [1, 0], clamp);
  const it = body.items[i];
  return (
    <AbsoluteFill style={{justifyContent: 'center', padding: '0 90px', fontFamily: FONT, opacity: out}}>
      <div style={{perspective: 1200}}>
        <div style={{transform: `rotateX(${(1 - flip) * 90}deg)`, transformOrigin: 'top', color: p.accent, fontSize: 420, fontWeight: 900, lineHeight: 0.85, letterSpacing: -20}}>{n - i}</div>
      </div>
      <Rise delay={8} style={{marginTop: 40}}><div style={{color: p.fg, fontSize: 82, fontWeight: 800, lineHeight: 1.08, letterSpacing: -2}}>{it.t}</div></Rise>
      {it.d && <Rise delay={16} style={{marginTop: 24}}><div style={{color: p.muted, fontSize: 44, lineHeight: 1.35}}>{it.d}</div></Rise>}
      <div style={{position: 'absolute', bottom: 200, left: 90, right: 90, display: 'flex', gap: 14}}>
        {body.items.map((_, k) => <div key={k} style={{flex: 1, height: 8, borderRadius: 4, background: k <= i ? p.accent : p.line}} />)}
      </div>
    </AbsoluteFill>
  );
};

const Outro: React.FC<TplProps> = ({p, body}) => (
  <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', fontFamily: FONT, textAlign: 'center', padding: '0 90px'}}>
    <Rise from="zoom"><div style={{color: p.fg, fontSize: 84, fontWeight: 800, lineHeight: 1.1}}>{body.footer}</div></Rise>
  </AbsoluteFill>
);

export const Countdown: React.FC<TplProps> = (props) => {
  const n = props.body.items.length; const dur = Math.floor(205 / n);
  return (
    <>
      <Sequence durationInFrames={80}><Hook {...props} /></Sequence>
      {props.body.items.map((_, i) => (
        <Sequence key={i} from={80 + i * dur} durationInFrames={dur}><Point {...props} i={i} n={n} dur={dur} /></Sequence>
      ))}
      <Sequence from={80 + n * dur}><Outro {...props} /></Sequence>
    </>
  );
};

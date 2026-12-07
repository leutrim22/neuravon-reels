import React from 'react';
import {AbsoluteFill, Sequence, interpolate, useCurrentFrame, Easing} from 'remotion';
import {FONT, MONO, Rise, FadeOut, clamp} from '../brand';
import {TplProps} from './types';

const Hook: React.FC<TplProps> = ({p, hook}) => {
  const f = useCurrentFrame();
  const strike = interpolate(f, [38, 52], [0, 100], {...clamp, easing: Easing.out(Easing.cubic)});
  const words = (hook[1] || '').split(' ');
  return (
    <FadeOut dur={100}><AbsoluteFill style={{justifyContent: 'center', padding: '0 90px', fontFamily: FONT}}>
      <Rise><div style={{color: p.muted, fontSize: 64, fontWeight: 600, position: 'relative', display: 'inline-block'}}>
        {hook[0]}<div style={{position: 'absolute', left: 0, top: '52%', height: 6, width: `${strike}%`, background: p.accent}} />
      </div></Rise>
      <div style={{marginTop: 40, display: 'flex', flexWrap: 'wrap', gap: '0 28px'}}>
        {words.map((w, i) => (
          <Rise key={i} delay={50 + i * 6} from="zoom">
            <span style={{color: i === words.length - 1 ? p.accent2 : p.fg, fontSize: 118, fontWeight: 800, letterSpacing: -3, lineHeight: 1.05}}>{w}</span>
          </Rise>
        ))}
      </div>
    </AbsoluteFill></FadeOut>
  );
};

const Cards: React.FC<TplProps> = ({p, body}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{justifyContent: 'center', padding: '0 80px', fontFamily: FONT, gap: 36}}>
      {body.title && <Rise><div style={{color: p.accent, fontSize: 34, fontWeight: 700, letterSpacing: 8}}>{body.title}</div></Rise>}
      {body.items.map((s, i) => {
        const st = 12 + i * 22; const line = interpolate(f, [st, st + 20], [0, 1], clamp);
        return (
          <Rise key={i} delay={st}>
            <div style={{border: `1px solid ${p.line}`, borderRadius: 32, padding: '44px 48px', position: 'relative', overflow: 'hidden',
              background: `linear-gradient(135deg, ${p.bg2}, ${p.card})`}}>
              <div style={{position: 'absolute', left: 0, top: 0, height: 4, width: `${line * 100}%`, background: p.accent}} />
              <div style={{display: 'flex', alignItems: 'baseline', gap: 28}}>
                <span style={{color: p.accent, fontSize: 38, fontWeight: 700, fontFamily: MONO}}>0{i + 1}</span>
                <span style={{color: p.fg, fontSize: 76, fontWeight: 800, letterSpacing: -2}}>{s.t}</span>
              </div>
              {s.d && <div style={{color: p.muted, fontSize: 38, marginTop: 14, marginLeft: 74}}>{s.d}</div>}
            </div>
          </Rise>
        );
      })}
    </AbsoluteFill>
  );
};

export const Kinetic: React.FC<TplProps> = (props) => (
  <>
    <Sequence durationInFrames={100}><Hook {...props} /></Sequence>
    <Sequence from={100}><Cards {...props} /></Sequence>
  </>
);

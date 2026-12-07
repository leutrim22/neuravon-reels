import React from 'react';
import {AbsoluteFill, Sequence, interpolate, useCurrentFrame, Easing} from 'remotion';
import {FONT, Rise, FadeOut, clamp} from '../brand';
import {TplProps} from './types';

const Hook: React.FC<TplProps> = ({p, hook}) => (
  <FadeOut dur={75}><AbsoluteFill style={{justifyContent: 'center', padding: '0 90px', fontFamily: FONT}}>
    <Rise from="left"><div style={{color: p.fg, fontSize: 112, fontWeight: 800, letterSpacing: -3, lineHeight: 1.02}}>{hook[0]}</div></Rise>
    {hook[1] && <Rise delay={16} from="left" style={{marginTop: 24}}><div style={{color: p.accent2, fontSize: 60, fontWeight: 600}}>{hook[1]}</div></Rise>}
  </AbsoluteFill></FadeOut>
);

const Board: React.FC<TplProps> = ({p, body}) => {
  const f = useCurrentFrame();
  // divider sweeps from right edge to centre-left → reveals "after" side
  const x = interpolate(f, [70, 110], [100, 0], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const rows = body.items;
  const col = (after: boolean) => (
    <div style={{position: 'absolute', inset: 0, padding: '0 80px', display: 'flex', flexDirection: 'column', justifyContent: 'center', background: after ? p.bg2 : p.card, fontFamily: FONT}}>
      <div style={{fontSize: 38, fontWeight: 800, letterSpacing: 8, color: after ? p.accent2 : p.muted}}>{after ? (body.title || 'ME NEURAVON') : (body.footer || 'PA NEURAVON')}</div>
      <div style={{marginTop: 60, display: 'flex', flexDirection: 'column', gap: 48}}>
        {rows.map((r, i) => (
          <Rise key={i} delay={after ? 112 + i * 12 : 10 + i * 14}>
            <div style={{display: 'flex', gap: 28, alignItems: 'center'}}>
              <div style={{width: 72, height: 72, borderRadius: 36, flexShrink: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 40, fontWeight: 800,
                background: after ? p.accent : 'transparent', border: after ? 'none' : `3px solid ${p.muted}`, color: after ? (p.dark ? '#000' : '#fff') : p.muted}}>{after ? '✓' : '✕'}</div>
              <div style={{fontSize: 64, fontWeight: 700, lineHeight: 1.15, color: after ? p.fg : p.muted, textDecoration: after ? 'none' : 'line-through', textDecorationColor: p.muted}}>{after ? r.d : r.t}</div>
            </div>
          </Rise>
        ))}
      </div>
    </div>
  );
  return (
    <AbsoluteFill>
      {col(false)}
      <div style={{position: 'absolute', inset: 0, clipPath: `inset(0 0 0 ${x}%)`}}>{col(true)}</div>
      <div style={{position: 'absolute', top: 0, bottom: 0, left: `${x}%`, width: 8, marginLeft: -4, background: p.accent, boxShadow: `0 0 40px ${p.accent}`, opacity: x > 0.5 && x < 99.5 ? 1 : 0}} />
    </AbsoluteFill>
  );
};

export const Split: React.FC<TplProps> = (props) => (
  <>
    <Sequence durationInFrames={75}><Hook {...props} /></Sequence>
    <Sequence from={75}><Board {...props} /></Sequence>
  </>
);

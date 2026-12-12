import React from 'react';
import {AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {FONT, MONO, Rise, FadeOut, clamp} from '../brand';
import {TplProps} from './types';

/* poll – an Instagram-style quiz: question, 3 answer pills appear, each gets ticked in turn and reveals
   what AI/automation does for it, the header flips to the answer, then a one-line takeaway.
   body.title = "question header|answer header", body.footer = "takeaway|small line", items t = option, d = reveal. */

const Hook: React.FC<TplProps> = ({p, hook}) => {
  const f = useCurrentFrame();
  const bar = interpolate(f, [6, 30], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <FadeOut dur={75}><AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', textAlign: 'center', padding: '0 80px', fontFamily: FONT}}>
      <Rise from="zoom"><div style={{display: 'inline-flex', alignItems: 'center', gap: 18, border: `3px solid ${p.accent}`, borderRadius: 100,
        padding: '14px 34px', color: p.accent, fontSize: 38, fontWeight: 800, letterSpacing: 6}}>
        <span style={{width: 18, height: 18, borderRadius: 9, background: p.accent}} />{hook[0]}
      </div></Rise>
      <Rise delay={12} style={{marginTop: 50}}><div style={{color: p.fg, fontSize: 112, fontWeight: 900, letterSpacing: -4, lineHeight: 1.02}}>{hook[1]}</div></Rise>
      <div style={{marginTop: 56, height: 10, width: 520 * bar, borderRadius: 5, background: `linear-gradient(90deg, ${p.accent}, ${p.accent2})`}} />
    </AbsoluteFill></FadeOut>
  );
};

const Check: React.FC<{p: TplProps['p']; on: number}> = ({p, on}) => (
  <div style={{width: 84, height: 84, borderRadius: 42, flexShrink: 0, border: `4px solid ${on > 0.05 ? p.accent : p.line}`,
    background: on > 0.05 ? p.accent : 'transparent', display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${0.8 + 0.2 * on})`}}>
    <svg width={48} height={48} viewBox="0 0 24 24"><path d="M4 12.5 L10 18 L20 6" fill="none" stroke={p.dark ? '#000' : '#fff'} strokeWidth={3.4}
      strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - on} /></svg>
  </div>
);

const Board: React.FC<TplProps & {dur: number}> = ({p, body, dur}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const [q, a] = (body.title || '|').split('|');
  const swap = interpolate(f, [150, 162], [0, 1], clamp);
  const out = interpolate(f, [dur - 8, dur], [1, 0], clamp);
  const letters = ['A', 'B', 'C', 'D'];
  return (
    <AbsoluteFill style={{justifyContent: 'center', padding: '0 70px', fontFamily: FONT, opacity: out}}>
      <div style={{position: 'relative', height: 120, marginBottom: 40}}>
        <div style={{position: 'absolute', color: p.muted, fontSize: 58, fontWeight: 700, opacity: 1 - swap, transform: `translateY(${-swap * 40}px)`}}>{q}</div>
        <div style={{position: 'absolute', color: p.accent, fontSize: 72, fontWeight: 900, letterSpacing: -2, opacity: swap, transform: `translateY(${(1 - swap) * 40}px)`}}>{a}</div>
      </div>
      {body.items.slice(0, 4).map((it, i) => {
        const tk = 60 + i * 28;
        const on = spring({frame: f - tk, fps, config: {damping: 14, stiffness: 160}});
        const fill = interpolate(f, [tk, tk + 18], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
        return (
          <Rise key={i} delay={8 + i * 10} from="left" style={{marginBottom: 30}}>
            <div style={{position: 'relative', overflow: 'hidden', borderRadius: 40, border: `3px solid ${on > 0.05 ? p.accent : p.line}`, background: p.card, padding: '30px 34px'}}>
              <div style={{position: 'absolute', left: 0, top: 0, bottom: 0, width: `${fill * 100}%`, background: `linear-gradient(90deg, ${p.bg2}, transparent)`}} />
              <div style={{position: 'relative', display: 'flex', alignItems: 'center', gap: 28}}>
                <span style={{fontFamily: MONO, color: p.accent, fontSize: 44, fontWeight: 800, width: 50}}>{letters[i]}</span>
                <div style={{flex: 1}}>
                  <div style={{color: p.fg, fontSize: 60, fontWeight: 800, letterSpacing: -1.5, lineHeight: 1.1}}>{it.t}</div>
                  {it.d && <div style={{color: p.accent2, fontSize: 38, fontWeight: 600, marginTop: 8 * on, height: 50 * on, opacity: on, overflow: 'hidden'}}>→ {it.d}</div>}
                </div>
                <Check p={p} on={on} />
              </div>
            </div>
          </Rise>
        );
      })}
    </AbsoluteFill>
  );
};

const Outro: React.FC<TplProps> = ({p, body}) => {
  const [big, small] = (body.footer || '').split('|');
  const words = big.split(' ');
  return (
    <AbsoluteFill style={{justifyContent: 'center', padding: '0 90px', fontFamily: FONT}}>
      <div style={{display: 'flex', flexWrap: 'wrap', gap: '0 26px'}}>
        {words.map((w, i) => (
          <Rise key={i} delay={i * 4} from="up">
            <span style={{color: i >= words.length - 2 ? p.accent : p.fg, fontSize: 108, fontWeight: 900, letterSpacing: -3, lineHeight: 1.06}}>{w}</span>
          </Rise>
        ))}
      </div>
      {small && <Rise delay={18} style={{marginTop: 44}}><div style={{color: p.muted, fontSize: 48, fontWeight: 600}}>{small}</div></Rise>}
    </AbsoluteFill>
  );
};

export const Poll: React.FC<TplProps> = (props) => (
  <>
    <Sequence durationInFrames={75}><Hook {...props} /></Sequence>
    <Sequence from={75} durationInFrames={200}><Board {...props} dur={200} /></Sequence>
    <Sequence from={275}><Outro {...props} /></Sequence>
  </>
);

import React from 'react';
import {AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {FONT, Rise, FadeOut, clamp} from '../brand';
import {TplProps} from './types';

const Hook: React.FC<TplProps> = ({p, hook}) => (
  <FadeOut dur={80}><AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', fontFamily: FONT, textAlign: 'center', padding: '0 80px'}}>
    <Rise from="zoom"><div style={{color: p.accent2, fontSize: 150, fontWeight: 800, letterSpacing: -4, fontVariantNumeric: 'tabular-nums'}}>{hook[0]}</div></Rise>
    <Rise delay={22} style={{marginTop: 20}}><div style={{color: p.fg, fontSize: 70, fontWeight: 700}}>{hook[1]}</div></Rise>
  </AbsoluteFill></FadeOut>
);

const Dots: React.FC<{c: string}> = ({c}) => {
  const f = useCurrentFrame();
  return <div style={{display: 'flex', gap: 10, padding: '26px 30px'}}>{[0, 1, 2].map((i) => (
    <div key={i} style={{width: 16, height: 16, borderRadius: 8, background: c, opacity: 0.35 + 0.65 * Math.abs(Math.sin((f - i * 4) / 5))}} />))}</div>;
};

const Phone: React.FC<TplProps> = ({p, body}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const enter = spring({frame: f, fps, config: {damping: 16}});
  const msgs = body.items; // b: 'me' (customer) or 'ai'
  const gap = 42;
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', fontFamily: FONT}}>
      <div style={{transform: `translateY(${(1 - enter) * 400}px) rotate(${(1 - enter) * 8}deg)`, width: 760, height: 1300, borderRadius: 80,
        background: p.card, border: `3px solid ${p.line}`, boxShadow: `0 60px 160px ${p.bg2}`, overflow: 'hidden', display: 'flex', flexDirection: 'column'}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 22, padding: '60px 44px 30px', borderBottom: `1px solid ${p.line}`}}>
          <div style={{width: 76, height: 76, borderRadius: 38, background: p.accent, display: 'flex', alignItems: 'center', justifyContent: 'center', color: p.dark ? '#000' : '#fff', fontWeight: 800, fontSize: 34}}>AI</div>
          <div><div style={{color: p.fg, fontSize: 36, fontWeight: 700}}>{body.title || 'AI Agent'}</div>
            <div style={{color: p.accent, fontSize: 26}}>● online 24/7</div></div>
        </div>
        <div style={{flex: 1, padding: '40px 36px', display: 'flex', flexDirection: 'column', gap: 26}}>
          {msgs.map((m, i) => {
            const st = 20 + i * gap; const me = m.b === 'me';
            if (f < st - 16) return null;
            const typing = !me && f < st;
            const s = spring({frame: f - st, fps, config: {damping: 14, stiffness: 160}});
            return (
              <div key={i} style={{alignSelf: me ? 'flex-end' : 'flex-start', maxWidth: '82%'}}>
                {typing ? <div style={{background: p.bg2, borderRadius: 34}}><Dots c={p.accent2} /></div> : (
                  <div style={{transform: `scale(${0.6 + 0.4 * s})`, opacity: s, transformOrigin: me ? 'right bottom' : 'left bottom',
                    background: me ? p.accent : p.bg2, color: me ? (p.dark ? '#000' : '#fff') : p.fg, borderRadius: 34,
                    borderBottomRightRadius: me ? 8 : 34, borderBottomLeftRadius: me ? 34 : 8, padding: '24px 32px', fontSize: 34, lineHeight: 1.35, fontWeight: me ? 600 : 500}}>{m.t}</div>)}
              </div>
            );
          })}
        </div>
      </div>
      {body.footer && <Rise delay={20 + msgs.length * gap + 6} style={{position: 'absolute', bottom: 150}}>
        <div style={{background: p.accent, color: p.dark ? '#000' : '#fff', fontSize: 44, fontWeight: 800, padding: '20px 44px', borderRadius: 20}}>{body.footer}</div></Rise>}
    </AbsoluteFill>
  );
};

export const Chat: React.FC<TplProps> = (props) => (
  <>
    <Sequence durationInFrames={80}><Hook {...props} /></Sequence>
    <Sequence from={80}><Phone {...props} /></Sequence>
  </>
);

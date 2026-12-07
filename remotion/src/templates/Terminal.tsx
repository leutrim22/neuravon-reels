import React from 'react';
import {AbsoluteFill, Sequence, interpolate, useCurrentFrame} from 'remotion';
import {FONT, MONO, Rise, FadeOut, clamp} from '../brand';
import {TplProps} from './types';

const Hook: React.FC<TplProps> = ({p, hook}) => {
  const f = useCurrentFrame();
  const full = hook.join('\n');
  const n = Math.floor(interpolate(f, [4, 50], [0, full.length], clamp));
  const lines = full.slice(0, n).split('\n');
  return (
    <FadeOut dur={85}><AbsoluteFill style={{justifyContent: 'center', padding: '0 90px', fontFamily: MONO}}>
      {lines.map((l, i) => <div key={i} style={{color: i ? p.accent2 : p.fg, fontSize: i ? 78 : 92, fontWeight: 700, lineHeight: 1.2}}>{l}{i === lines.length - 1 && f % 20 < 12 && <span style={{color: p.accent}}>▌</span>}</div>)}
    </AbsoluteFill></FadeOut>
  );
};

const Term: React.FC<TplProps> = ({p, body}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{justifyContent: 'center', padding: '0 70px', fontFamily: FONT}}>
      <Rise><div style={{background: p.card, border: `1px solid ${p.line}`, borderRadius: 28, overflow: 'hidden', boxShadow: `0 40px 120px ${p.bg2}`}}>
        <div style={{display: 'flex', gap: 14, padding: '26px 32px', borderBottom: `1px solid ${p.line}`, alignItems: 'center'}}>
          {[p.line, p.line, p.accent].map((c, i) => <div key={i} style={{width: 20, height: 20, borderRadius: 10, background: c}} />)}
          <span style={{marginLeft: 18, color: p.muted, fontFamily: MONO, fontSize: 26}}>{body.title || 'neuravon ~ agent'}</span>
        </div>
        <div style={{padding: '40px 40px 56px', fontFamily: MONO, fontSize: 34, lineHeight: 1.9}}>
          {body.items.map((l, i) => {
            const st = 6 + i * 22; if (f < st) return null;
            const ch = Math.floor(interpolate(f, [st, st + 16], [0, l.t.length], clamp));
            const c = i === 0 ? p.fg : l.b === 'ok' ? p.accent2 : p.muted;
            return <div key={i} style={{color: c, whiteSpace: 'pre-wrap'}}>{l.t.slice(0, ch)}{ch < l.t.length && <span style={{background: p.accent, color: p.accent}}>_</span>}</div>;
          })}
        </div>
      </div></Rise>
      {body.footer && <Rise delay={20 + body.items.length * 22} style={{marginTop: 56, textAlign: 'center'}}>
        <div style={{color: p.fg, fontSize: 60, fontWeight: 800}}>{body.footer}</div></Rise>}
    </AbsoluteFill>
  );
};

export const Terminal: React.FC<TplProps> = (props) => (
  <>
    <Sequence durationInFrames={85}><Hook {...props} /></Sequence>
    <Sequence from={85}><Term {...props} /></Sequence>
  </>
);

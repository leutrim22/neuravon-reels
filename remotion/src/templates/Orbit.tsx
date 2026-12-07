import React from 'react';
import {AbsoluteFill, Img, Sequence, interpolate, staticFile, useCurrentFrame, Easing} from 'remotion';
import {FONT, Rise, FadeOut, clamp} from '../brand';
import {TplProps} from './types';

const Hook: React.FC<TplProps> = ({p, hook}) => {
  const f = useCurrentFrame();
  return (
    <FadeOut dur={75}><AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', fontFamily: FONT, textAlign: 'center'}}>
      {hook.map((h, i) => {
        const o = interpolate(f, [i * 22, i * 22 + 12], [0, 1], clamp);
        const sp = interpolate(f, [i * 22, i * 22 + 30], [40, 0], {...clamp, easing: Easing.out(Easing.cubic)});
        return <div key={i} style={{opacity: o, letterSpacing: sp, color: i ? p.accent2 : p.fg, fontSize: 124, fontWeight: 800, lineHeight: 1.1}}>{h}</div>;
      })}
    </AbsoluteFill></FadeOut>
  );
};

const Carousel: React.FC<TplProps> = ({p, body}) => {
  const f = useCurrentFrame();
  const n = body.items.length;
  const per = 270 / n;                          // frames per card focus
  const pos = interpolate(f, [0, 270], [0, n - 1], clamp);
  const rot = -pos * (360 / n);
  const R = 560;
  const active = Math.round(pos);
  return (
    <AbsoluteFill style={{fontFamily: FONT}}>
      {body.title && <Rise style={{position: 'absolute', top: 260, width: '100%', textAlign: 'center'}}>
        <div style={{color: p.accent, fontSize: 36, fontWeight: 700, letterSpacing: 10}}>{body.title}</div></Rise>}
      <AbsoluteFill style={{perspective: 1800, justifyContent: 'center', alignItems: 'center'}}>
        <div style={{position: 'relative', width: 680, height: 900, transformStyle: 'preserve-3d', transform: `translateZ(${-R}px) rotateY(${rot}deg) rotateX(-6deg)`}}>
          {body.items.map((it, i) => {
            const a = i * (360 / n);
            const on = i === active;
            return (
              <div key={i} style={{position: 'absolute', inset: 0, transform: `rotateY(${a}deg) translateZ(${R}px)`, borderRadius: 48, padding: 56,
                background: `linear-gradient(160deg, ${p.bg2}, ${p.card})`, border: `2px solid ${on ? p.accent : p.line}`, backfaceVisibility: 'hidden',
                display: 'flex', flexDirection: 'column', justifyContent: 'space-between', boxShadow: on ? `0 0 80px ${p.bg2}` : 'none'}}>
                <div style={{color: p.accent, fontSize: 34, fontWeight: 700, letterSpacing: 6}}>{String(i + 1).padStart(2, '0')} / {String(n).padStart(2, '0')}</div>
                {it.img && <div style={{borderRadius: 22, overflow: 'hidden', border: `1px solid ${p.line}`, height: 330, marginTop: 20}}>
                  <Img src={staticFile(it.img)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'top'}} /></div>}
                <div>
                  {it.url && <div style={{color: p.accent2, fontSize: 30, fontWeight: 600, marginBottom: 10}}>🌐 {it.url}</div>}
                  <div style={{color: p.fg, fontSize: it.img ? 76 : 92, fontWeight: 800, letterSpacing: -2, lineHeight: 1}}>{it.t}</div>
                  {it.d && <div style={{color: p.muted, fontSize: 40, marginTop: 24, lineHeight: 1.3}}>{it.d}</div>}
                </div>
                <div style={{height: 6, width: on ? '100%' : '30%', background: p.accent, borderRadius: 3}} />
              </div>
            );
          })}
        </div>
      </AbsoluteFill>
      {body.footer && <Rise delay={240} style={{position: 'absolute', bottom: 170, width: '100%', textAlign: 'center'}}>
        <div style={{color: p.fg, fontSize: 50, fontWeight: 700}}>{body.footer}</div></Rise>}
    </AbsoluteFill>
  );
};

export const Orbit: React.FC<TplProps> = (props) => (
  <>
    <Sequence durationInFrames={75}><Hook {...props} /></Sequence>
    <Sequence from={75}><Carousel {...props} /></Sequence>
  </>
);

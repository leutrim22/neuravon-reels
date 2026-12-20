import React from 'react';
import {AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {FONT, MONO, Rise, FadeOut, clamp} from '../brand';
import {TplProps} from './types';

/* flow – one event triggers a chain: a notification drops in (hook), then a vertical pipeline draws itself,
   a glowing pulse runs down the rail and lights each step card in turn, then a takeaway.
   hook[0] = notification text, hook[1] = big headline; items t/d (3–5); title = rail header; footer = "takeaway|small line" */

const Hook: React.FC<TplProps> = ({p, hook}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const drop = spring({frame: f - 4, fps, config: {damping: 13, stiffness: 140}});
  const ring = Math.sin(f / 2.2) * interpolate(f, [8, 30], [14, 0], clamp);
  return (
    <FadeOut dur={80}><AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', fontFamily: FONT}}>
      <div style={{transform: `translateY(${(1 - drop) * -500}px)`, opacity: drop, width: 900, display: 'flex', alignItems: 'center', gap: 30,
        background: p.card, border: `2px solid ${p.line}`, borderRadius: 40, padding: '34px 40px', boxShadow: `0 40px 120px ${p.bg2}`}}>
        <div style={{width: 96, height: 96, borderRadius: 26, background: p.accent, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `rotate(${ring}deg)`}}>
          <svg width={54} height={54} viewBox="0 0 24 24"><path d="M12 3a6 6 0 0 0-6 6v4l-2 3h16l-2-3V9a6 6 0 0 0-6-6zm-2 15a2 2 0 0 0 4 0" fill="none" stroke={p.dark ? '#000' : '#fff'} strokeWidth={2.2} strokeLinejoin="round" /></svg>
        </div>
        <div>
          <div style={{color: p.muted, fontSize: 28, fontWeight: 600, letterSpacing: 4}}>TANI</div>
          <div style={{color: p.fg, fontSize: 52, fontWeight: 800, letterSpacing: 1}}>{hook[0]}</div>
        </div>
      </div>
      <Rise delay={22} style={{marginTop: 110, width: 900}}>
        <div style={{color: p.fg, fontSize: 118, fontWeight: 900, letterSpacing: -4, lineHeight: 1.0}}>{hook[1]}</div>
      </Rise>
    </AbsoluteFill></FadeOut>
  );
};

const RAIL_X = 150, TOP = 580, GAP = 215;

const Rail: React.FC<TplProps> = ({p, body}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const n = body.items.length;
  const step = 34, first = 22;
  const railLen = (n - 1) * GAP;
  const draw = interpolate(f, [4, first + (n - 1) * step], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const pulseY = TOP + draw * railLen;
  const [take, small] = (body.footer || '').split('|');
  const footAt = first + n * step + 6;
  const lift = interpolate(f, [footAt - 6, footAt + 14], [0, -40], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill style={{fontFamily: FONT, transform: `translateY(${lift}px)`}}>
      {body.title && <Rise delay={0} style={{position: 'absolute', top: 400, left: 90, right: 90}}>
        <div style={{color: p.accent2, fontFamily: MONO, fontSize: 34, fontWeight: 700, letterSpacing: 2}}>{body.title}</div>
      </Rise>}
      {/* rail */}
      <div style={{position: 'absolute', left: RAIL_X - 3, top: TOP, width: 6, height: railLen, background: p.line, borderRadius: 3}} />
      <div style={{position: 'absolute', left: RAIL_X - 3, top: TOP, width: 6, height: draw * railLen, background: `linear-gradient(${p.accent2}, ${p.accent})`, borderRadius: 3, boxShadow: `0 0 30px ${p.accent}`}} />
      {draw > 0 && draw < 1 && <div style={{position: 'absolute', left: RAIL_X - 22, top: pulseY - 22, width: 44, height: 44, borderRadius: 22, background: p.accent2, boxShadow: `0 0 60px 20px ${p.accent}`}} />}
      {body.items.map((it, i) => {
        const at = first + i * step;
        const s = spring({frame: f - at, fps, config: {damping: 16, stiffness: 130}});
        const lit = f >= at;
        const y = TOP + i * GAP;
        return (
          <React.Fragment key={i}>
            <div style={{position: 'absolute', left: RAIL_X - 34, top: y - 34, width: 68, height: 68, borderRadius: 34,
              background: lit ? p.accent : p.card, border: `3px solid ${lit ? p.accent2 : p.line}`, transform: `scale(${0.8 + 0.2 * s})`,
              display: 'flex', alignItems: 'center', justifyContent: 'center', color: p.dark ? '#000' : '#fff', fontFamily: MONO, fontSize: 28, fontWeight: 800,
              boxShadow: lit ? `0 0 40px ${p.accent}` : 'none'}}>
              {lit ? <svg width={34} height={34} viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke={p.dark ? '#000' : '#fff'} strokeWidth={3.2} strokeLinecap="round" strokeLinejoin="round" /></svg> : String(i + 1).padStart(2, '0')}
            </div>
            <div style={{position: 'absolute', left: RAIL_X + 70, top: y - 78, width: 790, opacity: s, transform: `translateX(${(1 - s) * 140}px)`,
              background: p.card, border: `2px solid ${p.line}`, borderLeft: `8px solid ${p.accent}`, borderRadius: 26, padding: '24px 34px'}}>
              <div style={{display: 'flex', alignItems: 'baseline', gap: 18}}>
                <span style={{color: p.accent, fontFamily: MONO, fontSize: 28, fontWeight: 700}}>{String(i + 1).padStart(2, '0')}</span>
                <span style={{color: p.fg, fontSize: 50, fontWeight: 800, letterSpacing: -1}}>{it.t}</span>
              </div>
              {it.d && <div style={{color: p.muted, fontSize: 34, marginTop: 6, marginLeft: 52}}>{it.d}</div>}
            </div>
          </React.Fragment>
        );
      })}
      {take && <Rise delay={footAt} style={{position: 'absolute', top: TOP + railLen + 190, left: 90, right: 90, textAlign: 'center'}}>
        <div style={{color: p.fg, fontSize: 76, fontWeight: 900, letterSpacing: -2, lineHeight: 1.05}}>{take}</div>
        {small && <div style={{color: p.accent2, fontSize: 40, fontWeight: 600, marginTop: 18}}>{small}</div>}
      </Rise>}
    </AbsoluteFill>
  );
};

export const Flow: React.FC<TplProps> = (props) => (
  <>
    <Sequence durationInFrames={80}><Hook {...props} /></Sequence>
    <Sequence from={80}><Rail {...props} /></Sequence>
  </>
);

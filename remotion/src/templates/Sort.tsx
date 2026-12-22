import React from 'react';
import {AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {FONT, MONO, Rise, FadeOut, clamp} from '../brand';
import {TplProps} from './types';

/* sort – inbox triage: incoming messages drop in one by one, a scan line reads each, then the card flies into
   one of two lanes (left = AI handles it, right = goes to the owner) and stacks there with a result tag.
   hook[0] = small label, hook[1] = big question; title = "header|left lane|right lane";
   items: t = message, b = "ai" | "me" (lane), d = result tag; footer = "takeaway|small line" */

const Hook: React.FC<TplProps> = ({p, hook}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const split = spring({frame: f - 30, fps, config: {damping: 15, stiffness: 110}});
  return (
    <FadeOut dur={78}><AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', fontFamily: FONT, textAlign: 'center'}}>
      <Rise from="zoom"><div style={{display: 'flex', gap: 28, alignItems: 'center'}}>
        {['AI', 'TI'].map((w, i) => (
          <div key={w} style={{transform: `translateX(${(i ? 1 : -1) * split * 60}px)`, width: 250, height: 250, borderRadius: 60,
            background: i ? 'transparent' : p.accent, border: `6px solid ${p.accent}`, color: i ? p.accent : (p.dark ? '#000' : '#fff'),
            fontSize: 120, fontWeight: 900, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{w}</div>))}
      </div></Rise>
      <Rise delay={14} style={{marginTop: 70}}><div style={{color: p.accent2, fontFamily: MONO, fontSize: 40, fontWeight: 700, letterSpacing: 6}}>{hook[0]}</div></Rise>
      <Rise delay={24} style={{marginTop: 24, padding: '0 70px'}}><div style={{color: p.fg, fontSize: 96, fontWeight: 900, letterSpacing: -3, lineHeight: 1.02}}>{hook[1]}</div></Rise>
    </AbsoluteFill></FadeOut>
  );
};

const IN_Y = 520, IN_W = 900, LANE_Y = 920, LANE_W = 465, COL = [60, 555], SLOT = 230;

const Board: React.FC<TplProps> = ({p, body}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const [head, left, right] = (body.title || 'Mesazhet|AI|Ti').split('|');
  const [take, small] = (body.footer || '').split('|');
  const first = 18, step = 34;
  const n = body.items.length;
  const footAt = first + n * step + 14;
  const counts = [0, 0];
  const slots = body.items.map((it) => { const l = it.b === 'me' ? 1 : 0; return {l, k: counts[l]++}; });
  const ink = p.dark ? '#000' : '#fff';
  const dim = interpolate(f, [footAt - 4, footAt + 12], [1, 0.1], clamp);
  return (
    <AbsoluteFill style={{fontFamily: FONT}}>
      <Rise style={{position: 'absolute', top: 360, left: 60, right: 60}}>
        <div style={{color: p.muted, fontFamily: MONO, fontSize: 30, fontWeight: 700, letterSpacing: 4}}>{head.toUpperCase()}</div>
      </Rise>
      {/* lanes */}
      {[left, right].map((lab, l) => {
        const done = slots.filter((s, i) => s.l === l && f >= first + i * step + 30).length;
        return (
          <Rise key={l} delay={4 + l * 4} style={{position: 'absolute', left: COL[l], top: LANE_Y - 110, width: LANE_W, opacity: dim}}>
            <div style={{display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '18px 26px', borderRadius: 24,
              background: l ? 'transparent' : p.accent, border: `3px solid ${p.accent}`}}>
              <div style={{color: l ? p.accent : ink, fontSize: 36, fontWeight: 800}}>{lab}</div>
              <div style={{color: l ? p.accent : ink, fontFamily: MONO, fontSize: 34, fontWeight: 800}}>{done}</div>
            </div>
            <div style={{height: 3 * SLOT + 20, marginTop: 14, borderRadius: 30, border: `2px dashed ${p.line}`}} />
          </Rise>
        );
      })}
      {/* cards */}
      {body.items.map((it, i) => {
        const at = first + i * step;
        if (f < at) return null;
        const drop = spring({frame: f - at, fps, config: {damping: 15, stiffness: 150}});
        const scan = interpolate(f, [at + 8, at + 24], [0, 1], clamp);
        const mv = interpolate(f, [at + 26, at + 40], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
        const {l, k} = slots[i];
        const tx = 90 + (COL[l] + 0 - 90) * mv;
        const ty = IN_Y + (LANE_Y + 30 + k * SLOT - IN_Y) * mv - (1 - drop) * 300;
        const w = IN_W + (LANE_W - IN_W) * mv;
        const fs = 46 + (34 - 46) * mv;
        const landed = mv >= 1;
        return (
          <div key={i} style={{position: 'absolute', left: tx, top: ty, width: w, opacity: drop * (landed ? dim : 1), overflow: 'hidden',
            background: p.card, border: `2px solid ${landed ? (l ? p.accent2 : p.accent) : p.line}`, borderRadius: 28,
            padding: `${22 - 6 * mv}px ${30 - 8 * mv}px`, boxShadow: `0 30px 80px ${p.bg}`}}>
            {!landed && scan > 0 && scan < 1 && <div style={{position: 'absolute', left: 0, right: 0, top: `${scan * 100}%`, height: 6,
              background: p.accent2, boxShadow: `0 0 30px 8px ${p.accent}`}} />}
            <div style={{color: p.fg, fontSize: fs, fontWeight: 600, lineHeight: 1.25}}>{it.t}</div>
            {mv > 0.6 && it.d && <div style={{marginTop: 10, color: l ? p.accent2 : p.accent, fontFamily: MONO, fontSize: 27, fontWeight: 700,
              opacity: interpolate(mv, [0.6, 1], [0, 1])}}>{l ? '→ ' : '✓ '}{it.d}</div>}
          </div>
        );
      })}
      {take && <Rise delay={footAt} style={{position: 'absolute', left: 60, right: 60, top: 1180, textAlign: 'center'}}>
        <div style={{display: 'inline-block', background: p.accent, color: ink, fontSize: 66, fontWeight: 900, letterSpacing: -1, lineHeight: 1.12,
          padding: '34px 52px', borderRadius: 30, boxShadow: `0 40px 120px ${p.bg}`}}>{take.split('. ').map((x, j, a) => <div key={j}>{x}{j < a.length - 1 ? '.' : ''}</div>)}</div>
        {small && <div><div style={{marginTop: 24, display: 'inline-block', background: p.bg, color: p.fg, fontSize: 38, fontWeight: 600, padding: '12px 28px', borderRadius: 18}}>{small}</div></div>}
      </Rise>}
    </AbsoluteFill>
  );
};

export const Sort: React.FC<TplProps> = (props) => (
  <>
    <Sequence durationInFrames={80}><Hook {...props} /></Sequence>
    <Sequence from={80}><Board {...props} /></Sequence>
  </>
);

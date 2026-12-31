import React from 'react';
import {AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {FONT, MONO, Rise, FadeOut, clamp} from '../brand';
import {TplProps} from './types';

/* calendar – new-year odometer + tear-off calendar.
   Hook: small label (hook[0]), a giant year whose digits roll from the old year to the new one with a spark burst,
   then the headline (hook[1]). Body: a wall calendar; one page per item (t = headline, d = line, tags[0] = page label),
   each page tears off and falls to reveal the next. Outro: takeaway words + small line.
   body.title = "oldYear|newYear|calendar header", body.footer = "takeaway|small line". */

const H = 168; // digit height

const Digit: React.FC<{from: string; to: string; roll: number; color: string}> = ({from, to, roll, color}) => {
  if (from === to) return <div style={{height: H, lineHeight: `${H}px`, color}}>{to}</div>;
  return (
    <div style={{height: H, overflow: 'hidden'}}>
      <div style={{transform: `translateY(${-roll * H}px)`}}>
        <div style={{height: H, lineHeight: `${H}px`, color}}>{from}</div>
        <div style={{height: H, lineHeight: `${H}px`, color}}>{to}</div>
      </div>
    </div>
  );
};

const Hook: React.FC<TplProps> = ({p, hook, body}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const [y0, y1] = (body.title || '2026|2027|').split('|');
  const roll = spring({frame: f - 30, fps, config: {damping: 12, stiffness: 110}});
  const burst = interpolate(f, [40, 72], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  const sparks = Array.from({length: 22}, (_, i) => i);
  return (
    <FadeOut dur={90}><AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', textAlign: 'center', padding: '0 80px', fontFamily: FONT}}>
      <Rise><div style={{fontFamily: MONO, color: p.accent, fontSize: 36, fontWeight: 700, letterSpacing: 8}}>{hook[0]}</div></Rise>
      <div style={{position: 'relative', marginTop: 40}}>
        <Rise from="zoom" delay={4}>
          <div style={{display: 'flex', fontSize: 230, fontWeight: 900, letterSpacing: -6, fontVariantNumeric: 'tabular-nums'}}>
            {y1.split('').map((d, i) => (
              <Digit key={i} from={y0[i] || d} to={d} roll={roll} color={y0[i] !== d ? p.accent : p.fg} />
            ))}
          </div>
        </Rise>
        {sparks.map((i) => {
          const a = (i / sparks.length) * Math.PI * 2;
          const r = 140 + (i % 3) * 70;
          return <div key={i} style={{position: 'absolute', left: '50%', top: '50%', width: 14, height: 14, borderRadius: 7,
            background: i % 2 ? p.accent : p.accent2, opacity: burst > 0 ? 1 - burst : 0,
            transform: `translate(${Math.cos(a) * r * burst - 7}px, ${Math.sin(a) * r * burst - 7}px) scale(${1 - burst * 0.6})`}} />;
        })}
      </div>
      <Rise delay={44} style={{marginTop: 50}}><div style={{color: p.fg, fontSize: 96, fontWeight: 900, letterSpacing: -3, lineHeight: 1.05}}>{hook[1]}</div></Rise>
    </AbsoluteFill></FadeOut>
  );
};

const Page: React.FC<{p: TplProps['p']; i: number; n: number; it: TplProps['body']['items'][number]; tear: number; y1: string}> = ({p, i, n, it, tear, y1}) => {
  const rot = tear * 32; const drop = tear * tear * 1700;
  return (
    <div style={{position: 'absolute', inset: 0, transformOrigin: '8% 0%', transform: `translateY(${drop}px) rotate(${rot}deg)`,
      opacity: 1 - interpolate(tear, [0.6, 1], [0, 1], clamp), borderRadius: 36, background: p.card, border: `3px solid ${p.line}`,
      overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,0.45)'}}>
      <div style={{background: p.accent, padding: '34px 50px', display: 'flex', justifyContent: 'space-between', alignItems: 'center',
        color: p.dark ? '#000' : '#fff', fontFamily: MONO, fontSize: 34, fontWeight: 800, letterSpacing: 4}}>
        <span>{(it.tags && it.tags[0]) || `${i + 1}`}</span><span>{i + 1}/{n}</span>
      </div>
      <div style={{padding: '40px 56px'}}>
        <div style={{color: p.accent, fontSize: 250, fontWeight: 900, letterSpacing: -10, lineHeight: 1}}>{String(i + 1).padStart(2, '0')}</div>
        <div style={{color: p.muted, fontFamily: MONO, fontSize: 30, letterSpacing: 6, marginTop: 6}}>JANAR {y1}</div>
        <div style={{color: p.fg, fontSize: 74, fontWeight: 900, letterSpacing: -2, lineHeight: 1.08, marginTop: 44}}>{it.t}</div>
        {it.d && <div style={{color: p.accent2, fontSize: 42, fontWeight: 600, lineHeight: 1.3, marginTop: 26}}>{it.d}</div>}
      </div>
    </div>
  );
};

const Board: React.FC<TplProps & {dur: number}> = ({p, body, dur}) => {
  const f = useCurrentFrame();
  const [, y1, header] = (body.title || '||').split('|');
  const items = body.items.slice(0, 4); const n = items.length;
  const per = Math.floor((dur - 10) / n);
  const out = interpolate(f, [dur - 8, dur], [1, 0], clamp);
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', fontFamily: FONT, opacity: out}}>
      <Rise><div style={{color: p.fg, fontSize: 50, fontWeight: 800, letterSpacing: 3, marginBottom: 50, textAlign: 'center'}}>{header}</div></Rise>
      <Rise delay={6} from="zoom">
        <div style={{position: 'relative', width: 880, height: 940}}>
          {/* stack edges */}
          {[2, 1].map((k) => <div key={k} style={{position: 'absolute', inset: 0, transform: `translate(${k * 12}px, ${k * 14}px)`,
            borderRadius: 36, background: p.card, border: `3px solid ${p.line}`, opacity: 0.5}} />)}
          {items.map((it, i) => i).reverse().map((i) => {
            const t0 = per * (i + 1);
            const tear = i === n - 1 ? 0 : interpolate(f, [t0 - 14, t0 + 8], [0, 1], {...clamp, easing: Easing.in(Easing.quad)});
            return <Page key={i} p={p} i={i} n={n} it={items[i]} tear={tear} y1={y1} />;
          })}
          {/* binding rings */}
          {[0, 1, 2, 3, 4].map((k) => <div key={k} style={{position: 'absolute', top: -26, left: 110 + k * 160, width: 28, height: 64,
            borderRadius: 14, background: p.dark ? '#d9d9d9' : '#555', boxShadow: '0 4px 10px rgba(0,0,0,0.4)'}} />)}
        </div>
      </Rise>
    </AbsoluteFill>
  );
};

const Outro: React.FC<TplProps> = ({p, body}) => {
  const [big, small] = (body.footer || '').split('|');
  const words = big.split(' ');
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', textAlign: 'center', padding: '0 90px', fontFamily: FONT}}>
      <div style={{display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: '0 26px'}}>
        {words.map((w, i) => (
          <Rise key={i} delay={i * 4} from="zoom">
            <span style={{color: i >= words.length - 2 ? p.accent : p.fg, fontSize: 104, fontWeight: 900, letterSpacing: -3, lineHeight: 1.08}}>{w}</span>
          </Rise>
        ))}
      </div>
      {small && <Rise delay={20} style={{marginTop: 44}}><div style={{color: p.muted, fontSize: 46, fontWeight: 600}}>{small}</div></Rise>}
    </AbsoluteFill>
  );
};

export const Calendar: React.FC<TplProps> = (props) => (
  <>
    <Sequence durationInFrames={90}><Hook {...props} /></Sequence>
    <Sequence from={90} durationInFrames={195}><Board {...props} dur={195} /></Sequence>
    <Sequence from={285}><Outro {...props} /></Sequence>
  </>
);

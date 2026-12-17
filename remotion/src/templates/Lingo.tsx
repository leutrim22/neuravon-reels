import React from 'react';
import {AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {FONT, MONO, Rise, FadeOut, clamp} from '../brand';
import {TplProps} from './types';

/* lingo – multilingual AI agent: a greeting slot-machine hook, then a language switcher (pills on top) where one
   conversation per language decodes letter by letter (customer left, AI right) and slides away to the next language,
   then a takeaway. items: b = language code (DE/IT/EN), t = customer message, d = AI reply, tags[0] = greeting word,
   tags[1] = language name in Albanian. body.title = small label above the pills, body.footer = "takeaway|small line". */

const GLYPHS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789#%&*+<>/';
const scramble = (s: string, prog: number, f: number) => {
  const n = Math.floor(s.length * prog);
  return s.split('').map((c, i) => {
    if (i < n || c === ' ') return c;
    if (i > n + 6) return '';
    return GLYPHS[(i * 7 + f * 3) % GLYPHS.length];
  }).join('');
};

const Hook: React.FC<TplProps> = ({p, hook, body}) => {
  const f = useCurrentFrame();
  const words = [...body.items.map((it) => it.tags?.[0] || ''), 'Përshëndetje'].filter(Boolean);
  const step = 8;
  const pos = interpolate(f, [4, 4 + step * (words.length - 1)], [0, words.length - 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  return (
    <FadeOut dur={75}><AbsoluteFill style={{justifyContent: 'center', padding: '0 90px', fontFamily: FONT}}>
      <div style={{height: 150, overflow: 'hidden', position: 'relative', borderLeft: `10px solid ${p.accent}`, paddingLeft: 34}}>
        {words.map((w, i) => {
          const y = (i - pos) * 150;
          return <div key={i} style={{position: 'absolute', top: y, left: 44, height: 150, display: 'flex', alignItems: 'center',
            color: i === words.length - 1 ? p.accent : p.fg, fontSize: 112, fontWeight: 900, letterSpacing: -3,
            opacity: 1 - Math.min(1, Math.abs(i - pos))}}>{w}</div>;
        })}
      </div>
      <Rise delay={22} style={{marginTop: 60}}><div style={{color: p.muted, fontSize: 58, fontWeight: 700}}>{hook[0]}</div></Rise>
      <Rise delay={30} style={{marginTop: 18}}><div style={{color: p.fg, fontSize: 96, fontWeight: 900, letterSpacing: -3, lineHeight: 1.04}}>{hook[1]}</div></Rise>
    </AbsoluteFill></FadeOut>
  );
};

const SEG = 66;

const Dots: React.FC<{c: string; f: number}> = ({c, f}) => (
  <div style={{display: 'flex', gap: 12, padding: '10px 4px'}}>
    {[0, 1, 2].map((i) => <div key={i} style={{width: 18, height: 18, borderRadius: 9, background: c, opacity: 0.35 + 0.65 * Math.abs(Math.sin((f + i * 5) / 5))}} />)}
  </div>
);

const Convo: React.FC<TplProps & {i: number}> = ({p, body, i}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const it = body.items[i];
  const inS = spring({frame: f, fps, config: {damping: 16, stiffness: 110}});
  const out = interpolate(f, [SEG - 10, SEG], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
  const last = i === body.items.length - 1;
  const qProg = interpolate(f, [4, 22], [0, 1], clamp);
  const typing = f > 24 && f < 34;
  const aS = spring({frame: f - 34, fps, config: {damping: 15, stiffness: 140}});
  const aProg = interpolate(f, [34, 54], [0, 1], clamp);
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: 0, opacity: last ? 1 : 1 - out,
      transform: `translateY(${(1 - inS) * 160 - (last ? 0 : out * 200)}px)`}}>
      <div style={{color: p.muted, fontSize: 36, fontWeight: 700, letterSpacing: 4, marginBottom: 20}}>KLIENTI · {(it.tags?.[1] || it.b || '').toUpperCase()}</div>
      <div style={{display: 'inline-block', maxWidth: 820, background: p.card, border: `2px solid ${p.line}`, borderRadius: '44px 44px 44px 10px',
        padding: '30px 40px', color: p.fg, fontSize: 64, fontWeight: 700, lineHeight: 1.2, minHeight: 78}}>{scramble(it.t, qProg, f)}</div>
      <div style={{display: 'flex', flexDirection: 'column', alignItems: 'flex-end', marginTop: 80}}>
        <div style={{color: p.accent, fontSize: 36, fontWeight: 800, letterSpacing: 4, marginBottom: 20, opacity: typing || f >= 34 ? 1 : 0}}>AI AGJENTI · {it.b}</div>
        {typing && <div style={{background: p.accent, borderRadius: '44px 44px 10px 44px', padding: '18px 34px'}}><Dots c={p.dark ? '#000' : '#fff'} f={f} /></div>}
        {f >= 34 && <div style={{maxWidth: 840, background: `linear-gradient(135deg, ${p.accent}, ${p.accent2})`, borderRadius: '44px 44px 10px 44px',
          padding: '30px 40px', color: p.dark ? '#120800' : '#fff', fontSize: 64, fontWeight: 800, lineHeight: 1.2,
          transform: `scale(${0.85 + 0.15 * aS})`, transformOrigin: 'right bottom', opacity: aS}}>{scramble(it.d || '', aProg, f)}</div>}
      </div>
    </div>
  );
};

const Switcher: React.FC<TplProps & {dur: number}> = (props) => {
  const {p, body, dur} = props;
  const f = useCurrentFrame();
  const n = body.items.length;
  const active = Math.min(n - 1, Math.floor(f / SEG));
  const slide = interpolate(f, body.items.map((_, i) => i * SEG + 2).flatMap((s) => [s, s + 10]),
    body.items.flatMap((_, i) => [Math.max(0, i - 1), i]), clamp);
  const fade = interpolate(f, [dur - 8, dur], [1, 0], clamp);
  const PW = 200, GAP = 24;
  return (
    <AbsoluteFill style={{padding: '0 80px', fontFamily: FONT, opacity: fade}}>
      <div style={{marginTop: 330}}>
        {body.title && <Rise><div style={{color: p.accent, fontSize: 32, fontWeight: 800, letterSpacing: 7, marginBottom: 30}}>{body.title}</div></Rise>}
        <Rise delay={4}><div style={{position: 'relative', display: 'flex', gap: GAP, height: 110}}>
          <div style={{position: 'absolute', top: 0, left: slide * (PW + GAP), width: PW, height: 110, borderRadius: 55, background: p.accent}} />
          {body.items.map((it, i) => (
            <div key={i} style={{position: 'relative', width: PW, height: 110, borderRadius: 55, border: `3px solid ${i === active ? p.accent : p.line}`,
              display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontSize: 50, fontWeight: 800,
              color: i === active ? (p.dark ? '#120800' : '#fff') : p.muted}}>{it.b}</div>
          ))}
        </div></Rise>
      </div>
      <div style={{position: 'relative', marginTop: 150, height: 1000}}>
        {body.items.map((_, i) => (
          <Sequence key={i} from={i * SEG} durationInFrames={i === n - 1 ? dur - i * SEG : SEG} layout="none">
            <Convo {...props} i={i} />
          </Sequence>
        ))}
      </div>
    </AbsoluteFill>
  );
};

const Outro: React.FC<TplProps> = ({p, body}) => {
  const f = useCurrentFrame();
  const [big, small] = (body.footer || '').split('|');
  const words = big.split(' ');
  const bar = interpolate(f, [14, 40], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill style={{justifyContent: 'center', padding: '0 90px', fontFamily: FONT}}>
      <div style={{display: 'flex', flexWrap: 'wrap', gap: '0 26px'}}>
        {words.map((w, i) => (
          <Rise key={i} delay={i * 4} from="zoom">
            <span style={{color: i >= words.length - 2 ? p.accent : p.fg, fontSize: 112, fontWeight: 900, letterSpacing: -3, lineHeight: 1.06}}>{w}</span>
          </Rise>
        ))}
      </div>
      <div style={{marginTop: 46, height: 8, width: 600 * bar, background: p.accent, borderRadius: 4}} />
      {small && <Rise delay={22} style={{marginTop: 36}}><div style={{color: p.muted, fontSize: 36, fontWeight: 600, fontFamily: MONO}}>{small}</div></Rise>}
    </AbsoluteFill>
  );
};

export const Lingo: React.FC<TplProps> = (props) => {
  const sw = 66 * props.body.items.length + 12;
  return (
    <>
      <Sequence durationInFrames={75}><Hook {...props} /></Sequence>
      <Sequence from={75} durationInFrames={sw}><Switcher {...props} dur={sw} /></Sequence>
      <Sequence from={75 + sw}><Outro {...props} /></Sequence>
    </>
  );
};

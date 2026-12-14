import React from 'react';
import {AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {FONT, MONO, Rise, FadeOut, clamp, Pal} from '../brand';
import {TplProps} from './types';

/* STACK — an exploded 3D website: the page tilts into isometric view, its layers lift apart,
   each layer lights up with one point, then everything snaps back into a finished page.
   items: t/d (3 points, one per lifted layer); title = top label; footer = closing line. */

const ease = Easing.inOut(Easing.cubic);

const Hook: React.FC<TplProps> = ({p, hook}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const o1 = interpolate(f, [0, 12], [0, 1], clamp);
  const y1 = interpolate(f, [0, 18], [-40, 0], {...clamp, easing: Easing.out(Easing.cubic)});
  const s2 = spring({frame: f - 20, fps, config: {damping: 12, stiffness: 110}});
  const depth = Math.round(interpolate(f, [24, 50], [0, 18], clamp));
  const shadow = Array.from({length: depth}, (_, i) => `${i + 1}px ${i + 1}px 0 ${i % 2 ? p.bg2 : p.line}`).join(', ');
  return (
    <FadeOut dur={75}><AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', fontFamily: FONT, textAlign: 'center', padding: '0 70px'}}>
      <div style={{opacity: o1, transform: `translateY(${y1}px)`, color: p.fg, fontSize: 82, fontWeight: 700, lineHeight: 1.12}}>{hook[0]}</div>
      {hook[1] && <div style={{marginTop: 50, perspective: 1200}}>
        <div style={{opacity: s2, transform: `scale(${0.6 + 0.4 * s2}) rotateX(${(1 - s2) * 70}deg) rotateY(${Math.sin(f / 14) * 8}deg)`,
          color: p.accent, fontSize: 176, fontWeight: 900, letterSpacing: -4, lineHeight: 1, textShadow: shadow}}>{hook[1]}</div>
      </div>}
    </AbsoluteFill></FadeOut>
  );
};

const Bar: React.FC<{w: number | string; h?: number; c: string; mt?: number}> = ({w, h = 18, c, mt = 0}) =>
  <div style={{width: w, height: h, borderRadius: h / 2, background: c, marginTop: mt}} />;

/* Layer artwork — abstract page parts, no fake brand names or text */
const LayerArt: React.FC<{i: number; p: Pal; f: number}> = ({i, p, f}) => {
  if (i === 0) return ( // browser frame
    <div style={{position: 'absolute', inset: 0, padding: 26}}>
      <div style={{display: 'flex', gap: 12, alignItems: 'center'}}>
        {[p.accent, p.accent2, p.muted].map((c, k) => <div key={k} style={{width: 20, height: 20, borderRadius: 10, background: c, opacity: 0.8}} />)}
        <div style={{flex: 1, height: 30, borderRadius: 15, background: p.line, marginLeft: 20}} />
      </div>
      <div style={{position: 'absolute', left: 26, right: 26, bottom: 26, display: 'flex', justifyContent: 'space-between'}}>
        <Bar w={140} c={p.line} /><Bar w={90} c={p.line} /><Bar w={120} c={p.line} />
      </div>
    </div>);
  if (i === 1) return ( // hero with a 3D sphere
    <div style={{position: 'absolute', inset: 0, padding: '60px 44px', display: 'flex', alignItems: 'center', gap: 40}}>
      <div style={{flex: 1}}><Bar w="90%" h={30} c={p.fg} /><Bar w="70%" h={30} c={p.fg} mt={16} /><Bar w="55%" c={p.muted} mt={26} />
        <div style={{marginTop: 34, width: 170, height: 56, borderRadius: 28, background: p.accent}} /></div>
      <div style={{width: 250, height: 250, borderRadius: '50%',
        background: `radial-gradient(circle at ${35 + Math.sin(f / 15) * 12}% ${32 + Math.cos(f / 15) * 10}%, ${p.accent2} 0%, ${p.accent} 35%, ${p.bg2} 75%, ${p.bg} 100%)`,
        boxShadow: `0 30px 60px rgba(0,0,0,0.5)`}} />
    </div>);
  if (i === 2) return ( // card grid with motion
    <div style={{position: 'absolute', inset: 0, padding: 44, display: 'flex', gap: 26, alignItems: 'center'}}>
      {[0, 1, 2].map((k) => (
        <div key={k} style={{flex: 1, height: 300, borderRadius: 26, background: p.bg2, border: `2px solid ${p.line}`, padding: 24,
          transform: `translateY(${Math.sin(f / 10 + k * 1.4) * 14}px)`}}>
          <div style={{height: 120, borderRadius: 18, background: `linear-gradient(135deg, ${p.accent}, ${p.bg2})`, opacity: 0.85}} />
          <Bar w="80%" c={p.fg} mt={24} /><Bar w="55%" h={14} c={p.muted} mt={14} />
        </div>))}
    </div>);
  return ( // phone frame = works on every screen
    <div style={{position: 'absolute', inset: 0, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 60}}>
      <div style={{width: 210, height: 400, borderRadius: 40, border: `6px solid ${p.fg}`, padding: 18, background: p.bg}}>
        <div style={{height: 150, borderRadius: 20, background: `radial-gradient(circle at 40% 35%, ${p.accent2}, ${p.accent} 45%, ${p.bg2})`}} />
        <Bar w="85%" c={p.fg} mt={20} /><Bar w="60%" h={14} c={p.muted} mt={12} />
        <div style={{marginTop: 26, height: 44, borderRadius: 22, background: p.accent}} />
      </div>
      <div style={{width: 300, height: 220, borderRadius: 24, border: `6px solid ${p.fg}`, padding: 16, background: p.bg}}>
        <div style={{height: 100, borderRadius: 14, background: `linear-gradient(135deg, ${p.accent}, ${p.bg2})`}} />
        <Bar w="75%" c={p.fg} mt={16} /><Bar w="50%" h={14} c={p.muted} mt={10} />
      </div>
    </div>);
};

const Scene: React.FC<TplProps> = ({p, body}) => {
  const f = useCurrentFrame();
  const items = body.items.slice(0, 3);
  const n = items.length;
  // timeline (frames inside this 270-frame scene)
  const tilt = interpolate(f, [8, 48, 222, 250], [0, 1, 1, 0], {...clamp, easing: ease});
  const gap = interpolate(f, [30, 70, 218, 246], [0, 150, 150, 0], {...clamp, easing: ease});
  const spin = interpolate(f, [0, 270], [-8, 8]);
  const per = 50; const start = 72;
  const active = f >= start && f < start + n * per ? Math.floor((f - start) / per) : -1;
  const listOut = interpolate(f, [218, 232], [1, 0], clamp);
  const W = 820, H = 600;
  return (
    <AbsoluteFill style={{fontFamily: FONT}}>
      {body.title && <Rise style={{position: 'absolute', top: 230, width: '100%', textAlign: 'center'}}>
        <div style={{color: p.accent, fontFamily: MONO, fontSize: 34, fontWeight: 700, letterSpacing: 12}}>{body.title}</div></Rise>}
      {/* the exploded page */}
      <div style={{position: 'absolute', top: 360, left: 0, right: 0, height: 860, perspective: 2400, display: 'flex', justifyContent: 'center', alignItems: 'center'}}>
        <div style={{position: 'relative', width: W, height: H, transformStyle: 'preserve-3d',
          transform: `translateY(${tilt * 120}px) rotateX(${tilt * 58}deg) rotateZ(${tilt * (-32 + spin)}deg) scale(${1 - tilt * 0.12})`}}>
          {[0, 1, 2, 3].map((i) => {
            const lit = active === i - 1;
            const fadeIn = i === 0 ? 1 : interpolate(f, [24 + i * 6, 40 + i * 6], [0, 1], clamp);
            const flatHide = i === 0 ? 1 : interpolate(tilt, [0, 0.3], [i === 1 ? 0.6 : 0, 1], clamp);
            return (
              <div key={i} style={{position: 'absolute', inset: 0, borderRadius: 30, transform: `translateZ(${i * gap}px)`,
                background: i === 0 ? p.card : `rgba(${p.dark ? '255,255,255' : '0,0,0'},${lit ? 0.07 : 0.03})`,
                border: `3px solid ${lit ? p.accent : p.line}`, opacity: fadeIn * flatHide,
                boxShadow: lit ? `0 0 90px ${p.accent}66, inset 0 0 40px ${p.accent}22` : (i === 0 ? '0 60px 120px rgba(0,0,0,0.6)' : 'none')}}>
                <LayerArt i={i} p={p} f={f} />
              </div>);
          })}
        </div>
      </div>
      {/* the points, one per lifted layer */}
      <div style={{position: 'absolute', left: 80, right: 80, top: 1290, opacity: listOut}}>
        {items.map((it, i) => {
          const o = interpolate(f, [start + i * per, start + i * per + 12], [0, 1], clamp);
          const x = interpolate(f, [start + i * per, start + i * per + 16], [-80, 0], {...clamp, easing: Easing.out(Easing.cubic)});
          const on = active === i;
          return (
            <div key={i} style={{opacity: o * (on || active === -1 ? 1 : 0.45), transform: `translateX(${x}px)`, display: 'flex', alignItems: 'baseline', gap: 30,
              padding: '22px 0', borderBottom: `2px solid ${p.line}`}}>
              <div style={{color: p.accent, fontFamily: MONO, fontSize: 34, fontWeight: 700, width: 70}}>L{i + 1}</div>
              <div>
                <div style={{color: p.fg, fontSize: 64, fontWeight: 800, letterSpacing: -1, lineHeight: 1.05}}>{it.t}</div>
                {it.d && <div style={{color: p.muted, fontSize: 38, marginTop: 8}}>{it.d}</div>}
              </div>
            </div>);
        })}
      </div>
      {body.footer && <Rise delay={236} style={{position: 'absolute', top: 1390, width: '100%', textAlign: 'center', padding: '0 80px'}}>
        <div style={{color: p.fg, fontSize: 70, fontWeight: 800, lineHeight: 1.15}}>{body.footer.split('|')[0]}</div>
        {body.footer.split('|')[1] && <div style={{color: p.accent2, fontSize: 42, fontWeight: 500, marginTop: 20}}>{body.footer.split('|')[1]}</div>}
      </Rise>}
    </AbsoluteFill>
  );
};

export const Stack: React.FC<TplProps> = (props) => (
  <>
    <Sequence durationInFrames={75}><Hook {...props} /></Sequence>
    <Sequence from={75}><Scene {...props} /></Sequence>
  </>
);

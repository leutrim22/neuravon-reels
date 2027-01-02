import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';

export const FONT = 'Inter, "Helvetica Neue", Arial, sans-serif';
export const MONO = '"JetBrains Mono", Menlo, monospace';
export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

export type Pal = {bg: string; bg2: string; fg: string; muted: string; accent: string; accent2: string; card: string; line: string; dark: boolean};
export const PALETTES: Record<string, Pal> = {
  emerald: {bg: '#050806', bg2: '#0B2A1F', fg: '#FFFFFF', muted: '#8A9A92', accent: '#10B981', accent2: '#34D399', card: '#0A1410', line: '#1C3A2E', dark: true},
  arctic:  {bg: '#03090D', bg2: '#06283A', fg: '#F2FBFF', muted: '#86A5B3', accent: '#38D6FF', accent2: '#9BE9FF', card: '#08161E', line: '#16394A', dark: true},
  ember:   {bg: '#0C0705', bg2: '#3A1608', fg: '#FFF6EF', muted: '#B09484', accent: '#FF8A3D', accent2: '#FFB98A', card: '#1A0F0A', line: '#4A2A18', dark: true},
  violet:  {bg: '#08050F', bg2: '#2A1250', fg: '#F7F2FF', muted: '#A396C2', accent: '#B57BFF', accent2: '#DABDFF', card: '#140C24', line: '#3A2763', dark: true},
  crimson: {bg: '#0A0507', bg2: '#3D0A16', fg: '#FFF4F6', muted: '#B08C94', accent: '#FF5468', accent2: '#FF9AA6', card: '#1A0B0F', line: '#4E1E28', dark: true},
  gold:    {bg: '#09090A', bg2: '#2C2414', fg: '#F4EEE4', muted: '#A39A8B', accent: '#D4AF6A', accent2: '#EBD3A2', card: '#161412', line: '#3E3526', dark: true},
  lime:    {bg: '#070A04', bg2: '#1F2A08', fg: '#F8FFE8', muted: '#9AA586', accent: '#C5F23A', accent2: '#E2FF8A', card: '#10150A', line: '#2F3A16', dark: true},
  rose:    {bg: '#0B0509', bg2: '#3A0D2E', fg: '#FFF3FA', muted: '#B391A6', accent: '#FF4FB8', accent2: '#FF9BD6', card: '#1A0B15', line: '#4A1D3D', dark: true},
  cobalt:  {bg: '#04060F', bg2: '#0F1F5C', fg: '#F3F6FF', muted: '#8E9AC0', accent: '#4D7CFF', accent2: '#AFC3FF', card: '#0A1024', line: '#1F2D60', dark: true},
  midnight: {bg: '#05060C', bg2: '#1C1848', fg: '#FFF9EC', muted: '#A09CB8', accent: '#F7C948', accent2: '#FFE29A', card: '#0E0E1E', line: '#2C2A52', dark: true},
  frost:   {bg: '#EEF3FA', bg2: '#D3E0F3', fg: '#0B1324', muted: '#56627A', accent: '#2F5BEA', accent2: '#1B3FB8', card: '#FFFFFF', line: '#C3D0E4', dark: false},
  ivory:   {bg: '#F2EDE4', bg2: '#E3DACB', fg: '#121211', muted: '#6E685F', accent: '#0F6B4E', accent2: '#1A4D3C', card: '#FBF8F2', line: '#CFC6B6', dark: false},
};

/* Background: grid drift + glow, style varies per template */
export const Bg: React.FC<{p: Pal; mode?: 'grid' | 'dots' | 'rays' | 'stripes' | 'plain'}> = ({p, mode = 'grid'}) => {
  const f = useCurrentFrame();
  const shift = (f * 0.6) % 90;
  const gy = interpolate(f, [0, 450], [650, 1250]);
  const lineC = p.dark ? 'rgba(255,255,255,0.045)' : 'rgba(0,0,0,0.06)';
  const pattern =
    mode === 'grid' ? {backgroundImage: `linear-gradient(${lineC} 1px, transparent 1px), linear-gradient(90deg, ${lineC} 1px, transparent 1px)`, backgroundSize: '90px 90px', backgroundPosition: `0 ${shift}px`}
    : mode === 'dots' ? {backgroundImage: `radial-gradient(${lineC.replace('0.045', '0.12').replace('0.06', '0.14')} 2px, transparent 2px)`, backgroundSize: '48px 48px', backgroundPosition: `${shift / 2}px 0`}
    : mode === 'rays' ? {background: `conic-gradient(from ${f * 0.3}deg at 50% 40%, transparent 0deg, ${p.bg2} 20deg, transparent 40deg, transparent 90deg, ${p.bg2} 110deg, transparent 130deg, transparent 200deg, ${p.bg2} 220deg, transparent 240deg)`, opacity: 0.5}
    : mode === 'stripes' ? {backgroundImage: `repeating-linear-gradient(135deg, ${lineC} 0px, ${lineC} 2px, transparent 2px, transparent 64px)`, backgroundPosition: `${shift}px 0`}
    : {};
  return (
    <AbsoluteFill style={{backgroundColor: p.bg, overflow: 'hidden'}}>
      <AbsoluteFill style={pattern as React.CSSProperties} />
      <div style={{position: 'absolute', left: -160, top: gy - 700, width: 1400, height: 1400, borderRadius: '50%',
        background: `radial-gradient(circle, ${p.bg2} 0%, transparent 65%)`, opacity: p.dark ? 0.9 : 0.7}} />
      {p.dark && <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 45%, rgba(0,0,0,0.8) 100%)'}} />}
    </AbsoluteFill>
  );
};

export const Rise: React.FC<{delay?: number; children: React.ReactNode; style?: React.CSSProperties; from?: 'up' | 'left' | 'zoom'}> = ({delay = 0, children, style, from = 'up'}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - delay, fps, config: {damping: 18, stiffness: 120}});
  const tr = from === 'up' ? `translateY(${(1 - s) * 60}px)` : from === 'left' ? `translateX(${(1 - s) * -120}px)` : `scale(${0.7 + 0.3 * s})`;
  return <div style={{opacity: s, transform: tr, filter: `blur(${(1 - s) * 8}px)`, ...style}}>{children}</div>;
};

export const FadeOut: React.FC<{children: React.ReactNode; dur: number}> = ({children, dur}) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{opacity: interpolate(f, [dur - 8, dur], [1, 0], clamp)}}>{children}</AbsoluteFill>;
};

/* The NEURAVON mark — identical on every reel: white N, emerald dot. Never recolored. */
export const Logo: React.FC<{size: number; progress: number}> = ({size, progress}) => {
  const draw = interpolate(progress, [0, 0.7], [1, 0], clamp);
  const dot = interpolate(progress, [0.6, 1], [0, 1], clamp);
  return (
    <svg width={size} height={size} viewBox="0 0 100 100">
      <path d="M22 82 V22 L70 82 V40" fill="none" stroke="#FFFFFF" strokeWidth={13} strokeLinecap="square"
        pathLength={1} strokeDasharray={1} strokeDashoffset={draw} />
      <circle cx={70} cy={22} r={8 * dot} fill="#10B981" />
      <circle cx={70} cy={22} r={16 * dot} fill="#10B981" opacity={0.25 * dot} />
    </svg>
  );
};

/* Small top-left brand bug during the content */
export const Bug: React.FC<{p: Pal}> = ({p}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [10, 25], [0, 1], clamp);
  return (
    <div style={{position: 'absolute', top: 90, left: 80, display: 'flex', alignItems: 'center', gap: 16, opacity: o * 0.9, fontFamily: FONT}}>
      <div style={{background: '#050806', borderRadius: 14, padding: 6, display: 'flex'}}><Logo size={44} progress={1} /></div>
      <span style={{color: p.fg, fontSize: 26, fontWeight: 700, letterSpacing: 6}}>NEURAVON</span>
    </div>
  );
};

/* End card — always black, always the same layout. Only the CTA line changes. */
export const EndCard: React.FC<{cta: string}> = ({cta}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const p = interpolate(f, [0, 34], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const scale = spring({frame: f, fps, config: {damping: 14}, from: 0.8, to: 1});
  const fadeIn = interpolate(f, [0, 8], [0, 1], clamp);
  return (
    <AbsoluteFill style={{backgroundColor: '#050806', opacity: fadeIn, justifyContent: 'center', alignItems: 'center', fontFamily: FONT}}>
      <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 42%, #0B2A1F 0%, #050806 60%)'}} />
      <div style={{transform: `scale(${scale * (1 + Math.sin(f / 6) * 0.03)})`}}><Logo size={300} progress={p} /></div>
      <Rise delay={24} style={{marginTop: 40}}><div style={{color: '#fff', fontSize: 104, fontWeight: 800, letterSpacing: 18, marginRight: -18}}>NEURAVON</div></Rise>
      <Rise delay={36} style={{marginTop: 18}}><div style={{color: '#34D399', fontSize: 44, fontWeight: 500}}>Intelligence, engineered.</div></Rise>
      <Rise delay={52} style={{marginTop: 110}}>
        <div style={{border: '2px solid #10B981', borderRadius: 100, padding: '22px 52px', color: '#fff', fontSize: 40, fontWeight: 600}}>{cta} → @neuravonlabs</div>
      </Rise>
    </AbsoluteFill>
  );
};

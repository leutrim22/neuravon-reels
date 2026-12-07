import React from 'react';
import {AbsoluteFill, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {FONT, Rise, FadeOut, clamp} from '../brand';
import {TplProps} from './types';

/* One real website: hook → real screenshot in a browser frame with its real domain → features */
const Hook: React.FC<TplProps> = ({p, hook}) => (
  <FadeOut dur={75}><AbsoluteFill style={{justifyContent: 'center', padding: '0 90px', fontFamily: FONT}}>
    <Rise><div style={{color: p.accent, fontSize: 36, fontWeight: 700, letterSpacing: 10}}>{hook[0]}</div></Rise>
    <Rise delay={10} style={{marginTop: 24}}><div style={{color: p.fg, fontSize: 112, fontWeight: 800, letterSpacing: -3, lineHeight: 1.02}}>{hook[1]}</div></Rise>
  </AbsoluteFill></FadeOut>
);

export const Browser: React.FC<{p: any; img: string; img2?: string; url: string; width: number; local: number}> = ({p, img, img2, url, width, local}) => {
  const h = width * 499 / 800;
  const swap = img2 ? interpolate(local, [120, 140], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)}) : 0;
  const zoom = interpolate(local, [0, 260], [1.0, 1.08]);
  return (
    <div style={{width, borderRadius: 28, overflow: 'hidden', background: p.dark ? '#111' : '#fff', border: `2px solid ${p.line}`, boxShadow: `0 50px 140px rgba(0,0,0,0.55), 0 0 0 1px ${p.line}`}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 12, padding: '20px 24px', background: p.dark ? '#1A1A1C' : '#EEE'}}>
        {['#FF5F57', '#FEBC2E', '#28C840'].map((c) => <div key={c} style={{width: 18, height: 18, borderRadius: 9, background: c}} />)}
        <div style={{flex: 1, marginLeft: 18, background: p.dark ? '#0C0C0E' : '#fff', borderRadius: 14, padding: '10px 22px', fontFamily: FONT, fontSize: 30, color: p.dark ? '#E8E8E8' : '#222', display: 'flex', gap: 12, alignItems: 'center'}}>
          <span style={{color: '#28C840', fontSize: 26}}>🔒</span>{url}
        </div>
      </div>
      <div style={{position: 'relative', width, height: h, overflow: 'hidden'}}>
        <Img src={staticFile(img)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${zoom}) translateY(${-swap * 100}%)`, transformOrigin: 'top center'}} />
        {img2 && <Img src={staticFile(img2)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${zoom}) translateY(${(1 - swap) * 100}%)`, transformOrigin: 'top center'}} />}
      </div>
    </div>
  );
};

const Site: React.FC<TplProps> = ({p, body}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const it = body.items[0];
  const enter = spring({frame: f, fps, config: {damping: 18, stiffness: 80}});
  const tilt = interpolate(enter, [0, 1], [28, 4]);
  return (
    <AbsoluteFill style={{alignItems: 'center', fontFamily: FONT}}>
      <div style={{marginTop: 300, perspective: 2000}}>
        <div style={{transform: `rotateX(${tilt}deg) translateY(${(1 - enter) * 300}px)`, opacity: enter, transformOrigin: 'center bottom'}}>
          <Browser p={p} img={it.img!} img2={it.img2} url={it.url!} width={960} local={f} />
        </div>
      </div>
      <div style={{width: 920, marginTop: 70}}>
        <Rise delay={20}><div style={{color: p.fg, fontSize: 92, fontWeight: 800, letterSpacing: -2}}>{it.t}</div></Rise>
        {it.d && <Rise delay={30} style={{marginTop: 12}}><div style={{color: p.muted, fontSize: 42, lineHeight: 1.3}}>{it.d}</div></Rise>}
        <div style={{display: 'flex', flexWrap: 'wrap', gap: 18, marginTop: 40}}>
          {(it.tags || []).map((t, i) => (
            <Rise key={i} delay={60 + i * 14} from="zoom">
              <div style={{border: `2px solid ${p.accent}`, color: p.accent2, borderRadius: 100, padding: '14px 30px', fontSize: 34, fontWeight: 600}}>{t}</div>
            </Rise>
          ))}
        </div>
        <Rise delay={150} style={{marginTop: 50}}>
          <div style={{display: 'inline-flex', alignItems: 'center', gap: 16, background: p.accent, color: p.dark ? '#000' : '#fff', borderRadius: 18, padding: '18px 34px', fontSize: 42, fontWeight: 800}}>
            🌐 {it.url}
          </div>
        </Rise>
      </div>
    </AbsoluteFill>
  );
};

export const Showcase: React.FC<TplProps> = (props) => (
  <>
    <Sequence durationInFrames={75}><Hook {...props} /></Sequence>
    <Sequence from={75}><Site {...props} /></Sequence>
  </>
);

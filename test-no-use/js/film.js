// "It's no use + -ing": the whole film as data (vertical 1080×1920).
// A pupil's literal translation in pale chalk is wiped with one pass; the native pattern is written in the same
// place, its fixed part ("no use") in the accent chalk; the rule goes under it.
// Units: world = the board's slate (x 0…6400, y 0…1700). Everything is written on the front-left panel (layer 'FL'),
// which never slides in this film.
import { clamp, lerp, eio } from '/core/lib.js';
import { Stroke, catmull } from './chalk.js';
import { writeLatin, latinWidth } from './hand.js';

// voice-over (vo/, edge-tts): lengths from vo/dur.json; the picture is timed to the voice
export const VO = { v1: 2.272, v2: 2.306, v3: 1.853, v4: 1.461, v5: 3.315, v6: 1.83 };
export const SUB = {
  v1: 'Türkçede “ağlamanın faydası yok” deriz.',
  v2: 'Çoğumuz bunu kelimesi kelimesine çeviririz.',
  v3: 'Ama İngilizler böyle söylemez.',
  v4: 'It’s no use crying.',
  v5: 'Kalıp şu: no use + fiilin -ing hâli.',
  v6: 'Bir şeyin boşuna olduğunu anlatır.',
};
export const needOf = txt => Math.max(1.5, [...txt].filter(c => !/\s/.test(c)).length / 15 + 1.5);

export function build(W = 1080, H = 1920) {
  const S = [], TX = [], EV = [], SUBS = [], T = {};
  const add = (arr, phase = 'pre') => { arr.forEach(s => { s.layer = 'FL'; s.phase = phase; S.push(s); }); return arr; };
  const text = (id, txt, strokes, t1 = 1e9, pad = 10) => {
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    for (const s of strokes) for (const [x, y] of s.pts) { x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y); }
    TX.push({ id, text: txt, layer: 'FL', box: [x0 - pad, y0 - pad, x1 + pad, y1 + pad], t0: strokes[0].t0, t1 });
  };
  const line = (pts, o, t0, dur) => { const s = new Stroke(pts, { kind: 'write', taper: .2, taperLen: .2, land: .6, skip: .14, endSpecks: true, specks: .6, ...o }); s.t0 = t0; s.t1 = t0 + dur; return s; };

  // a run of Latin in parts [{txt, color}]; the apostrophe (missing from the EMS fonts) is a short chalk tick
  const font = o => (o.hand === 'child' ? 'child' : 'main');
  const APOS = .34;
  const width = (parts, cap, o = {}) => parts.reduce((a, p) => a + [...p.txt].reduce((b, c) => b + (c === "'" ? cap * APOS : latinWidth(c, cap, font(o))), 0), 0);
  const write = (parts, x, by, cap, t, o = {}) => {
    const out = []; let X = x;
    for (const p of parts) {
      for (const seg of p.txt.split(/(')/)) {
        if (!seg) continue;
        if (seg === "'") {
          const sl = o.hand === 'child' ? .1 : .14;
          const st = line([[X + cap * (.17 + sl), by - cap * 1.02], [X + cap * .15, by - cap * .7]], { w: cap * (o.hand === 'child' ? .075 : .068), color: p.color || o.color, taper: .35 }, t + .01, .06);
          out.push(st); t = st.t1 + .01; X += cap * APOS; continue;
        }
        const s = writeLatin(seg, X, by, cap, t, { ...o, color: p.color || o.color });
        out.push(...s); t = s.end; X = s.x;
      }
    }
    out.end = t; out.x = X; return out;
  };
  // centred on cx, scaled down if wider than maxW
  const fit = (parts, cap, maxW, o) => Math.min(cap, cap * maxW / width(parts, cap, o));
  const centred = (parts, cx, by, cap, t, o = {}) => write(parts, cx - width(parts, cap, o) / 2, by, cap, t, o);

  // a voice line and its subtitle (held at least 1.8 s and the spoken line + 0.6 s)
  const vo = (id, t) => {
    EV.push({ t, type: 'vo', id });
    const end = t + VO[id], t0 = t - .08, t1 = Math.max(end + .3, t0 + 1.8);
    SUBS.push({ id, t0, t1, tr: SUB[id] });
    EV.push({ t: +t0.toFixed(3), type: 'sub', t1: +t1.toFixed(3), tr: SUB[id] });
    T[id] = end; return end;
  };

  const CX = 2300, MAXW = 1480, Y1 = 640, Y2 = 920, YR = 1270;

  // ───────── 1 · the pupil's literal attempt (pale chalk, a child's hand), written from the first frame
  const kid = { hand: 'child', color: 'kid', lspeed: 34 };
  const P1 = [{ txt: "It's not useful" }], P2 = [{ txt: 'to cry.' }];
  const capK = fit(P1, 150, MAXW, kid);
  const k1 = add(centred(P1, CX, Y1, capK, .15, { ...kid, seed: 3 }));
  const k2 = add(centred(P2, CX, Y2, capK, k1.end + .12, { ...kid, seed: 4 }));
  vo('v1', .35);
  vo('v2', T.v1 + .38);
  T.kidEnd = k2.end;

  // ───────── 2 · the one wipe (same frame: judgement), under "Ama İngilizler böyle söylemez."
  vo('v3', T.v2 + .35);
  T.wipe0 = Math.max(T.v3 - VO.v3 + .55, T.kidEnd + 2.9); T.wipe1 = T.wipe0 + .8;
  EV.push({ t: T.wipe0, type: 'wipe', d: .8 });
  // one continuous pass, back and forth over the whole of the pupil's writing (its powder specks included)
  let bx0 = 1e9, by0 = 1e9, bx1 = -1e9, by1 = -1e9;
  for (const st of [...k1, ...k2]) for (const [x, y] of st.pts) { bx0 = Math.min(bx0, x); by0 = Math.min(by0, y); bx1 = Math.max(bx1, x); by1 = Math.max(by1, y); }
  const x0 = bx0 - 140, x1 = bx1 + 140, ya = by0 + 60, yc = by1 - 50, yb = (ya + yc) / 2;
  const WP = [[x0, ya], [lerp(x0, x1, .5), ya + 15], [x1, ya + 5], [x1 + 70, (ya + yb) / 2], [x1, yb], [lerp(x0, x1, .5), yb + 10], [x0 - 20, yb + 5], [x0 - 80, (yb + yc) / 2], [x0, yc], [lerp(x0, x1, .5), yc + 10], [x1, yc]];
  const wipe = { t0: T.wipe0, t1: T.wipe1, w: 340, path: catmull(WP, 12) };
  [k1, k2].forEach(a => a.forEach(s => s.wiped = true));
  text('kid', "It's not useful to cry.", [...k1, ...k2], T.wipe0 + .3);

  // ───────── 3 · the pattern, in the same place: "no use" in the accent chalk, then -ing underlined
  const tch = { lspeed: 46 };
  const A1 = [{ txt: "It's " }, { txt: 'no use', color: 'orange' }], A2 = [{ txt: 'crying.' }];
  const capA = fit(A1, 175, 1300, tch);
  T.ans = T.wipe1 + .12;
  const a1 = add(centred(A1, CX, Y1, capA, T.ans, { ...tch, seed: 11 }), 'post');
  vo('v4', Math.max(T.v3 + .4, a1.end - .7));
  const a2x = CX - width(A2, capA, tch) / 2;
  const a2 = add(write(A2, a2x, Y2, capA, a1.end + .1, { ...tch, seed: 12 }), 'post');
  text('ans', "It's no use crying.", [...a1, ...a2]);
  const ux0 = a2x + width([{ txt: 'cry' }], capA, tch) - capA * .05, ux1 = a2x + width([{ txt: 'crying' }], capA, tch) - capA * .05;
  T.ul = a2.end + .15;
  add([line([[ux0, Y2 + capA * .55], [ux1, Y2 + capA * .5]], { w: 8, color: 'white', taper: .1 }, T.ul, .22)], 'post');
  EV.push({ t: T.ul + .22, type: 'pluck', n: 0 });

  // ───────── 4 · the rule under it: no use + V-ing
  vo('v5', Math.max(T.v4 + .45, T.ul + .3));
  const R = [{ txt: 'no use', color: 'orange' }, { txt: ' + V-ing' }];
  const capR = fit(R, 115, 1200, tch);
  T.rule = T.v5 - VO.v5 + 1.1;
  const r = add(centred(R, CX, YR, capR, T.rule, { ...tch, seed: 21 }), 'post');
  text('rule', 'no use + V-ing', r);
  EV.push({ t: r.end, type: 'pluck', n: 1 });
  vo('v6', T.v5 + .35);
  T.end = T.v6 + 2.6;
  EV.push({ t: T.v6 + .5, type: 'pluck', n: 2 }, { t: T.end - 1.4, type: 'bell' });
  T.DUR = +T.end.toFixed(2);

  // ───────── camera: keys [t, cx, cy, s] (s for a 1920-wide frame); eased between keys
  const MED = [2420, 760, .95], CLOSE = [CX, 790, 1.3], RULE = [CX + 40, 900, 1.02];
  const shots = [
    { t0: 0, keys: [[0, ...MED], [T.wipe1 + .6, MED[0] - 20, MED[1] + 10, MED[2] * 1.04], [T.ans + 1.0, ...CLOSE], [T.rule - .5, CLOSE[0], CLOSE[1] + 15, CLOSE[2] * 1.02], [T.rule + .4, ...RULE], [T.DUR, RULE[0], RULE[1] + 10, RULE[2] * .96]] },
  ];
  const camAt = tt => {
    const K = shots[0].keys; let k = 0; while (k + 1 < K.length - 1 && tt > K[k + 1][0]) k++;
    const a = K[k], b = K[Math.min(K.length - 1, k + 1)], u = b[0] > a[0] ? eio(clamp((tt - a[0]) / (b[0] - a[0]))) : 1;
    return { cx: lerp(a[1], b[1], u), cy: lerp(a[2], b[2], u), s: lerp(a[3], b[3], u), shot: 0 };
  };
  // chalk events for the sound: every stroke, with its length, colour and where it sits across the frame
  for (const st of S) {
    if (st.t1 <= 0 || st.t0 >= T.DUR) continue;
    const c = camAt((st.t0 + st.t1) / 2), p = st.at(st.len / 2), sx = (p[0] - c.cx) * c.s / 1920 * 2;
    EV.push({ t: +st.t0.toFixed(3), type: 'chalk', d: +(st.t1 - st.t0).toFixed(3), len: Math.round(st.len * c.s), color: st.color, pan: +clamp(sx * .6, -.5, .5).toFixed(2), big: 0 });
  }
  EV.sort((a, b) => a.t - b.t);
  T.back0 = 1e9;
  return { S, TX, EV, SUBS, T, wet: null, wipe, slideX: () => 0, camAt, shots, DUR: T.DUR, G1: null, G2: null, SMALL: [] };
}

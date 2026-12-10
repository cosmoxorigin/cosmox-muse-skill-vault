import React from 'react';
import { makeRoom, Box, S3, pts } from '../room';
import { RoomShell, WallLight, FloorShadow } from '../furnish';
import { WallTexture, RoomCorners, Glow, LightVeil, Dust } from '../light';
import { Stars, Moon, DuskSky, Skyline, Sun, Haze } from '../kit';

// The night train compartment: a sleeper berth under a big window, the upper berth and luggage rack above it,
// a ceiling fan, a warm wall light, a door ajar onto the corridor. The window shows the night outside — dark
// fields, a moon, and tower lights passing as the train moves (their x drifts with t).
// `dusk` puts a low orange sun in the window instead of the moon (the title cards).
export const TRAIN = makeRoom({ x: 980, y: 500 }, { x0: 480, x1: 1440, y0: 330, y1: 745 }, 3.4);

/** A point on top of the lower berth (the mattress), for sitting or lying. */
export const berthTop = (u: number, w = 0.5) => TRAIN.P(u, 0.74, w);
/** Hips + scale for sitting on the lower berth's edge, profile to the window. */
export const berthSit = (u = 0.35, w = 0.5) => {
  const p = berthTop(u, w);
  return { x: p.x, y: p.y, scale: (0.62 * 422 * TRAIN.s(w)) / 378 };
};
/** Hips for lying along the berth (head toward the window, +78deg about the hips lays the body flat). */
export const berthLie = (u = 0.38, w = 0.45) => berthTop(u, w);

const WIN = { x0: 760, x1: 1180, y0: 390, y1: 560 };

/** The world outside the window: night fields, the moon, and tower lights passing left with t. */
const NightOutside: React.FC<{ t: number; dusk?: boolean }> = ({ t, dusk = false }) => {
  const poles: React.ReactNode[] = [];
  for (let i = 0; i < 5; i++) {
    const x = WIN.x0 + (((i * 137 - t * 3.2) % 640) + 640) % 640;
    const blink = 0.4 + 0.6 * Math.abs(Math.sin((t + i * 9) / 6));
    poles.push(
      <g key={i}>
        <path d={`M ${x} ${WIN.y1} L ${x} ${WIN.y0 + 96}`} stroke="#0E1420" strokeWidth={7} />
        <path d={`M ${x - 22} ${WIN.y0 + 96} L ${x + 22} ${WIN.y0 + 96}`} stroke="#0E1420" strokeWidth={6} />
        <circle cx={x} cy={WIN.y0 + 92} r={6} fill="#FF5A4A" opacity={blink} />
        <circle cx={x} cy={WIN.y0 + 92} r={14} fill="#FF5A4A" opacity={blink * 0.25} />
      </g>,
    );
  }
  return (
    <g>
      {dusk ? (
        <g>
          <rect x={WIN.x0} y={WIN.y0} width={WIN.x1 - WIN.x0} height={WIN.y1 - WIN.y0} fill="#3A2438" />
          <rect x={WIN.x0} y={WIN.y0} width={WIN.x1 - WIN.x0} height={120} fill="#E8734A" opacity={0.85} />
          <rect x={WIN.x0} y={WIN.y0 + 60} width={WIN.x1 - WIN.x0} height={70} fill="#B85A6A" opacity={0.6} />
          <circle cx={1010} cy={WIN.y0 + 108} r={30} fill="#FFD9A0" />
          <circle cx={1010} cy={WIN.y0 + 108} r={52} fill="#FFB46A" opacity={0.35} />
        </g>
      ) : (
        <g>
          <rect x={WIN.x0} y={WIN.y0} width={WIN.x1 - WIN.x0} height={WIN.y1 - WIN.y0} fill="#0E1626" />
          <Stars seed={5} x0={WIN.x0} y0={WIN.y0} w={WIN.x1 - WIN.x0} h={130} t={t} n={26} o={0.9} />
          <Moon x={1085} y={WIN.y0 + 52} r={24} bloom={0.7} />
        </g>
      )}
      {/* dark fields rushing past, and the far tree line */}
      <path d={`M ${WIN.x0} ${WIN.y1 - 46} L ${WIN.x1} ${WIN.y1 - 58} L ${WIN.x1} ${WIN.y1} L ${WIN.x0} ${WIN.y1} Z`} fill={dusk ? '#241A2E' : '#0A1220'} />
      <path d={`M ${WIN.x0} ${WIN.y1 - 46} L ${WIN.x1} ${WIN.y1 - 58}`} stroke="#1C2C44" strokeWidth={3} />
      {[0, 1, 2, 3, 4, 5].map((i) => {
        const x = WIN.x0 + (((i * 97 - t * 3.2) % 560) + 560) % 560;
        return <path key={i} d={`M ${x} ${WIN.y1 - 44} q 10 -22 20 0 q 8 -14 16 0 L ${x + 36} ${WIN.y1 - 40} Z`} fill="#060A14" />;
      })}
      {poles}
      {/* the window's own reflection streaks */}
      <path d={`M ${WIN.x0 + 40} ${WIN.y0} L ${WIN.x0 + 90} ${WIN.y1}`} stroke="#FFFFFF" strokeWidth={5} opacity={0.05} />
      <path d={`M ${WIN.x0 + 150} ${WIN.y0} L ${WIN.x0 + 200} ${WIN.y1}`} stroke="#FFFFFF" strokeWidth={4} opacity={0.04} />
    </g>
  );
};

export const Train: React.FC<{ t: number; id?: string; veil?: number; dusk?: boolean }> = ({ t, id = 'tr', veil = 0.42, dusk = false }) => {
  const r = TRAIN;
  const { P, Q } = r;
  const lamp = P(0, 0.3, 0.55);
  const berthF = P(0.36, 0.76, 0.55);
  return (
    <g>
      <defs>
        <linearGradient id={`${id}L`} gradientUnits="userSpaceOnUse" x1={480} y1={0} x2={-200} y2={0}>
          <stop offset="0%" stopColor="#000" stopOpacity={0} />
          <stop offset="100%" stopColor="#000" stopOpacity={0.5} />
        </linearGradient>
        <linearGradient id={`${id}R`} gradientUnits="userSpaceOnUse" x1={1440} y1={0} x2={2160} y2={0}>
          <stop offset="0%" stopColor="#000" stopOpacity={0} />
          <stop offset="100%" stopColor="#000" stopOpacity={0.5} />
        </linearGradient>
      </defs>
      <RoomShell r={r} id={`${id}sh`} floor="boards" />
      <rect x={480} y={330} width={960} height={415} fill={S3.wall} />
      <WallTexture rect={[480, 330, 960, 415]} />
      <RoomCorners x0={480} x1={1440} y0={330} y1={745} />
      {/* skirting and crown */}
      <rect x={480} y={731} width={960} height={14} fill={S3.trim} />
      <path d="M 480 332 L 1440 332" stroke="#2A2331" strokeWidth={5} />
      {/* the window, its frame and curtains */}
      <NightOutside t={t} dusk={dusk} />
      <g fill="#1E1824">
        <rect x={WIN.x0 - 12} y={WIN.y0 - 12} width={504} height={14} />
        <rect x={WIN.x0 - 12} y={WIN.y1} width={504} height={12} />
        <rect x={WIN.x0 - 12} y={WIN.y0 - 12} width={14} height={244} />
        <rect x={WIN.x1 - 2} y={WIN.y0 - 12} width={14} height={244} />
        <rect x={970} y={WIN.y0} width={10} height={WIN.y1 - WIN.y0} />
        <rect x={WIN.x0} y={WIN.y0 + 104} width={WIN.x1 - WIN.x0} height={8} />
      </g>
      <path d={`M ${WIN.x0 - 12} ${WIN.y1 + 12} L ${WIN.x1 + 12} ${WIN.y1 + 12}`} stroke={dusk ? S3.warm : '#A9C6FF'} strokeWidth={2} opacity={0.5} />
      {[
        { x: 698, flip: 1 },
        { x: 1180, flip: -1 },
      ].map((c, i) => (
        <g key={`cu${i}`}>
          <path d={`M ${c.x} 386 L ${c.x + 62} 386 L ${c.x + 56} 570 Q ${c.x + 31} 578 ${c.x + 4} 570 Z`} fill="#4E2F42" />
          {[0.25, 0.55, 0.85].map((k, j) => (
            <rect key={j} x={c.x + 62 * k - 4} y={388} width={8} height={182} fill={j % 2 ? '#40263A' : '#5E3A50'} opacity={0.8} />
          ))}
          <rect x={c.flip > 0 ? c.x + 58 : c.x} y={388} width={4} height={182} fill={dusk ? S3.warm : '#A9C6FF'} opacity={0.45} />
        </g>
      ))}
      <rect x={690} y={384} width={550} height={8} rx={4} fill="#1A1420" />
      {/* a bottle and a book on the far end of the lower berth */}
      {(() => {
        const b = P(0.12, 0.74, 0.3);
        return (
          <g>
            <rect x={b.x - 10} y={b.y - 44} width={20} height={44} rx={6} fill="#2F6E8A" />
            <rect x={b.x - 10} y={b.y - 30} width={20} height={10} fill="#9FC0FF" opacity={0.5} />
            <rect x={b.x - 6} y={b.y - 52} width={12} height={8} rx={2} fill="#1C2A3A" />
          </g>
        );
      })()}
      {(() => {
        const b = P(0.22, 0.74, 0.3);
        return (
          <g>
            <rect x={b.x - 34} y={b.y - 12} width={68} height={12} rx={2} fill="#7A4A4A" />
            <rect x={b.x - 30} y={b.y - 22} width={60} height={10} rx={2} fill="#4A5A7A" />
          </g>
        );
      })()}
      {/* the upper berth, with a rolled blanket and a bag (below the window, above the lower berth) */}
      <Box r={r} u={[0.05, 0.68]} v={[0.58, 0.7]} w={[0.04, 0.34]} front="#3A2E33" top="#4A3A40" side="#2A2126" />
      <polygon points={Q([[0.06, 0.56, 0.34], [0.67, 0.56, 0.34], [0.67, 0.58, 0.34], [0.06, 0.58, 0.34]])} fill="#5A6AA0" />
      <polygon points={Q([[0.06, 0.58, 0.34], [0.67, 0.58, 0.34], [0.67, 0.7, 0.34], [0.06, 0.7, 0.34]])} fill="#52629A" />
      {(() => {
        const b = P(0.58, 0.56, 0.2);
        return (
          <g>
            <ellipse cx={b.x} cy={b.y + 2} rx={34} ry={8} fill="#000" opacity={0.3} />
            <rect x={b.x - 30} y={b.y - 34} width={60} height={34} rx={10} fill="#6A4A3A" />
            <path d={`M ${b.x - 30} ${b.y - 18} L ${b.x + 30} ${b.y - 18}`} stroke="#4A3226" strokeWidth={3} />
          </g>
        );
      })()}
      {/* the luggage rack near the ceiling, with a bag */}
      <Box r={r} u={[0.7, 0.98]} v={[0.12, 0.2]} w={[0.05, 0.28]} front="#2E2A33" top="#3E3844" side="#241F28" rim />
      {(() => {
        const b = P(0.84, 0.12, 0.16);
        return (
          <g>
            <rect x={b.x - 44} y={b.y - 40} width={88} height={40} rx={12} fill="#3A3446" />
            <path d={`M ${b.x - 16} ${b.y - 40} q 16 -16 32 0`} stroke="#3A3446" strokeWidth={7} fill="none" />
          </g>
        );
      })()}
      {/* the lower berth: base, mattress, pillow, blanket */}
      <FloorShadow r={r} u={[0.05, 0.68]} w={[0.04, 0.58]} />
      <Box r={r} u={[0.05, 0.68]} v={[0.78, 0.98]} w={[0.04, 0.55]} front="#4A3430" top="#5B4038" side="#33231F" />
      <polygon points={Q([[0.05, 0.74, 0.04], [0.68, 0.74, 0.04], [0.68, 0.78, 0.55], [0.05, 0.78, 0.55]])} fill="#C9B89A" />
      <polygon points={Q([[0.05, 0.74, 0.04], [0.68, 0.74, 0.04], [0.68, 0.74, 0.55], [0.05, 0.74, 0.55]])} fill="#D9C8AA" />
      {/* pillow at the window end */}
      {(() => {
        const a = P(0.56, 0.74, 0.3);
        const b = P(0.68, 0.74, 0.3);
        return <polygon points={pts([a, b, { x: b.x, y: b.y + 26 }, { x: a.x, y: a.y + 26 }])} fill="#EFE6D2" />;
      })()}
      {/* blanket, folded at the foot */}
      <polygon points={Q([[0.05, 0.74, 0.3], [0.2, 0.74, 0.3], [0.2, 0.78, 0.55], [0.05, 0.78, 0.55]])} fill="#5A6AA0" />
      <polygon points={Q([[0.05, 0.74, 0.3], [0.2, 0.74, 0.3], [0.2, 0.74, 0.55], [0.05, 0.74, 0.55]])} fill="#6A7AB0" />
      {/* the rug and slippers on the floor */}
      <polygon points={Q([[0.18, 1, 0.6], [0.82, 1, 0.6], [0.82, 1, 0.95], [0.18, 1, 0.95]])} fill="#4A2C3A" />
      <polygon points={Q([[0.22, 1, 0.64], [0.78, 1, 0.64], [0.78, 1, 0.91], [0.22, 1, 0.91]])} fill="none" stroke="#6A4252" strokeWidth={4} />
      {(() => {
        const b = P(0.42, 1, 0.72);
        return (
          <g>
            <ellipse cx={b.x - 16} cy={b.y} rx={30} ry={9} fill="#3A2E33" />
            <ellipse cx={b.x + 22} cy={b.y + 4} rx={30} ry={9} fill="#332A2F" />
          </g>
        );
      })()}
      {/* the door on the right wall, ajar onto warm corridor light */}
      <polygon points={Q([[1, 0.2, 0.1], [1, 0.2, 0.44], [1, 1, 0.44], [1, 1, 0.1]])} fill="#3A3038" />
      <polygon points={Q([[1, 0.24, 0.14], [1, 0.24, 0.4], [1, 0.985, 0.4], [1, 0.985, 0.14]])} fill="#2C232F" />
      <polygon points={Q([[1, 0.3, 0.18], [1, 0.3, 0.36], [1, 0.55, 0.36], [1, 0.55, 0.18]])} fill="none" stroke="#3A2F3C" strokeWidth={4} />
      <polygon points={Q([[1, 0.62, 0.18], [1, 0.62, 0.36], [1, 0.92, 0.36], [1, 0.92, 0.18]])} fill="none" stroke="#3A2F3C" strokeWidth={4} />
      <polygon points={Q([[1, 0.24, 0.4], [1, 0.24, 0.44], [1, 0.985, 0.44], [1, 0.985, 0.4]])} fill="#FFD39A" opacity={0.85} />
      <circle cx={P(1, 0.6, 0.38).x} cy={P(1, 0.6, 0.38).y} r={6} fill="#C9A46A" />
      {/* the ceiling fan, turning slowly */}
      <g transform={`translate(960 268) rotate(${t * 2.2})`}>
        {[0, 120, 240].map((a) => (
          <path key={a} d={`M 0 0 L ${86 * Math.cos((a * Math.PI) / 180)} ${86 * Math.sin((a * Math.PI) / 180)}`} stroke="#2A2230" strokeWidth={14} strokeLinecap="round" />
        ))}
        <circle r={12} fill="#1C1620" />
      </g>
      <path d="M 960 240 L 960 268" stroke="#1C1620" strokeWidth={6} />
      {/* the wall light on the left wall, the room's warm practical */}
      <WallLight r={r} u={0} v={0.3} w={0.55} o={0.6} />
      <Glow x={lamp.x} y={lamp.y - 24} r={260} o={0.5} />
      {/* moonlight / dusk light pooling in from the window */}
      <polygon points={pts([{ x: WIN.x0 + 20, y: WIN.y1 + 10 }, { x: WIN.x1 - 20, y: WIN.y1 + 10 }, { x: WIN.x1 + 60, y: 1080 }, { x: WIN.x0 - 60, y: 1080 }])} fill={dusk ? '#FFB46A' : '#9FC0FF'} opacity={dusk ? 0.07 : 0.06} style={{ mixBlendMode: 'screen' }} />
      <LightVeil id={`${id}veil`} lights={[[940, 490, 420], [lamp.x, lamp.y - 24, 300], [berthF.x, berthF.y, 380]]} o={veil} />
      <Glow x={940} y={490} r={300} kind={dusk ? 'warm' : 'cool'} o={0.3} />
      <Dust t={t} seed={4} x0={740} y0={420} w={440} h={360} n={20} o={0.3} />
    </g>
  );
};

/** The train window as a full-frame view, for the title cards: dusk sky, the far tree line and towers rushing
 * past, the window frame and sill. `red` turns the sky red for the cliffhanger. */
export const TrainWindow: React.FC<{ t: number; id?: string; red?: number }> = ({ t, id = 'tw', red = 0 }) => {
  const horizon = 640;
  return (
    <g>
      <DuskSky id={`${id}sky`} x0={-400} y0={-400} w={2720} h={1880} horizonY={horizon} red={red} />
      <Sun x={1060} y={horizon - 120} r={120} t={t} red={red} />
      <Skyline y={horizon - 40} seed={7} color="#2A1B45" h={180} />
      <Haze y={horizon - 120} h={220} o={0.3} />
      {/* the ground rushing past, and tower silhouettes */}
      <rect x={-400} y={horizon} width={2720} height={1080 - horizon} fill="#120E1E" />
      {[0, 1, 2, 3].map((i) => {
        const x = (((i * 620 - t * 4.4) % 2400) + 2400) % 2400 - 400;
        return (
          <g key={i}>
            <path d={`M ${x} ${horizon + 60} L ${x} ${horizon + 300}`} stroke="#060810" strokeWidth={16} />
            <path d={`M ${x - 44} ${horizon + 300} L ${x + 44} ${horizon + 300}`} stroke="#060810" strokeWidth={12} />
            <circle cx={x} cy={horizon + 52} r={8} fill="#FF5A4A" opacity={0.5 + 0.5 * Math.sin((t + i * 11) / 6)} />
          </g>
        );
      })}
      {[0, 1, 2, 3, 4, 5, 6].map((i) => {
        const x = (((i * 340 - t * 4.4) % 2400) + 2400) % 2400 - 400;
        return <path key={`tr${i}`} d={`M ${x} ${horizon + 120} q 14 -30 28 0 q 10 -18 20 0 L ${x + 48} ${horizon + 130} Z`} fill="#080A12" />;
      })}
      {/* the window frame, mullions and sill */}
      <g fill="#14101C">
        <rect x={-400} y={-400} width={2720} height={64} />
        <rect x={-400} y={1016} width={2720} height={464} />
        <rect x={-400} y={-400} width={64} height={1880} />
        <rect x={1856} y={-400} width={464} height={1880} />
      </g>
      <rect x={-400} y={1016} width={2720} height={18} fill="#241E2C" />
      <rect x={-400} y={1016} width={2720} height={3} fill={S3.warm} opacity={red > 0.5 ? 0.7 : 0.4} />
      <rect x={640} y={-400} width={10} height={1880} fill="#14101C" />
      <rect x={1280} y={-400} width={10} height={1880} fill="#14101C" />
      <rect x={-400} y={300} width={2720} height={10} fill="#14101C" />
      {/* the window's warm reflection streaks */}
      <path d="M 300 -400 L 520 1080" stroke="#FFFFFF" strokeWidth={6} opacity={0.05} />
      <path d="M 1500 -400 L 1660 1080" stroke="#FFFFFF" strokeWidth={5} opacity={0.04} />
      <LightVeil id={`${id}veil`} lights={[[1060, horizon - 120, 620], [960, 900, 500]]} o={0.34} />
      <Glow x={1060} y={horizon - 120} r={420} o={0.3} />
    </g>
  );
};

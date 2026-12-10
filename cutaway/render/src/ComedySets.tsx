import React from "react";

/* ============================================================================================
 * Escenarios dibujados del humor (Luis, 10-12-2026: «las animaciones y el fondo son malísimos, más realismo en los escenarios»).
 * Dibujo plano con contorno, como los Shorts de humor de referencia, pero con sitios de verdad: cielo con degradado y nubes que se
 * mueven, varias capas con profundidad, suelo donde se apoya el personaje (GROUND) y detalles que se mueven (humo, agua, banderas).
 * bg de la escena info: "set_<nombre>".  El personaje se coloca con y ≈ GROUND.
 * ========================================================================================== */

const SW = 1080, SH = 1920, INK = "#1d1d22";
export const GROUND = 1500;

const Sky: React.FC<{ top: string; bot: string; t: number; clouds?: number; sun?: boolean; night?: boolean }> = ({ top, bot, t, clouds = 3, sun = true, night }) => <g>
  <defs><linearGradient id={`sky-${top}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={top} /><stop offset="1" stopColor={bot} /></linearGradient></defs>
  <rect width={SW} height={SH} fill={`url(#sky-${top})`} />
  {night ? [...Array(40)].map((_, i) => <circle key={i} cx={(i * 263) % SW} cy={(i * 137) % 1100} r={i % 5 === 0 ? 3 : 1.6} fill="#fff" opacity={0.5 + 0.5 * Math.sin(t * 2 + i)} />) : null}
  {sun ? <circle cx={860} cy={330} r={84} fill={night ? "#f2f0e0" : "#ffe46b"} /> : null}
  {[...Array(clouds)].map((_, i) => { const x = ((i * 420 + t * (14 + i * 5)) % (SW + 500)) - 250, y = 220 + i * 150;
    return <g key={i} transform={`translate(${x},${y})`} opacity={night ? 0.25 : 0.95}><ellipse rx={110} ry={40} fill="#fff" /><ellipse cx={-70} cy={12} rx={70} ry={30} fill="#fff" /><ellipse cx={80} cy={10} rx={80} ry={32} fill="#fff" /></g>; })}
</g>;

const Ground: React.FC<{ c: string; c2: string; y?: number }> = ({ c, c2, y = GROUND - 60 }) => <g>
  <rect x={0} y={y} width={SW} height={SH - y} fill={c} />
  {[...Array(6)].map((_, i) => <rect key={i} x={0} y={y + 40 + i * 70} width={SW} height={8 + i * 2} fill={c2} opacity={0.35} />)}
  <rect x={0} y={y} width={SW} height={10} fill={INK} opacity={0.18} />
</g>;

const Hills: React.FC<{ y: number; c: string; amp?: number; seed?: number }> = ({ y, c, amp = 60, seed = 1 }) =>
  <path d={`M 0 ${y} ${[...Array(7)].map((_, i) => `Q ${i * 180 + 90} ${y - amp * (0.6 + 0.4 * Math.sin(i * 1.7 + seed))} ${(i + 1) * 180} ${y}`).join(" ")} L ${SW} ${SH} L 0 ${SH} Z`} fill={c} />;

const House: React.FC<{ x: number; y: number; s?: number; c: string; roof: string }> = ({ x, y, s = 1, c, roof }) => <g transform={`translate(${x},${y}) scale(${s})`}>
  <rect x={-110} y={-170} width={220} height={170} fill={c} stroke={INK} strokeWidth={5} />
  <path d="M -130 -170 L 0 -270 L 130 -170 Z" fill={roof} stroke={INK} strokeWidth={5} />
  <rect x={-24} y={-90} width={48} height={90} fill="#7a4a2a" stroke={INK} strokeWidth={4} />
  {[-70, 70].map((wx) => <g key={wx}><rect x={wx - 26} y={-140} width={52} height={44} fill="#bfe6ff" stroke={INK} strokeWidth={4} /><line x1={wx} y1={-140} x2={wx} y2={-96} stroke={INK} strokeWidth={3} /></g>)}
</g>;

const Smoke: React.FC<{ x: number; y: number; t: number; c?: string }> = ({ x, y, t, c = "#8a8a8a" }) => <g>
  {[0, 1, 2, 3].map((i) => { const p = ((t * 0.35 + i / 4) % 1); return <circle key={i} cx={x + 30 * p + 10 * Math.sin(t + i)} cy={y - 260 * p} r={26 + 50 * p} fill={c} opacity={0.55 * (1 - p)} />; })}
</g>;

const Flag: React.FC<{ x: number; y: number; t: number; s?: number }> = ({ x, y, t, s = 1 }) => <g transform={`translate(${x},${y}) scale(${s})`}>
  <line x1={0} y1={0} x2={0} y2={-260} stroke="#8a8a8a" strokeWidth={8} />
  <g transform="translate(0,-258)">{[...Array(7)].map((_, i) => <path key={i} d={`M 0 ${i * 13} Q 50 ${i * 13 + 8 * Math.sin(t * 4)} 110 ${i * 13 + 4 * Math.sin(t * 4 + 1)} L 110 ${i * 13 + 13} Q 50 ${i * 13 + 13 + 8 * Math.sin(t * 4)} 0 ${i * 13 + 13} Z`} fill={i % 2 ? "#fff" : "#d6262e"} />)}
    <rect x={0} y={0} width={46} height={46} fill="#2a3f8a" /></g>
</g>;

/** Orilla del Cuyahoga: fábricas con chimeneas humeando, puente de hierro, río marrón. */
const RiverSet: React.FC<{ t: number }> = ({ t }) => <g>
  <Sky top="#8fb7d6" bot="#d9d0b8" t={t} clouds={2} />
  {[[120, 1120, 260], [330, 1080, 330], [820, 1110, 280]].map(([x, y, h], i) => <g key={i}>
    <rect x={x - 90} y={y - 160} width={200} height={160} fill="#8a6a5a" stroke={INK} strokeWidth={5} />
    <rect x={x + 40} y={y - h} width={40} height={h - 160} fill="#6a5048" stroke={INK} strokeWidth={5} />
    <Smoke x={x + 60} y={y - h} t={t + i} c="#5a5a5a" /></g>)}
  <Hills y={1180} c="#6d8a5a" amp={30} />
  <g stroke={INK} strokeWidth={6} fill="none">{/* puente de celosía */}
    <path d="M 0 1040 L 1080 1040" stroke="#5a5e66" strokeWidth={18} />{[...Array(10)].map((_, i) => <path key={i} d={`M ${i * 110} 1040 L ${i * 110 + 55} 980 L ${i * 110 + 110} 1040`} stroke="#5a5e66" />)}
  </g>
  <rect x={0} y={1250} width={SW} height={300} fill="#6a6a3e" />
  {[0, 1, 2].map((i) => <path key={i} d={`M 0 ${1300 + i * 80} ${[...Array(10)].map((_, j) => `Q ${j * 108 + 54} ${1300 + i * 80 + 10 * Math.sin(t * 2 + j + i)} ${(j + 1) * 108} ${1300 + i * 80}`).join(" ")}`} stroke="#8a8a52" strokeWidth={6} fill="none" />)}
  <Ground c="#8a7a5a" c2="#6a5a3a" y={GROUND - 20} />
</g>;

/** Barrio de Ohio: casas con porche, valla blanca, buzón, bandera. */
const SuburbSet: React.FC<{ t: number }> = ({ t }) => <g>
  <Sky top="#7ec4f0" bot="#d7efff" t={t} />
  <Hills y={1150} c="#9cc77a" amp={50} />
  <House x={180} y={1340} c="#f2e2c2" roof="#a83a2a" /><House x={560} y={1320} s={1.1} c="#cfe0f0" roof="#4a5a7a" /><House x={920} y={1340} c="#f0d0d0" roof="#6a4a3a" />
  <Ground c="#7cbf5a" c2="#5a9a3a" />
  {[...Array(14)].map((_, i) => <g key={i}><rect x={i * 80} y={GROUND - 120} width={22} height={90} fill="#fff" stroke={INK} strokeWidth={3} /><path d={`M ${i * 80} ${GROUND - 120} L ${i * 80 + 11} ${GROUND - 140} L ${i * 80 + 22} ${GROUND - 120} Z`} fill="#fff" stroke={INK} strokeWidth={3} /></g>)}
  <rect x={0} y={GROUND - 92} width={SW} height={12} fill="#fff" stroke={INK} strokeWidth={3} />
  <g transform={`translate(860,${GROUND - 10})`}><rect x={-6} y={-150} width={12} height={150} fill="#7a5a3a" /><rect x={-50} y={-200} width={100} height={56} rx={26} fill="#3a4a8a" stroke={INK} strokeWidth={5} /><rect x={44} y={-200} width={8} height={36} fill="#d6262e" /></g>
  <Flag x={70} y={GROUND - 20} t={t} s={0.9} />
</g>;

/** Maizal infinito con granero rojo y silo. */
const CornSet: React.FC<{ t: number }> = ({ t }) => <g>
  <Sky top="#79b9e8" bot="#f3e8c0" t={t} />
  <Hills y={1130} c="#b8c46a" amp={40} />
  <g transform="translate(830,1180)"><rect x={-130} y={-200} width={260} height={200} fill="#b8322a" stroke={INK} strokeWidth={6} /><path d="M -150 -200 L 0 -310 L 150 -200 Z" fill="#8a2a22" stroke={INK} strokeWidth={6} />
    <rect x={-50} y={-120} width={100} height={120} fill="#fff" stroke={INK} strokeWidth={5} /><path d="M -50 -120 L 50 0 M 50 -120 L -50 0" stroke={INK} strokeWidth={5} />
    <rect x={150} y={-330} width={80} height={330} fill="#c8ccd2" stroke={INK} strokeWidth={6} /><path d="M 150 -330 Q 190 -380 230 -330 Z" fill="#9aa0a8" stroke={INK} strokeWidth={6} /></g>
  {[0, 1, 2, 3].map((row) => <g key={row}>{[...Array(14)].map((_, i) => { const x = i * 82 + (row % 2) * 40, y = 1230 + row * 70, sw = 6 * Math.sin(t * 2 + i + row);
    return <g key={i} transform={`translate(${x},${y}) rotate(${sw})`}><line x1={0} y1={0} x2={0} y2={-150} stroke="#6a8a2a" strokeWidth={8} />
      <path d="M 0 -60 Q -40 -90 -50 -60 M 0 -90 Q 40 -120 52 -92" stroke="#7aa03a" strokeWidth={8} fill="none" /><ellipse cx={8} cy={-120} rx={12} ry={28} fill="#f2c84a" stroke={INK} strokeWidth={3} /></g>; })}</g>)}
  <Ground c="#a8884a" c2="#8a6a3a" />
</g>;

/** Aeropuerto: pista, torre de control, terminal, avión pequeño. */
const AirportSet: React.FC<{ t: number }> = ({ t }) => <g>
  <Sky top="#6fb0e6" bot="#e0f0ff" t={t} />
  <Hills y={1180} c="#a8c48a" amp={20} />
  <rect x={0} y={1080} width={SW} height={110} fill="#d8dde4" stroke={INK} strokeWidth={5} />{[...Array(9)].map((_, i) => <rect key={i} x={30 + i * 115} y={1100} width={80} height={50} fill="#9ad6ff" stroke={INK} strokeWidth={3} />)}
  <g transform="translate(860,1080)"><rect x={-24} y={-330} width={48} height={330} fill="#c8ccd2" stroke={INK} strokeWidth={5} /><path d="M -80 -330 L 80 -330 L 60 -420 L -60 -420 Z" fill="#9ad6ff" stroke={INK} strokeWidth={6} /><rect x={-70} y={-440} width={140} height={22} fill="#5a5e66" /></g>
  <rect x={0} y={1190} width={SW} height={SH - 1190} fill="#5a5e66" />
  {[...Array(8)].map((_, i) => <rect key={i} x={((i * 160 - t * 300) % (SW + 160)) + SW - (SW + 160)} y={1340} width={90} height={16} fill="#fff" />)}
  <Ground c="#6a6e76" c2="#4a4e56" />
</g>;

/** Casa Blanca con césped y valla negra. */
const WhiteHouseSet: React.FC<{ t: number }> = ({ t }) => <g>
  <Sky top="#78b8ea" bot="#e6f3ff" t={t} />
  <g transform="translate(540,1240)"><rect x={-380} y={-230} width={760} height={230} fill="#fbfbf6" stroke={INK} strokeWidth={6} />
    <path d="M -160 -230 L 0 -320 L 160 -230 Z" fill="#fbfbf6" stroke={INK} strokeWidth={6} />{[...Array(6)].map((_, i) => <rect key={i} x={-140 + i * 54} y={-230} width={20} height={230} fill="#fff" stroke={INK} strokeWidth={3} />)}
    {[-320, -250, 230, 300].map((x) => <g key={x}><rect x={x} y={-190} width={40} height={60} fill="#9ad6ff" stroke={INK} strokeWidth={3} /><rect x={x} y={-100} width={40} height={60} fill="#9ad6ff" stroke={INK} strokeWidth={3} /></g>)}
    <Flag x={0} y={-320} t={t} s={0.6} /></g>
  <Ground c="#6fbf52" c2="#4f9a3a" y={1240} />
  {[...Array(28)].map((_, i) => <rect key={i} x={i * 40} y={GROUND - 170} width={8} height={160} fill="#1d1d22" />)}<rect x={0} y={GROUND - 170} width={SW} height={10} fill="#1d1d22" />
</g>;

/** Plataforma de lanzamiento: torre de servicio, cohete, cielo de Florida. */
const LaunchSet: React.FC<{ t: number }> = ({ t }) => <g>
  <Sky top="#4a90d8" bot="#ffd9a0" t={t} clouds={2} />
  <rect x={0} y={1200} width={SW} height={80} fill="#3fa9e6" />
  <g transform="translate(700,1400)"><rect x={-40} y={-900} width={80} height={900} fill="#d6262e" stroke={INK} strokeWidth={6} />
    {[...Array(12)].map((_, i) => <path key={i} d={`M -40 ${-i * 75} L 40 ${-i * 75 - 75} M 40 ${-i * 75} L -40 ${-i * 75 - 75}`} stroke={INK} strokeWidth={4} />)}
    {[-700, -500, -300].map((y) => <rect key={y} x={-40} y={y} width={-150} height={14} fill="#5a5e66" />)}</g>
  <Ground c="#c8b89a" c2="#a8987a" />
  <rect x={360} y={GROUND - 120} width={480} height={60} fill="#8a8e96" stroke={INK} strokeWidth={5} />
</g>;

/** Paritorio: cuna de hospital, monitor, ventana con el río ardiendo al fondo. */
const NurserySet: React.FC<{ t: number }> = ({ t }) => <g>
  <rect width={SW} height={SH} fill="#cfe6e0" /><rect x={0} y={0} width={SW} height={240} fill="#b8d8d0" />
  <g transform="translate(560,620)"><rect x={-240} y={-180} width={480} height={360} fill="#8fb7d6" stroke={INK} strokeWidth={10} />
    <rect x={-240} y={60} width={480} height={120} fill="#6a6a3e" />{[...Array(6)].map((_, i) => { const h = 50 + 30 * Math.sin(t * 7 + i); return <path key={i} d={`M ${-220 + i * 80} 60 Q ${-200 + i * 80} ${60 - h} ${-180 + i * 80} 60 Z`} fill="#ff7a1a" />; })}
    <line x1={0} y1={-180} x2={0} y2={180} stroke={INK} strokeWidth={8} /></g>
  <g transform="translate(180,1100)"><rect x={-70} y={-160} width={140} height={110} rx={12} fill="#2a2e36" stroke={INK} strokeWidth={6} />
    <path d={`M -56 -100 ${[...Array(8)].map((_, i) => `L ${-56 + i * 15} ${-100 + ((i + Math.floor(t * 6)) % 4 === 0 ? -40 : 0)}`).join(" ")}`} stroke="#3aff7a" strokeWidth={5} fill="none" />
    <rect x={-8} y={-50} width={16} height={260} fill="#9aa0a8" /></g>
  <Ground c="#e8e2d6" c2="#d0c8b8" />
  <g transform={`translate(760,${GROUND - 40})`}><rect x={-140} y={-200} width={280} height={150} fill="#eaf6ff" stroke={INK} strokeWidth={6} />
    {[...Array(8)].map((_, i) => <line key={i} x1={-120 + i * 34} y1={-200} x2={-120 + i * 34} y2={-50} stroke={INK} strokeWidth={3} />)}
    <rect x={-150} y={-50} width={300} height={16} fill="#9aa0a8" /><line x1={-120} y1={-34} x2={-120} y2={30} stroke="#9aa0a8" strokeWidth={10} /><line x1={120} y1={-34} x2={120} y2={30} stroke="#9aa0a8" strokeWidth={10} /></g>
</g>;

/** Salón de Earl: sofá con agujeros, tele de culo, cuadro del águila, latas. */
const LivingSet: React.FC<{ t: number }> = ({ t }) => <g>
  <rect width={SW} height={SH} fill="#d8c49a" />{[...Array(12)].map((_, i) => <rect key={i} x={i * 90} y={0} width={45} height={GROUND} fill="#cbb689" />)}
  <g transform="translate(540,560)"><rect x={-130} y={-90} width={260} height={180} fill="#7a5a3a" stroke={INK} strokeWidth={8} /><rect x={-110} y={-70} width={220} height={140} fill="#8fd3ff" />
    <path d="M -80 30 L 0 -40 L 80 30 L 0 10 Z" fill="#5a3a1a" /><circle cx={0} cy={-30} r={16} fill="#fff" /></g>
  <g transform={`translate(820,${GROUND - 40})`}><rect x={-150} y={-260} width={300} height={220} rx={20} fill="#5a5e66" stroke={INK} strokeWidth={8} />
    <rect x={-120} y={-230} width={240} height={160} fill={Math.sin(t * 9) > 0 ? "#bfe6ff" : "#a8d0ee"} /><rect x={-150} y={-40} width={300} height={40} fill="#3a3e46" /></g>
  <Ground c="#8a6a4a" c2="#6a4a2a" />
  <g transform={`translate(260,${GROUND - 30})`}><rect x={-220} y={-170} width={440} height={120} rx={30} fill="#6a8a4a" stroke={INK} strokeWidth={6} />
    <rect x={-240} y={-90} width={480} height={90} rx={24} fill="#5a7a3a" stroke={INK} strokeWidth={6} /><circle cx={-80} cy={-120} r={18} fill="#e8d8a8" stroke={INK} strokeWidth={3} /><circle cx={110} cy={-60} r={14} fill="#e8d8a8" stroke={INK} strokeWidth={3} /></g>
  {[600, 640, 690].map((x, i) => <rect key={i} x={x} y={GROUND - 70 + (i === 1 ? 30 : 0)} width={30} height={50} rx={6} fill="#c9d3dc" stroke={INK} strokeWidth={4} transform={i === 1 ? `rotate(80 ${x} ${GROUND - 40})` : undefined} />)}
</g>;

/** Carretera con el cartel de «WELCOME TO OHIO» (o «LEAVING OHIO»). */
const HighwaySet: React.FC<{ t: number; label?: string }> = ({ t, label }) => <g>
  <Sky top="#7ab8ea" bot="#e2f0ff" t={t} />
  <Hills y={1180} c="#8ab46a" amp={70} /><Hills y={1260} c="#78a45a" amp={40} seed={3} />
  <path d={`M 380 1300 L 700 1300 L 1080 ${SH} L 0 ${SH} Z`} fill="#4a4e56" />
  {[...Array(6)].map((_, i) => { const p = ((i / 6 + t * 0.4) % 1); const y = 1300 + p * (SH - 1300), w = 6 + 26 * p; return <rect key={i} x={540 - w / 2} y={y} width={w} height={30 + 80 * p} fill="#ffd23a" />; })}
  <Ground c="#7cbf5a" c2="#5a9a3a" y={1300} />
  <path d={`M 380 1300 L 700 1300 L 1080 ${SH} L 0 ${SH} Z`} fill="#4a4e56" />
  <g transform="translate(830,1260)"><rect x={-8} y={-300} width={16} height={300} fill="#8a8e96" /><rect x={186 - 380} y={-520} width={380} height={230} rx={14} fill="#2f7a3a" stroke="#fff" strokeWidth={8} />
    <text x={-4} y={-440} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={46} fill="#fff">{label ?? "WELCOME TO"}</text>
    <text x={-4} y={-360} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={78} fill="#fff">OHIO</text></g>
</g>;

/** Bosque de pinos (como el de la referencia, pero con capas y luz). */
const ForestSet: React.FC<{ t: number }> = ({ t }) => <g>
  <Sky top="#86c6f2" bot="#dff2ff" t={t} />
  {[0, 1, 2].map((row) => <g key={row}>{[...Array(9)].map((_, i) => { const x = i * 135 + row * 60 - 40, y = 1150 + row * 90, h = 380 - row * 40, c = ["#3a7a4a", "#2f8a3e", "#24963a"][row];
    return <g key={i} transform={`translate(${x},${y}) rotate(${1.5 * Math.sin(t * 1.5 + i)})`}><rect x={-12} y={-30} width={24} height={60} fill="#6a4a2a" />
      <path d={`M 0 ${-h} L 80 -30 L -80 -30 Z`} fill={c} stroke={INK} strokeWidth={4} /><path d={`M 0 ${-h} L 30 ${-h * 0.6} L -30 ${-h * 0.6} Z`} fill="#fff" opacity={0.08} /></g>; })}</g>)}
  <Ground c="#6cb84a" c2="#4a9a32" />
</g>;

export const COMEDY_SETS: Record<string, React.FC<{ t: number; label?: string }>> = {
  set_river: RiverSet, set_suburb: SuburbSet, set_corn: CornSet, set_airport: AirportSet, set_whitehouse: WhiteHouseSet,
  set_launch: LaunchSet, set_nursery: NurserySet, set_living: LivingSet, set_highway: HighwaySet, set_forest: ForestSet,
};

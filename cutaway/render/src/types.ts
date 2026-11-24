/** Contrato de props del motor de corte transversal. Lo genera cutaway/engine (Python); ver cutaway/EPISODE_FORMAT.md. */

export type Pt = [number, number];                 // coordenadas normalizadas del mundo (0–1 en ancho y alto)

export type Material = "rock" | "rock_tan" | "earth" | "sand" | "snow" | "ice" | "concrete" | "metal" | "wood" | "grass" | "seabed"
  | "mud" | "coal" | "asphalt" | "brick" | "gravel" | "ash" | "jungle" | "clay";

export type Sky = "day" | "dusk" | "night" | "storm" | "overcast" | "none" | "space" | "dawn" | "inferno";

export interface Shape { material: Material | string; points: Pt[]; opacity?: number; outline?: boolean }

export interface Tunnel { points: Pt[]; width?: number; material?: Material; smooth?: boolean }

export interface Animated<T> { from: T; to: T; ease?: "linear" | "in" | "out" | "inOut" }

export interface ActorSpec {
  character: string;                       // id en characters
  pose: string;                            // stand, walk, run, crawl, swim, dive, climb, sit, kneel, lie, float, fall, wave, huddle, struggle, hang, point, carry
  at?: Pt;                                 // punto fijo (contacto con el suelo o centro si flota)
  path?: Pt[];                             // o recorrido
  progress?: [number, number];             // tramo del recorrido durante la escena (0–1)
  facing?: "left" | "right" | "auto";
  scale?: number;                          // 1 = adulto ~210 px en mundo de 1080 de ancho
  rotate?: number;                         // giro extra del cuerpo (grados)
  label?: boolean | string;                // rótulo encima
  lamp?: boolean;                          // linterna de casco
  tank?: boolean;                          // botella de buceo
  bubbles?: boolean;
  speed?: number;                          // ciclos de animación por segundo (andar, nadar…)
  appear?: number;                         // segundo de la escena en que aparece
  on_tunnel?: number;                      // recorre el suelo del túnel n (si no hay path/at)
  snap?: boolean;                          // pegar al suelo/ladera (por defecto sí si la pose apoya en el suelo)
}

export interface VehicleSpec {
  type: "airliner" | "small_plane" | "jet" | "helicopter" | "ship" | "liner" | "boat" | "lifeboat" | "submarine" | "train" | "car" | "truck" | "rocket"
    | "jumbo" | "trijet" | "tanker_plane" | "bomber" | "cargo_ship" | "ferry" | "cruise" | "tanker" | "sailing_ship" | "raft" | "oil_rig"
    | "freight_train" | "high_speed_train" | "bus" | "drill_rig" | "spacecraft" | "satellite" | "capsule" | "missile";
  open?: number;                           // ferry: visera de proa abierta (0–1)
  x: number | [number, number];
  y: number | [number, number];
  scale?: number;
  tilt?: number | [number, number];        // grados (positivo = morro abajo)
  facing?: "left" | "right";
  smoke?: boolean; fire?: boolean; lights?: boolean;
  color?: string;
  label?: string;
  sink?: boolean;                          // se recorta con el nivel del agua
}

export interface PropSpec {
  type: string;   // nombres válidos en cutaway/spec.json (props)
  at?: Pt; to?: Pt; scale?: number; rotate?: number; color?: string; label?: string;
  fall?: [number, number];                 // cae de y→y (normalizado) durante la escena
  snap?: boolean;                          // apoyar en el suelo/ladera bajo x (por defecto sí)
}

export interface FxSpec {
  type: "rain" | "snow" | "dust" | "smoke" | "fire" | "bubbles" | "sparks" | "flash" | "shake" | "fog" | "lightning" | "spotlight" | "darkness" | "waves" | "rising_water" | "explosion" | "debris"
    | "oil_slick" | "gas_cloud" | "steam" | "radiation" | "embers" | "splash" | "leak" | "sonar" | "tsunami" | "contrail" | "crack" | "decompression" | "mudflow" | "glow"
    | "sandstorm" | "alarm" | "ash" | "heat" | "blizzard" | "underwater";
  at?: Pt; radius?: number; intensity?: number; start?: number; end?: number;
  count?: number; size?: number; burst?: boolean; material?: string;   // solo "debris" (física real)
  color?: string; dir?: number; to?: Pt;                               // gas_cloud, leak, contrail, tsunami, mudflow…
}

export interface Callout { text: string; at: Pt; side?: "left" | "right" | "up" | "down"; color?: string; start?: number }

export interface Camera { from?: { x: number; y: number; zoom: number }; to?: { x: number; y: number; zoom: number }; follow?: string; ease?: "linear" | "inOut" | "out" | "in"; shake?: number }

export interface Hud { label: string; from: number; to: number; unit?: string; decimals?: number; pos?: "tl" | "tr" | "bl" | "br" }

export interface WorldVisual {
  kind: "world";
  aspect?: number;                         // alto/ancho del mundo (1.78 = una pantalla; 3.5 = cueva profunda)
  sky?: Sky;
  ground?: { y: number; material: Material | string; profile?: Pt[] };     // superficie (perfil opcional)
  water?: { y: number | [number, number]; color?: string; inTunnelsOnly?: boolean; depth_fog?: boolean; x?: [number, number] };   // x: solo entre esas x (un sifón)
  seabed?: { y: number; material?: Material };
  shapes?: Shape[];
  tunnels?: Tunnel[];
  supports?: boolean;                      // entibado de mina en los túneles
  building?: { x: number; y: number; w: number; floors: number; tilt?: number | [number, number]; damage?: number[]; collapse?: [number, number] };
  mountain?: { points: Pt[]; snowline?: number };
  vehicles?: VehicleSpec[];
  actors?: ActorSpec[];
  props?: PropSpec[];
  fx?: FxSpec[];
  callouts?: Callout[];
  camera?: Camera;
  hud?: Hud[];
  tint?: string;                           // gradación de color global
}

export interface MapVisual {
  kind: "map";
  bbox?: [number, number, number, number]; // lon0, lat0, lon1, lat1
  center?: [number, number]; zoom?: number;
  highlight?: string[];                    // nombres de países (Natural Earth)
  points?: { lon: number; lat: number; label?: string; pulse?: boolean; color?: string }[];
  route?: { coords: [number, number][]; color?: string; dashed?: boolean; vehicle?: VehicleSpec["type"] };
  title?: string;
  zoom_in?: boolean;                       // por defecto la cámara llega desde una vista amplia
}

export interface CardVisual {
  kind: "card";
  style: "stat" | "timeline" | "list" | "text" | "compare";
  title?: string;
  value?: number | string; unit?: string; from?: number; decimals?: number;
  items?: { label: string; value?: string }[];
  background?: Material | string;
}

export type Visual = WorldVisual | MapVisual | CardVisual;

export interface CaptionWord { w: string; s: number; e: number }   // frames absolutos del episodio

export interface SceneProps { id: string; start: number; frames: number; visual: Visual; words: CaptionWord[] }

export interface Character { id: string; label?: string; color: string; style?: "solid" | "neon" | "mannequin" | "bean" | "cartoon" | "stick"; outline?: string;
  gear?: "none" | "helmet" | "hardhat" | "cap" | "hair" | "long_hair" | "mask" | "hood" | "astronaut" | "gas_mask" | "headset" | "sailor" | "beanie" | "military";
  age?: "child" | "teen" | "adult";
  skin?: "light" | "medium" | "tan" | "dark";                         // solo rasgos documentados
  pants?: string }                                   // tamaño: niño 0,68 · adolescente 0,82 · adulto 1

export interface EpisodeProps extends Record<string, unknown> {
  fps: number; width: number; height: number; total_frames: number;
  title?: { text: string; part?: number; seconds?: number };
  captions: boolean;
  characters: Record<string, Character>;
  scenes: SceneProps[];
  watermark?: string;
}

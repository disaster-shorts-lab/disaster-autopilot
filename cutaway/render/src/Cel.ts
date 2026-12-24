import * as THREE from "three";

/** ACABADO DE SERIE DE DIBUJOS (24-12-2026, Luis: «mejorar los gráficos hasta que parezca un dibujo animado, que parezca que es una serie»).
 *
 *  Hasta ahora los personajes eran figuras de plástico con luz de estudio: degradados, brillos, bordes con reflejo, y una tinta hecha de dos sitios a la vez
 *  (una cáscara negra alrededor de cada pieza y otra línea buscada en la imagen) que salía doble, a trozos y con puntos. En una serie pasa otra cosa:
 *    1. COLOR PLANO. Cada color tiene dos tonos y ya: el suyo y su sombra, con el corte limpio. Lo decide la luz principal, no veinte luces sumadas.
 *    2. UNA SOLA LÍNEA. Continua, redonda y del mismo grosor: gorda en la silueta del personaje, más fina entre sus colores, y fina y del color de la
 *       pieza en el fondo. Se saca de la imagen: dónde cambia la pieza (cada color lleva su número), dónde salta la distancia y dónde hay un pliegue.
 *    3. EL FONDO ES UN FONDO. Tonos suaves, línea ligera: el personaje se despega sin necesidad de halos.
 *  Todo va en los materiales y en el pase final: vale para lo ya hecho y para lo que se haga, sin tocar ningún modelo. */

/** Número de cada color, guardado en el alfa de la imagen: 0,4 lo menudo del fondo que va sin línea (hierba, florecillas: `softMaterial`); 1–1,5 el sitio; 1,5–2 la gente y los animales del sitio; 2–2,5 el reparto; 3, lo pintado en la cara (ahí no hay línea que buscar). */
const ID_GLSL = `
	#ifdef CEL_PAINT
	gl_FragColor.a = 3.;
	#endif
	#ifdef OPAQUE
	{ vec3 idc = diffuse;
	#if defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
		idc *= vColor.rgb;
	#endif
		float celN = dot( idc, vec3( 17.13, 41.97, 73.51 ) ) + 0.137;
	#ifdef USE_MAP
		celN += 0.29;   // una tela estampada y una lisa pueden tener el mismo color de base (la camisa de cuadros sobre la camiseta blanca): son dos prendas
	#endif
		celN = 0.46 * fract( celN );
	#if defined( CEL_CAST )
		gl_FragColor.a = 2.02 + celN;
	#elif defined( CEL_EXTRA )
		gl_FragColor.a = 1.52 + celN;
	#elif defined( CEL_SOFT )
		gl_FragColor.a = 0.4;
	#else
		gl_FragColor.a = 1.02 + celN;
	#endif
	}
	#endif`;

/** Luz de dibujo: sustituye a la suma de luces de Three (que era lo más caro de cada píxel). */
const LIGHT_GLSL = `
	{	// luz de dibujo (Cel.ts)
		vec3 celP = - vViewPosition, amb = ambientLightColor, key = vec3( 0. ), lamps = vec3( 0. ); float sun = 0., lit = 0., sh = 1., side = 1.;
		#if NUM_HEMI_LIGHTS > 0
			#pragma unroll_loop_start
			for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
				#if defined( CEL_CAST ) || defined( CEL_EXTRA )
				amb += mix( hemisphereLights[ i ].groundColor, hemisphereLights[ i ].skyColor, 0.66 );
				#else
				amb += mix( hemisphereLights[ i ].groundColor, hemisphereLights[ i ].skyColor, celSteps( 0.5 * dot( normal, hemisphereLights[ i ].direction ) + 0.5 ) );
				#endif
			}
			#pragma unroll_loop_end
		#endif
		#if NUM_DIR_LIGHTS > 0
			#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
			DirectionalLightShadow dls;
			#endif
			#pragma unroll_loop_start
			for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
				{ float nl = dot( normal, directionalLights[ i ].direction );
				#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
					dls = directionalLightShadows[ i ];
					#if defined( CEL_CAST ) || defined( CEL_EXTRA )
					sh = receiveShadow ? celShadow( directionalShadowMap[ i ], dls.shadowMapSize, dls.shadowBias, vDirectionalShadowCoord[ i ] ) : 1.0;
					#else
					sh = receiveShadow && nl > 0. ? getShadow( directionalShadowMap[ i ], dls.shadowMapSize, dls.shadowIntensity, dls.shadowBias, dls.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
					#endif
					sh = celCut( sh, 0.5 );   // el borde de la sombra, limpio: cortar por la mitad la penumbra da un contorno suave, sin escalones
					#if defined( CEL_CAST ) || defined( CEL_EXTRA )
					key += directionalLights[ i ].color * 0.78; side = directionalLights[ i ].direction.x < 0. ? -1. : 1.; lit = max( lit, sh ); sun += 1.;
					#else
					key += directionalLights[ i ].color * celBand( nl ) * sh; sun += 1.;
					#endif
				#else
					#if defined( CEL_CAST ) || defined( CEL_EXTRA )
					amb += directionalLights[ i ].color * 0.4;
					#else
					amb += directionalLights[ i ].color * celBand( nl );
					#endif
				#endif
				}
			}
			#pragma unroll_loop_end
		#endif
		#if NUM_POINT_LIGHTS > 0
			IncidentLight pl;
			#pragma unroll_loop_start
			for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
				getPointLightInfo( pointLights[ i ], celP, pl );
				#if defined( CEL_CAST ) || defined( CEL_EXTRA )
				lamps += pl.color * 0.5;
				#else
				lamps += pl.color * max( dot( normal, pl.direction ), 0. );
				#endif
			}
			#pragma unroll_loop_end
		#endif
		#if NUM_SPOT_LIGHTS > 0
			IncidentLight sl;
			#pragma unroll_loop_start
			for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
				getSpotLightInfo( spotLights[ i ], celP, sl );
				#if defined( CEL_CAST ) || defined( CEL_EXTRA )
				lamps += sl.color * 0.5;
				#else
				lamps += sl.color * max( dot( normal, sl.direction ), 0. );
				#endif
			}
			#pragma unroll_loop_end
		#endif
		#if defined( CEL_CAST ) || defined( CEL_EXTRA )
			// el sol del sitio decide de qué lado viene la luz y qué tapa a qué; la forma se lee con una luz de estudio casi de frente: la cara queda
			// iluminada y la sombra, en el borde, como en una hoja de modelo
			lit = ( sun < 0.5 ? 1. : lit ) * celCut( dot( normal, normalize( vec3( 0.5 * side, 0.56, 0.66 ) ) ), 0.06 );
			vec3 full = ( amb + key + lamps ) * RECIPROCAL_PI;
			full *= clamp( 0.74 / max( dot( full, vec3( 0.3, 0.5, 0.2 ) ), 0.01 ), 1., 1.9 );   // de noche se tiñe de azul, pero al personaje se le ve la cara: en los dibujos nadie se queda a oscuras
			float top = max( full.r, max( full.g, full.b ) ); if ( top > 1.12 ) full *= ( 1.12 + ( top - 1.12 ) * 0.25 ) / top;
			reflectedLight.directDiffuse = diffuseColor.rgb * full * mix( CEL_SHADE, vec3( 1. ), lit );
		#else
			vec3 all3 = ( amb + key + lamps ) * RECIPROCAL_PI; float top = max( all3.r, max( all3.g, all3.b ) ); if ( top > 1.15 ) all3 *= ( 1.15 + ( top - 1.15 ) * 0.3 ) / top;
			reflectedLight.directDiffuse = diffuseColor.rgb * all3;
		#endif
	}`;

const HELP_GLSL = `
	#define CEL_SHADE vec3( 0.56, 0.5, 0.64 )
	#if ( defined( CEL_CAST ) || defined( CEL_EXTRA ) ) && defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	/* sombra sobre un personaje: 36 lecturas en forma de tienda en vez de 16; al cortarla por la mitad el borde sale curvo, sin dientes de sierra */
	float celShadow( sampler2D map, vec2 size, float bias, vec4 c ) {
		c.xyz /= c.w; c.z += bias; if ( c.x < 0. || c.x > 1. || c.y < 0. || c.y > 1. || c.z > 1. ) return 1.;
		vec2 d = 1. / size, q = c.xy * size - 0.5, f = fract( q ), b = ( floor( q ) + 0.5 ) * d; float s = 0.;
		for ( int y = - 2; y < 4; y ++ ) { float wy = 3. - abs( float( y ) - f.y ); for ( int x = - 2; x < 4; x ++ ) s += ( 3. - abs( float( x ) - f.x ) ) * wy * step( c.z, unpackRGBAToDepth( texture2D( map, b + vec2( float( x ), float( y ) ) * d ) ) ); }
		return s / 81.;
	}
	#endif
	float celCut( float x, float at ) { float w = max( fwidth( x ) * 0.8, 0.004 ); return smoothstep( at - w, at + w, x ); }
	/* luz del cielo por escalones: por arriba, de lado y por debajo (en el fondo, con el corte blando, como pintado) */
	float celSteps( float w ) { return mix( mix( 0.12, 0.62, smoothstep( 0.2, 0.3, w ) ), 1., smoothstep( 0.78, 0.9, w ) ); }
	float celBand( float nl ) { return mix( mix( 0., 0.52, smoothstep( 0.02, 0.12, nl ) ), 0.86, smoothstep( 0.56, 0.68, nl ) ); }`;

let done = false;
/** Cambia los sombreadores de Three antes de que se compile el primero. */
export function installCel() {
  if (done) return; done = true; const L = THREE.ShaderLib as unknown as Record<string, { fragmentShader: string }>;
  for (const k of ["physical", "standard", "toon", "lambert", "phong", "basic"]) { const l = L[k]; if (!l || l.fragmentShader.includes("celN")) continue; let f = l.fragmentShader;
    const a = f.search(/#include <lights_(?:physical|toon|lambert|phong)_fragment>/), end = "#include <lights_fragment_end>", b = f.indexOf(end);
    if (a > 0 && b > a) f = f.slice(0, a) + LIGHT_GLSL + f.slice(b + end.length);
    if (a > 0) f = f.replace("void main() {", `${HELP_GLSL}\nvoid main() {`);
    f = f.replace("#include <dithering_fragment>", `#include <dithering_fragment>${ID_GLSL}`);
    l.fragmentShader = f; }
}

/** Los materiales del reparto: copia propia con la luz y la línea de personaje. Los que no llevan luz (caras, calcomanías) solo se marcan. */
export function castMaterials(root: THREE.Object3D, skip: Set<THREE.Material>, as: "CEL_CAST" | "CEL_EXTRA" = "CEL_CAST", copies = new Map<THREE.Material, THREE.Material>()) {
  root.traverse((o) => { const m = o as THREE.Mesh; if (!m.isMesh || Array.isArray(m.material) || !m.material || skip.has(m.material)) return; const src = m.material as THREE.Material & { isMeshBasicMaterial?: boolean };
    if (src.defines && ("CEL_CAST" in src.defines || "CEL_EXTRA" in src.defines || "CEL_PAINT" in src.defines)) return;
    if (src.isMeshBasicMaterial) { src.defines = { ...(src.defines ?? {}), [as]: "" }; return; }
    let c = copies.get(src); if (!c) { c = src.clone(); c.onBeforeCompile = src.onBeforeCompile; c.defines = { ...(src.defines ?? {}), [as]: "" }; copies.set(src, c); } m.material = c; });
}

/** Lo menudo del fondo (hierba, florecillas): color plano sin línea. Con ella, una brizna de tres píxeles es toda tinta y el prado se llenaba de garabatos. */
export function softMaterial<M extends THREE.Material>(m: M): M { const c = m.clone(); c.onBeforeCompile = m.onBeforeCompile; c.defines = { ...(m.defines ?? {}), CEL_SOFT: "" }; return c; }

/** LO PINTADO EN LA CARA (ojos, boca, cejas) ya lleva su propia línea. Una copia de la calcomanía escribe solo el número «pintura» donde es opaca: la línea de
 *  la barba no cruza la boca y el pliegue del párpado no se repasa. Y la calcomanía deja de escribir su distancia, que sembraba la cara de puntitos. */
export function paintMask(face: THREE.Mesh) {
  if (face.userData.celPaint) return; face.userData.celPaint = true; const src = face.material as THREE.MeshBasicMaterial; src.depthWrite = false;
  const m = new THREE.MeshBasicMaterial({ map: src.map, alphaTest: 0.8, transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.ZeroFactor, blendDst: THREE.OneFactor,
    blendEquationAlpha: THREE.MaxEquation, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneFactor, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -2 });
  m.defines = { CEL_PAINT: "" }; const q = new THREE.Mesh(face.geometry, m); q.userData.celPaint = true; q.userData.noInk = true; q.renderOrder = face.renderOrder + 1; q.layers.mask = face.layers.mask; face.add(q);
}

/** Lo transparente (cara, cristal, humo) no cambia el número de lo que tiene detrás: el alfa se queda con el mayor de los dos. */
export function keepIds(gl: WebGL2RenderingContext & { celIds?: boolean }) {
  if (gl.celIds) return; gl.celIds = true; const sep = gl.blendEquationSeparate.bind(gl);
  gl.blendEquation = (m: number) => sep(m, m === gl.FUNC_ADD ? gl.MAX : m); sep(gl.FUNC_ADD, gl.MAX);
}

const VS = "varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }";
/** Grosores (radio en píxeles a 1080 de ancho) y fuerza de cada clase de línea. */
export const LINE = { out: 3.0, in: 1.75, fold: 1.3, setNear: 1.45, setFar: 0.65 };

/** Las líneas, en tres pases: dónde hay borde y de qué clase; y el borde engordado a su grosor en redondo, primero en horizontal y luego en vertical
 *  (el máximo de «grosor² − distancia²» se puede hacer por separado en cada eje, así que sale un trazo redondo con 14 lecturas en vez de 49). */
export function celLines(w: number, h: number, color: THREE.Texture, normals: THREE.Texture, depth: THREE.Texture) {
  const near = { minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, depthBuffer: false, samples: 0 } as const, k = w / 1080, px = { value: new THREE.Vector2(1 / w, 1 / h) }, zk = { value: new THREE.Vector2(1, 0) }, up = { value: new THREE.Vector3(0, 1, 0) };
  const rtE = new THREE.WebGLRenderTarget(w, h, { ...near, type: THREE.UnsignedByteType }), rtH = new THREE.WebGLRenderTarget(w, h, { ...near, type: THREE.HalfFloatType }), rtL = new THREE.WebGLRenderTarget(w, h, { ...near, type: THREE.HalfFloatType });
  const pass = (fragmentShader: string, uniforms: Record<string, THREE.IUniform>) => new THREE.ShaderMaterial({ uniforms, vertexShader: VS, fragmentShader, depthTest: false, depthWrite: false, blending: THREE.NoBlending });
  const find = pass(`uniform sampler2D tC; uniform sampler2D tN; uniform sampler2D tD; uniform vec2 px; uniform vec2 zk; uniform vec3 up; varying vec2 vUv;
    void main(){
      vec2 X = vec2(px.x, 0.), Y = vec2(0., px.y);
      float d0 = texture2D(tD, vUv).x, dr = texture2D(tD, vUv + X).x, dl = texture2D(tD, vUv - X).x, du = texture2D(tD, vUv + Y).x, dd = texture2D(tD, vUv - Y).x;
      float i0 = texture2D(tC, vUv).a, ir = texture2D(tC, vUv + X).a, il = texture2D(tC, vUv - X).a, iu = texture2D(tC, vUv + Y).a, id = texture2D(tC, vUv - Y).a;
      if (i0 > 2.5) { gl_FragColor = vec4(0.); return; } bool paint = max(max(ir, il), max(iu, id)) > 2.5; ir = ir > 2.5 ? i0 : ir; il = il > 2.5 ? i0 : il; iu = iu > 2.5 ? i0 : iu; id = id > 2.5 ? i0 : id;   // la pintura de la cara no cuenta
      float dn = min(d0, min(min(dr, dl), min(du, dd))), zn = 1. / (zk.x + zk.y * dn);
      gl_FragColor = vec4(0.); if (dn >= 1.) return;
      // en 1/z (que es lo que guarda la profundidad) un plano da cero por muy inclinado que esté: solo saltan los bordes de verdad
      float jump = max(abs(dr + dl - 2. * d0), abs(du + dd - 2. * d0)) * abs(zk.y) * zn;   // salto, en parte de la distancia
      float metres = jump * zn, hi = max(i0, max(max(ir, il), max(iu, id))), lo = min(i0, min(min(ir, il), min(iu, id)));
      bool who = hi >= 2., some = hi >= 1.5, edge = some && lo < (who ? 2. : 1.5), other = hi - lo > 0.0015, gap = jump > 0.0042, soft = lo > 0.3 && lo < 0.5;
      float t = 0., ink = 0., far = smoothstep(7., 30., zn); vec4 n0 = texture2D(tN, vUv), nr = texture2D(tN, vUv + X), nl = texture2D(tN, vUv - X), nu = texture2D(tN, vUv + Y), nd = texture2D(tN, vUv - Y);
      if (some) { float k = who ? 1. : mix(0.72, 0.5, far);
        if (edge && gap || gap && metres > 0.3) { t = ${LINE.out.toFixed(2)} * k; ink = 1.; } else if (other || gap) { t = ${LINE.in.toFixed(2)} * k; ink = other || paint ? 0.96 : 0.92; }
      } else if (soft) return; else if (gap || other && lo > 0.5) {
        // dos colores pegados y los dos mirando al techo (o con un par de centímetros de escalón): una mancha, una huella, una alfombra o una junta del suelo, no el borde de nada
        bool flatTop = metres < 0.5 && n0.a > 0.5 && dot(n0.xyz * 2. - 1., up) > 0.97 && min(min(dot(nr.xyz * 2. - 1., up), dot(nl.xyz * 2. - 1., up)), min(dot(nu.xyz * 2. - 1., up), dot(nd.xyz * 2. - 1., up))) > 0.97;
        if (!flatTop) { t = mix(${LINE.setNear.toFixed(2)}, ${LINE.setFar.toFixed(2)}, far); ink = mix(0.62, 0.3, far) * (gap ? 1. : 0.85); } else return; }
      if (t == 0. && n0.a > 0.5) { vec3 a = n0.xyz * 2. - 1.;
        float c = min(min(nr.a > 0.5 ? dot(a, nr.xyz * 2. - 1.) : 1., nl.a > 0.5 ? dot(a, nl.xyz * 2. - 1.) : 1.), min(nu.a > 0.5 ? dot(a, nu.xyz * 2. - 1.) : 1., nd.a > 0.5 ? dot(a, nd.xyz * 2. - 1.) : 1.));
        if (some) { if (c < 0.62) { t = ${LINE.fold.toFixed(2)} * (who ? 1. : 0.7); ink = 0.9; } } else if (c < 0.8) { t = mix(1.05, 0.55, far); ink = mix(0.45, 0.2, far); } }
      gl_FragColor = vec4(t * ${k.toFixed(4)} / 8., ink, 0., 1.);
    }`, { tC: { value: color }, tN: { value: normals }, tD: { value: depth }, px, zk, up });
  const R = Math.max(2, Math.ceil(LINE.out * k)), taps = [...Array(2 * R + 1)].map((_, i) => i - R);
  const acrossX = pass(`uniform sampler2D tE; uniform vec2 px; varying vec2 vUv; void main(){ vec4 best = vec4(-99., 0., 1., 1.); vec4 e; float t, v;
      ${taps.map((i) => `e = texture2D(tE, vUv + vec2(${i.toFixed(1)} * px.x, 0.)); t = e.r * 8.; if (t > 0.) { v = t * t - ${(i * i).toFixed(1)}; if (v > best.x) best = vec4(v, e.g, t, 1.); }`).join("\n      ")}
      gl_FragColor = best; }`, { tE: { value: rtE.texture }, px });
  const acrossY = pass(`uniform sampler2D tE; uniform vec2 px; varying vec2 vUv; void main(){ vec4 best = vec4(-99., 0., 1., 1.); vec4 e; float v;
      ${taps.map((i) => `e = texture2D(tE, vUv + vec2(0., ${i.toFixed(1)} * px.y)); v = e.x - ${(i * i).toFixed(1)}; if (v > best.x) best = vec4(v, e.y, e.z, 1.);`).join("\n      ")}
      gl_FragColor = best; }`, { tE: { value: rtH.texture }, px });
  return { tex: rtL.texture, steps: [[find, rtE], [acrossX, rtH], [acrossY, rtL]] as [THREE.ShaderMaterial, THREE.WebGLRenderTarget][],
    /** 1/z = a + b · profundidad, con los planos de recorte de la cámara de este fotograma. */
    camera(c: THREE.PerspectiveCamera) { zk.value.set(1 / c.near, 1 / c.far - 1 / c.near); up.value.set(0, 1, 0).transformDirection(c.matrixWorldInverse); } };
}

/** La línea sobre el color ya iluminado: la del personaje, negra; la del fondo, del color de la pieza oscurecido. */
export const CEL_INK_GLSL = `uniform sampler2D tL;
  vec3 inked(vec3 c){ vec4 e = texture2D(tL, vUv); float a = clamp(e.x / (2. * max(e.z, 0.5)) + 0.5, 0., 1.); if (a <= 0.) return c;
    // por dentro de algo casi negro (unas manos negras, un traje, el pelo) la línea va clara, como en los dibujos: negra no se vería dónde acaba cada dedo
    float dark = (1. - smoothstep(0.028, 0.06, dot(c, vec3(0.2126, 0.7152, 0.0722)))) * (1. - smoothstep(0.93, 0.95, e.y));
    vec3 self = c * vec3(0.2, 0.15, 0.2), black = mix(vec3(0.012, 0.008, 0.016), c * 2.4 + vec3(0.03, 0.03, 0.045), dark); return mix(c, mix(self, black, smoothstep(0.62, 0.96, e.y)), a * mix(e.y * 1.35, 1., smoothstep(0.5, 0.75, e.y))); }`;

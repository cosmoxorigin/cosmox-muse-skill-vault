# Engineering — deterministic Three.js + HyperFrames

## Toolchain and version contract
Node 22+, FFmpeg/ffprobe, local HyperFrames, Three.js, GSAP, optionally faster-whisper or installed transcription tool. Verify installed CLI help (`npx hyperframes --help`, `npx hyperframes render --help`) and use its documented init/lint/check/preview/render flags rather than copying old CLI options blindly. Pin actual resolved versions and lockfile. Prefer a local bundle for ES modules (e.g. esbuild or Vite); no CDN, online font, external media, or mid-render fetch. Ensure a compatible Chromium and WebGL2; check headless GPU/SwiftShader and screenshot test. Record OS, renderer, browser, versions and GPU mode. Use one source of truth for dimensions/fps/duration. Test scene load, font readiness, texture decoding, shader compilation and readiness contract before frame zero.

## Composition architecture
Root HTML composition uses documented `data-composition-id`, `data-width="1080"`, `data-height="1920"`, `data-fps="30"` and finite duration for installed release. Use declarative clip timing and tracks for media; register paused GSAP timeline keyed by composition id, with local time and exact full duration. Separate layers: background footage/3D, graphic labels, captions, CTA, audio. Do not fight the runtime by manually playing video or changing clip visibility. Ensure unique IDs and valid selectors. Explicitly check audio track behavior: either mix via HyperFrames or mux external final mix, never both.

Three.js uses an explicit `renderAt(t)` function, where t is composition-local time in seconds, derived from frame index/fps. On every seek, reconstruct camera pose, transforms, morphs, materials, shader uniforms, particles and mixer time from t. Call renderer.render(scene,camera) after applying state. Connect this function via the installed version's documented Three.js seek adapter or custom frame adapter; read current official examples before integrating. For custom hosts only, a FrameAdapter implements `getDurationFrames`, `seekFrame(frame)` and optional `init`/`destroy` (experimental; verify version). Never replace HyperFrames' own `window.__hf` protocol in a normal composition. GSAP DOM motion and 3D must use same timebase. An onUpdate callback alone can miss initialization or suppressed events; verify frame zero and arbitrary seeks. Do not use rAF, timers, delta accumulation, unseeded random or state dependent on previous frame. For dynamics, bake keyframes or use closed-form motion; seeded per-object random values must be stable. AnimationMixer.setTime needs deterministic clip setup; test reset and backward seeks. Use explicit time uniform for shaders and avoid temporal history effects unless baked or verified deterministic.

Example scene interface (not a standalone runnable composition):
```js
export function createScene(THREE, canvas) {
  const renderer = new THREE.WebGLRenderer({canvas, antialias: true});
  renderer.setPixelRatio(1);
  renderer.setSize(1080, 1920, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x10151e);
  const camera = new THREE.PerspectiveCamera(40, 1080/1920, .1, 100);
  const mesh = new THREE.Mesh(new THREE.BoxGeometry(1.2,1.2,1.2),
    new THREE.MeshStandardMaterial({color: 0x72b5e8, metalness:.2, roughness:.35}));
  scene.add(mesh, new THREE.HemisphereLight(0xffffff, 0x334455, 2));
  const key = new THREE.DirectionalLight(0xffffff, 3);
  key.position.set(3,5,4); scene.add(key);
  function renderAt(t) {
    const u = THREE.MathUtils.clamp(t/3, 0, 1);
    const ease = u*u*(3-2*u);
    mesh.rotation.set(.15, ease*Math.PI/3, 0);
    camera.position.set(2*(1-ease), 1.1, 5-ease*.5);
    camera.lookAt(0,0,0);
    renderer.render(scene,camera);
  }
  renderAt(0);
  return {renderAt, dispose(){mesh.geometry.dispose();mesh.material.dispose();renderer.dispose();}};
}
```

## 3D look and efficiency
Use glTF/GLB for licensed models, local textures, PBR materials, key/fill/rim separation, believable scale, controlled reflections. Correct color-space handling (sRGB for color maps, linear for data maps), exposure and tone mapping. Avoid crushed blacks or unreadable bloom. Use fixed near/far suited to scene. Check frustum/occlusion and subject screen bounds at keyframes, especially camera moves. Use instancing for repeated objects; merge static geometry as useful; limit expensive shadows, transparent overdraw, post passes and oversized textures. Render preview at lower resolution only for draft; recheck final 1080×1920. Use raster as default; optional path tracing only if supported and tested for deterministic convergence, noise and time. Never assume GPU acceleration.

## Audio alignment and delivery
Measure VO duration with ffprobe. If using Whisper, request word times with explicit language or tested mixed-language settings; chunk long audio 60–90s with controlled overlap and deduplication. Preserve actual aligned words, flag uncertain tokens. Convert word times to captions by phrase grouping, ensure no overlaps or clipping beyond timeline. Use audio sample time for mixing and integer frame time for visuals; allow subframe audio cues. If narration exceeds target, revise script or pacing rather than clipping it.

Render a representative 5-second section including WebGL, fonts and caption animation. Seek same time twice, then backward/forward in different order; compare frames within fixed environment (exact pixel match where supported, otherwise investigate differences). Test at scene boundaries and first/last frames. Use local temporary disk for outputs if faststart fails on mounted volumes. For long videos chunk only on exact frame boundaries supported by installed CLI; verify concatenation settings, no gaps/duplicate frames/audio resets. Master H.264 MP4 yuv420p, 1080×1920, constant 30 fps, AAC 48 kHz stereo; CRF 18–20 starting point. Share CRF 22–23 if needed. Apply faststart; verify post-encode audio and frame count. Avoid `-shortest` hiding a truncated render: compare durations first.

## References checked 2026-12-10
- https://github.com/heygen-com/hyperframes/blob/main/docs/concepts/determinism.mdx
- https://github.com/heygen-com/hyperframes/blob/main/docs/concepts/frame-adapters.mdx
- https://hyperframes.heygen.com/concepts/compositions
- https://github.com/heygen-com/hyperframes/blob/main/docs/packages/cli.mdx
- https://threejs.org/docs/pages/WebGLRenderer.html
- https://threejs.org/manual/pages/responsive.html

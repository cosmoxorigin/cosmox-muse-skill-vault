import * as T from 'three';
import {clamp,ease} from './timing.mjs';
const palettes={commercial:[0xece8df,0x145f75,0xcca86b],engineering:[0x16202a,0x7895a8,0xf3a84b],documentary:[0x241e1a,0x9d8171,0xe5b978],technology:[0x0b182a,0x2988ac,0x64e1d8],education:[0xe9f1ec,0x3767b1,0xe6a236],miniature:[0xebe3cc,0x587e65,0xbd6345]};
export function makeStage(canvas,p){
 const renderer=new T.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true});renderer.setPixelRatio(1);renderer.setSize(p.width,p.height,false);renderer.outputColorSpace=T.SRGBColorSpace;renderer.toneMapping=T.ACESFilmicToneMapping;renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;
 const [bg,main,accent]=palettes[p.style];const scene=new T.Scene();scene.background=new T.Color(bg);const camera=new T.PerspectiveCamera(38,p.width/p.height,.1,100);const rig=new T.Group();scene.add(rig);
 scene.add(new T.HemisphereLight(0xffffff,0x52647a,2));const key=new T.DirectionalLight(0xffefd8,3);key.position.set(4,7,5);key.castShadow=true;key.shadow.mapSize.set(1024,1024);Object.assign(key.shadow.camera,{left:-6,right:6,top:6,bottom:-6});scene.add(key);const rim=new T.DirectionalLight(0x91caff,1.7);rim.position.set(-4,3,-4);scene.add(rim);
 const ground=new T.Mesh(new T.PlaneGeometry(80,80),new T.MeshStandardMaterial({color:bg,roughness:.86}));ground.rotation.x=-Math.PI/2;ground.position.y=-2.1;ground.receiveShadow=true;scene.add(ground);
 const mat=(color)=>new T.MeshStandardMaterial({color,roughness:.33,metalness:.18});const materials=[mat(main),mat(accent),mat(0xc9d5df)];let objects=[],current='';
 function box(w,h,d,x,y,z,m=0){const mesh=new T.Mesh(new T.BoxGeometry(w,h,d),materials[m]);mesh.position.set(x,y,z);mesh.castShadow=true;mesh.receiveShadow=true;rig.add(mesh);objects.push({mesh,base:mesh.position.clone(),rot:mesh.rotation.clone()});return mesh;}
 function sphere(r,x,y,z,m=0){const mesh=new T.Mesh(new T.SphereGeometry(r,24,16),materials[m]);mesh.position.set(x,y,z);mesh.castShadow=true;rig.add(mesh);objects.push({mesh,base:mesh.position.clone(),rot:mesh.rotation.clone()});return mesh;}
 function line(a,b,m=2){const v=new T.Vector3(...b).sub(new T.Vector3(...a));const mesh=box(.065,v.length(),.065,...a.map((x,i)=>(x+b[i])/2),m);mesh.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),v.normalize());objects.at(-1).rot=mesh.rotation.clone();}
 function setup(name){for(const o of objects){rig.remove(o.mesh);o.mesh.geometry.dispose();}objects=[];current=name;
  if(name==='assembly'){for(let i=0;i<6;i++)box(1.9-i*.12,.22,1.5-i*.09,0,(i-2.5)*.45,0,i===3?1:0);}
  if(name==='network'){const pts=[[0,1.25,0],[-1,-.1,0],[1,-.1,0],[0,-1.2,0]];pts.forEach((a,i)=>sphere(.26,...a,i===0?1:0));[[0,1],[0,2],[1,3],[2,3]].forEach(([a,b])=>line(pts[a],pts[b]));}
  if(name==='comparison'){box(.85,1.15,.9,-.65,-1.5,0);box(.85,2.6,.9,.65,-.8,0,1);}
  if(name==='building'){for(let i=0;i<4;i++){const y=-1.5+i*.75;box(2.2,.15,1.6,0,y,0,i===3?1:0);if(i<3)for(const x of [-.93,.93])for(const z of [-.64,.64])box(.13,.65,.13,x,y+.36,z,2);}}
  if(name==='product'){box(1.5,2.45,.24,0,-.1,0);box(1.3,2.15,.06,0,-.1,.15,2);sphere(.11,0,-1.07,.21,1);box(1.9,.12,1.3,0,-1.45,0,1);}
  if(name==='timeline'){for(let i=0;i<5;i++){sphere(.18,0,1.4-i*.68,0,i===4?1:0);if(i<4)line([0,1.4-i*.68,0],[0,1.4-(i+1)*.68,0]);box(.85,.17,.25,i%2?.62:-.62,1.4-i*.68,0,2);}}
  if(name==='particles'){for(let i=0;i<70;i++){const a=i*2.399963,r=.3+1.05*Math.sqrt(i/70);sphere(.045+(.02*(i%3)),Math.cos(a)*r,Math.sin(a)*r,Math.sin(i*1.7)*.45,i%5===0?1:0);}}
  if(name==='blueprint'){for(let i=0;i<5;i++){line([-1.15,-1.15+i*.56,0],[1.15,-1.15+i*.56,0],0);line([-1.15+i*.56,-1.15,0],[-1.15+i*.56,1.15,0],0);}box(1.08,.55,.12,-.55,.3,.1,1);box(.55,1.08,.12,.3,-.55,.1,2);}
 }
 function render(s,t){if(s.scene!==current)setup(s.scene);const u=clamp((t-s.start_frame/p.fps)/((s.end_frame-s.start_frame)/p.fps));const e=ease.smoother(u);rig.rotation.set(0,0,0);
  objects.forEach(({mesh,base,rot},i)=>{mesh.position.copy(base);mesh.rotation.copy(rot);mesh.scale.setScalar(1);if(current==='assembly')mesh.position.y=base.y*(.58+e*.65);if(current==='particles'){mesh.position.x*=.65+.35*e;mesh.position.y*=.65+.35*e;}if(current==='comparison'){mesh.scale.y=.6+.4*e;mesh.position.y=base.y-(1-mesh.scale.y)*(i?1.3:.575);}if(current==='timeline'||current==='network')mesh.scale.setScalar(.65+.35*ease.out(clamp(u*2-i*.025)));});
  const a=.37+.45*e;camera.up.set(0,1,0);camera.fov=38;const poses={orbit:[Math.sin(a)*7,1.5,Math.cos(a)*7],push:[2,1.2,7.8-e*1.2],macro:[.8,.65,6.4-e*.45],low:[2,-.6,7],top:[0,8.4,.01],track:[-1.7+3.4*e,1.05,7.5],reveal:[3-2*e,2.4-e,7.8],locked:[1.4,1.1,7.4]};camera.position.set(...poses[s.camera]);if(s.camera==='top')camera.up.set(0,0,-1);camera.lookAt(0,0,0);camera.updateProjectionMatrix();renderer.render(scene,camera);
 }
 return {render};
}

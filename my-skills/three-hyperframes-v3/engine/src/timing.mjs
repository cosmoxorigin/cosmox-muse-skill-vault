export const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
export const ease={linear:x=>x,smooth:x=>x*x*(3-2*x),smoother:x=>x*x*x*(x*(x*6-15)+10),out:x=>1-(1-x)**3,inOut:x=>x<.5?4*x**3:1-(-2*x+2)**3/2};
export const sceneNames=['assembly','network','comparison','building','product','timeline','particles','blueprint'];
export const cameraNames=['orbit','push','macro','low','top','track','reveal','locked'];
export const styles=['commercial','engineering','documentary','technology','education','miniature'];
export const captionStyles=['impact','minimal','kinetic','documentary'];
export const safe={left:80,right:900,top:200,bottom:1500};
export function validate(p,{draft=false}={}){
 const errors=[]; const fail=s=>errors.push(s); const int=Number.isInteger; const str=s=>typeof s==='string'&&s.trim().length>0;
 if(p.width!==1080||p.height!==1920||p.fps!==30)fail('Expected 1080x1920 @30fps');
 if(!int(p.duration_frames)||p.duration_frames<1)fail('Invalid duration');
 if(!styles.includes(p.style))fail('Unknown style'); if(!captionStyles.includes(p.caption_style))fail('Unknown caption style');
 if(!draft&&(p.timing_status!=='aligned'||!str(p.audio)))fail('Final build requires aligned timing and narration audio');
 if(!Array.isArray(p.shots)||!p.shots.length)fail('Missing shots');
 let end=0; const ids=new Set();
 for(const [i,s] of (Array.isArray(p.shots)?p.shots:[]).entries()){
  if(!str(s.id)||ids.has(s.id))fail(`Shot ${i}: invalid or duplicate id`);ids.add(s.id);
  if(!int(s.start_frame)||!int(s.end_frame)||s.start_frame!==end||s.end_frame<=s.start_frame)fail(`Shot ${i}: noncontiguous interval`);end=s.end_frame;
  if(!sceneNames.includes(s.scene)||!cameraNames.includes(s.camera)||!str(s.purpose)||!str(s.vo)||!str(s.headline))fail(`Shot ${i}: missing/unknown direction`);
 }
 if(end!==p.duration_frames)fail('Shot length mismatch');
 let prev=0;
 if(!Array.isArray(p.words)||!p.words.length)fail('Missing caption words');
 for(const [i,w] of (Array.isArray(p.words)?p.words:[]).entries()){
  if(!str(w.text)||!Number.isFinite(w.start)||!Number.isFinite(w.end)||w.start<prev-1e-8||w.end<=w.start||w.end>p.duration_frames/30+1e-8)fail(`Word ${i}: invalid timing`);prev=w.end;
 }
 return errors;
}
export function shotAt(p,t){const f=clamp(Math.floor(t*p.fps+1e-7),0,p.duration_frames-1);return p.shots.find(s=>f>=s.start_frame&&f<s.end_frame);}
export function groupWords(words){const groups=[];let g=[]; for(const w of words){const last=g.at(-1);if(g.length&&(g.length>=4||w.start-last.end>.3||w.end-g[0].start>2.3||/[.!?।]$/.test(last.text)||[...g,w].map(x=>x.text).join(' ').length>34)){groups.push(g);g=[];}g.push(w);}if(g.length)groups.push(g);return groups;}
export function captionAt(groups,t){return groups.find(g=>t>=g[0].start&&t<g.at(-1).end)||[];}
export function repairRegion(region){let [x,y,w,h]=region;w=clamp(w,1,safe.right-safe.left);h=clamp(h,1,safe.bottom-safe.top);return [clamp(x,safe.left,safe.right-w),clamp(y,safe.top,safe.bottom-h),w,h];}

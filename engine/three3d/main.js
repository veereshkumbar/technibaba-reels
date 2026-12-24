import * as T from 'three';import R from '@dimforge/rapier3d-compat';
import {EffectComposer,RenderPass,EffectPass,BloomEffect,VignetteEffect,ToneMappingEffect,ToneMappingMode} from 'postprocessing';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const W=1080,H=1920,FPS=30;let s=7;const rnd=(a=0,b=1)=>{s=(s*16807)%2147483647;return a+(b-a)*(s/2147483647)};
(async()=>{await R.init();
const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(W,H);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.toneMapping=T.NoToneMapping;document.body.appendChild(r.domElement);
const sc=new T.Scene();sc.background=new T.Color('#241a63');sc.fog=new T.Fog('#e8705a',35,230);
const sky=new T.Mesh(new T.SphereGeometry(300,32,16),new T.ShaderMaterial({side:1,fog:false,depthWrite:false,vertexShader:'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 p;void main(){float z=p.y;vec3 a=vec3(1.,.30,.12),b=vec3(.68,.08,.26),c=vec3(.018,.01,.125);vec3 k=mix(a,b,smoothstep(0.,.25,z));k=mix(k,c,smoothstep(.2,.7,z));gl_FragColor=vec4(k,1.);}'}));sc.add(sky);
const std=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.5,...o}),glow=(c,k)=>new T.MeshStandardMaterial({color:'#000',emissive:c,emissiveIntensity:k});
const add=(g,m,x=0,y=0,z=0,p=sc)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p.add(o);return o};
const sun=new T.DirectionalLight('#ffb27a',4);sun.position.set(-14,18,-16);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-22,right:22,top:22,bottom:-22,far:90});sun.shadow.bias=-.0006;sc.add(sun);sc.add(new T.HemisphereLight('#b49cff','#5a2a3a',1.6));const key=new T.DirectionalLight('#fff0dc',1.6);key.position.set(6,8,20);sc.add(key);
const env=new T.PMREMGenerator(r);sc.environment=env.fromScene(new T.Scene().add(sky.clone())).texture;sc.environmentIntensity=.55;
add(new T.BoxGeometry(26,1,90),std('#6b4a7a',{roughness:.45}),0,-.5,-10);add(new T.SphereGeometry(14,32,16),glow('#ffd48a',3),0,20,-190).material.fog=false;
const wc=document.createElement('canvas');wc.width=wc.height=256;const cx=wc.getContext('2d');cx.fillStyle='#000';cx.fillRect(0,0,256,256);for(let i=0;i<8;i++)for(let j=0;j<8;j++)if(rnd()<.45){cx.fillStyle=['#ffb44d','#ffe0a6','#7fe3ff','#ff7aa8'][Math.floor(rnd(0,3.99))];cx.fillRect(i*32+6,j*32+5,20,22)}
for(let i=0;i<46;i++){const h=rnd(18,52),w=rnd(8,13),sd=i%2?1:-1,t=new T.CanvasTexture(wc);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=1000;t.repeat.set(1,h/12);const m=std(['#4b3f7e','#8f4f62','#2c3b70','#7d5044'][i%4],{emissive:'#fff',emissiveMap:t,emissiveIntensity:1.3});add(new T.BoxGeometry(w,h,w),m,sd*(18.5+(i%3)*9+rnd(0,3)),h/2-12,-8-i*3.4)}
// physics
const w=new R.World({x:0,y:-9.81,z:0});w.timestep=1/240;w.createCollider(R.ColliderDesc.cuboid(13,.5,45).setTranslation(0,-.5,-10).setFriction(.8));const B=[];
const cm=[std('#f0c78e'),std('#c48a52')],cg=new RoundedBoxGeometry(.96,.96,.96,2,.05),og=new T.SphereGeometry(.21,16,12),om=[std('#ff8c1a',{roughness:.4}),std('#ffc62e',{roughness:.4})],pl=new RoundedBoxGeometry(1.0,.2,1.0,2,.03);
const body=(mesh,col,d)=>{const b=w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(mesh.position.x,mesh.position.y,mesh.position.z));w.createCollider(col.setDensity(d).setFriction(.6).setRestitution(.25),b);B.push([b,mesh])};
for(let i=0;i<5;i++)for(let j=0;j<2;j++)for(let k=0;k<4;k++){const o=add(cg,cm[(i+j+k)%2],(i-2)*1.02,.49+k*.97,j*1.02);for(const y of[-.3,0,.3])add(pl,cm[(i+j+k+1)%2],0,y,0,o);body(o,R.ColliderDesc.cuboid(.49,.49,.49),.45)}
for(let i=0;i<120;i++){const o=add(og,om[i%2],rnd(-2.3,2.3),4.4+rnd(0,1.6),rnd(-.3,1.3));body(o,R.ColliderDesc.ball(.21),.6)}
// car
const car=new T.Group();sc.add(car);const tl=std('#0fb8a0',{roughness:.2,metalness:.1}),cr=std('#fff1d8',{roughness:.3}),gl=std('#10183c',{roughness:.05,metalness:.4}),bk=std('#14141f'),rb=(a,b,c,d,m,x,y,z)=>add(new RoundedBoxGeometry(a,b,c,5,d),m,x,y,z,car);
rb(2,.62,4.05,.26,tl,0,.75,0);rb(1.9,.3,3.8,.1,bk,0,.42,0);rb(1.72,.8,2.15,.3,gl,0,1.32,.28);rb(1.66,.16,1.95,.07,cr,0,1.72,.3);rb(2.05,.2,.22,.09,cr,0,.5,-2.02);for(const x of[-.8,.8])for(const z of[-.68,1.24])rb(.12,.74,.13,.04,tl,x,1.34,z);for(const x of[-.68,.68]){const o=add(new T.CylinderGeometry(.21,.21,.1,32),glow('#fff3c9',5),x,.82,-2.03,car);o.rotation.x=Math.PI/2}
const wh=[];for(const x of[-.94,.94])for(const z of[-1.25,1.25]){const g=new T.Group();g.position.set(x,.47,z);car.add(g);const o=add(new T.CylinderGeometry(.47,.47,.32,40),bk,0,0,0,g);o.rotation.z=Math.PI/2;for(let k=0;k<5;k++){const q=add(new RoundedBoxGeometry(.34,.07,.5,2,.03),cr,0,0,0,g);q.rotation.x=k*Math.PI/5}wh.push(g)}
for(let k=0;k<17;k++){const u=k/8-1;add(new T.SphereGeometry(.09,12,8),om[k%2],u*.9,1.02-.3*(1-u*u),-2.1,car)}
const cb=w.createRigidBody(R.RigidBodyDesc.kinematicPositionBased());w.createCollider(R.ColliderDesc.cuboid(1.05,.75,2.12).setTranslation(0,.85,0),cb);
const carAt=t=>{const HIT=1.05,v=17;let z=-(v*(HIT-t)+2.7);const a=Math.max(0,t-HIT);if(a>0){const c=Math.min(a,1.3);z=-2.7+(v*c-6.5*c*c)}const jump=t<HIT-.25?Math.max(0,2.6*Math.sin(Math.PI*Math.min(1,(t+.1)/(HIT-.15)))):0,p=t<HIT-.25?.28*Math.cos(Math.PI*Math.min(1,(t+.1)/(HIT-.15))):-.05*Math.exp(-6*(t-HIT+.25))*Math.cos(18*(t-HIT));const e=Math.min(1,a/1.2);return{z,y:jump,p,yaw:1.8*e*e*(3-2*e)}};
{const c=carAt(0);cb.setTranslation({x:0,y:c.y,z:c.z},true)}let sim=0;const st=t=>{const c=carAt(t);cb.setNextKinematicTranslation({x:0,y:c.y,z:c.z});const q=new T.Quaternion().setFromEuler(new T.Euler(c.p,Math.PI+c.yaw,0,'YXZ'));cb.setNextKinematicRotation(q);car.position.set(0,c.y,c.z);car.quaternion.copy(q);wh.forEach(g=>g.rotation.x=c.z/.47)};
const rate=t=>t<1.0?1:.33;const cam=new T.PerspectiveCamera(74,W/H,.1,600);
const cp=new EffectComposer(r,{multisampling:4,frameBufferType:T.HalfFloatType});cp.addPass(new RenderPass(sc,cam));cp.addPass(new EffectPass(cam,new BloomEffect({intensity:1.1,luminanceThreshold:1.0,mipmapBlur:true}),new VignetteEffect({darkness:.45,offset:.3}),new ToneMappingEffect({mode:ToneMappingMode.NEUTRAL})));
const ei=x=>x*x*(3-2*x),cl=x=>Math.max(0,Math.min(1,x)),mx=(a,b,u)=>a+(b-a)*u;let f0=0;
window.frame=(f)=>{while(f0<=f){const n=Math.round(rate(f0/FPS)*8);for(let i=0;i<n;i++){sim+=1/240;st(sim);w.step()}f0++}
for(const[b,o]of B){const p=b.translation(),q=b.rotation();o.position.set(p.x,p.y,p.z);o.quaternion.set(q.x,q.y,q.z,q.w)}
const t=f/FPS,a=ei(cl((t-.5)/1.0)),b=ei(cl((t-1.3)/2)),sh=Math.exp(-6*Math.max(0,t-1.02))*(t>1.02)*.18;cam.position.set(mx(5.2,6.4,a)-mx(0,3.2,b)+sh*Math.sin(t*70),mx(1.1,2.2,a)+mx(0,1.0,b)+sh*Math.cos(t*83),mx(8.5,12.0,a)+mx(0,2.4,b));cam.rotation.z=0;const c=car.position;cam.lookAt(0,mx(1.7,2.3,a),mx(c.z*.5,mx(-1,c.z,.55),a));cp.render();return 1};
window.ready=1;window.gpu=r.getContext().getParameter(r.getContext().RENDERER)})().catch(e=>{window.err=''+e.stack});

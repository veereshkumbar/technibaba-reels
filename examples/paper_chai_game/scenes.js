// ===================================================== SCENES (Chai Catcher: make a game with Claude)
const CHILLI=`<svg viewBox="0 0 40 90" width="100%" height="100%"><rect x="14" y="2" width="12" height="16" rx="4" fill="${GREEN}"/><ellipse cx="20" cy="52" rx="13" ry="34" fill="${RED}" stroke="${INK}" stroke-width="3"/></svg>`;
const DROP=`<svg viewBox="0 0 40 56" width="100%" height="100%"><path d="M20 2 L36 34 A16 16 0 1 1 4 34 Z" fill="#b5651d" stroke="${INK}" stroke-width="3"/></svg>`;
const CUP=`<svg viewBox="0 0 130 80" width="100%" height="100%"><path d="M6 6 H110 L96 74 H20 Z" fill="#fff" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/><rect x="14" y="16" width="88" height="10" fill="${TERRA}"/><path d="M108 22 C128 22 128 54 102 54" fill="none" stroke="${INK}" stroke-width="6"/></svg>`;
const HEART=`<svg viewBox="0 0 40 36" width="100%" height="100%"><path d="M20 34 C-6 16 2 -4 20 8 C38 -4 46 16 20 34Z" fill="${RED}"/></svg>`;
// a playable-looking copy of the real game, driven by time (deterministic for the render)
function gameView(p,x,y,w,h,t0,t1,o){o=o||{};const sp=o.speed||1;
 const fr=mk(p,'',`left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:${INK};border-radius:46px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);
 const sw=w-32,sh=h-32;const sc=mk(fr,'',`left:16px;top:16px;width:${sw}px;height:${sh}px;background:${CREAM};border-radius:32px;overflow:hidden`);
 const fs=Math.round(sw*.1);const sco=mk(sc,'CHAI 0',`left:${sw*.06}px;top:${sh*.03}px;font-weight:900;font-size:${fs}px;color:${INK};z-index:3`);
 [0,1,2].forEach(i=>mk(sc,HEART,`right:${sw*.05+i*fs*.95}px;top:${sh*.035}px;width:${fs*.8}px;height:${fs*.72}px;z-index:3`));
 if(o.badge)mk(sc,`<span class="an" style="font-size:${fs*.7}px;color:#fff">${o.badge}</span>`,`left:${sw*.06}px;top:${sh*.03+fs*1.25}px;background:${RED};padding:4px 14px;border-radius:8px;z-index:3`);
 const cw=sw*.26,cupY=sh*.82,cup=mk(sc,CUP,`left:0;top:${cupY}px;width:${cw}px;height:${cw*.62}px;z-index:2`);
 let r=o.seed||9;const rnd=()=>{r=(r*16807)%2147483647;return r/2147483647};
 const v=sh*.62*sp,gap=.42/sp,dw=sw*.075;const G=[],B=[];
 for(let k=0;t0-1.2+k*gap<t1;k++){const ts=t0-1.2+k*gap;if(k%3==2)B.push({ts});else{const lx=dw+rnd()*(sw-cw-dw*2)+cw/2;G.push({ts,lx,tl:ts+cupY/v})}}
 const cx=t=>{if(t<=G[0].tl)return G[0].lx;for(let i=0;i<G.length-1;i++){if(t<G[i+1].tl){const k=sm(G[i].tl,G[i+1].tl,t);return G[i].lx+(G[i+1].lx-G[i].lx)*k}}return G[G.length-1].lx};
 B.forEach(b=>{const tl=b.ts+cupY/v;const c=cx(tl);b.lx=c+sw*.38>sw-dw?c-sw*.38:c+sw*.38});
 G.forEach(g=>g.el=mk(sc,DROP,`left:0;top:0;width:${dw}px;height:${dw*1.4}px;visibility:hidden`));
 B.forEach(b=>b.el=mk(sc,CHILLI,`left:0;top:0;width:${dw*.9}px;height:${dw*2}px;visibility:hidden`));
 D.push(t=>{if(t<t0-.1||t>t1+.1)return;const c=cx(t);cup.style.transform=`translate(${c-cw/2}px,0)`;let n=0;
  G.forEach(g=>{const yy=(t-g.ts)*v-dw;const on=t>g.ts&&t<g.tl;if(t>=g.tl)n++;g.el.style.visibility=on?'visible':'hidden';if(on)g.el.style.transform=`translate(${g.lx-dw/2}px,${yy}px)`});
  B.forEach(b=>{const yy=(t-b.ts)*v-dw*2;const on=t>b.ts&&yy<sh;b.el.style.visibility=on?'visible':'hidden';if(on)b.el.style.transform=`translate(${b.lx-dw*.45}px,${yy}px) rotate(${Math.sin(b.ts*7)*25}deg)`});
  sco.textContent='CHAI '+(n+(o.base||0))});
 return fr}
// ---- HOOK (lines 0-1)
{const t0=0,t1=L(2);const s=scene(TERRABG,t0,t1,true);dots(s,'rgba(0,0,0,.10)');
 const top=plate(s,110,150,'1 LINE = 1 GAME?',{fs:118,bg:YEL});gsap.set(top,{rotation:-2.5});
 const ph=gameView(s,250,370,580,1000,0,t1,{seed:5});gsap.set(ph,{rotation:2});
 const dare=plate(s,190,1360,'BANA SAKTE HO?',{fs:96,bg:RED,fg:'#fff',r:6});gsap.set(dare,{rotation:-2});
 const nm=plate(s,60,560,'CHAI CATCHER',{fs:66,bg:'#fff'});gsap.set(nm,{rotation:-8});
 const stp=mk(s,`<div class="an" style="font-size:52px;color:${INK};line-height:1.05;text-align:center">CODE<br>HUMNE NAHI<br>LIKHA</div>`,'left:770px;top:780px;width:280px;height:250px;padding-top:40px;background:#fff;border:7px solid '+RED+';border-radius:24px');
 pop(top,.05,-2.5,'stamp');pop(ph,.12,2,'whoosh');pop(dare,L(0)+LD(0)*.62,-2,'stamp');
 pop(nm,L(1)+.15,-8,'pop');pop(stp,L(1)+LD(1)*.55,7,'stamp');
}
// ---- GAME (line 2)
{const t0=L(2),t1=L(3);const s=scene(NAVYBG,t0,t1);dots(s,'rgba(255,255,255,.07)');
 const ph=gameView(s,70,200,560,1120,t0,t1,{seed:17,base:4});gsap.set(ph,{rotation:-1.5});
 const a=plate(s,670,330,'CUP HILAO',{fs:64,bg:YEL});gsap.set(a,{rotation:3});
 const arr=mk(s,`<svg viewBox="0 0 300 80" width="100%" height="100%"><path d="M40 40 H260 M70 12 L36 40 L70 68 M230 12 L264 40 L230 68" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>`,'left:690px;top:450px;width:300px;height:80px');
 const g=paper(s,670,620,350,260,`<div style="position:absolute;left:34px;top:46px;width:110px;height:150px">${DROP}</div><div class="an" style="position:absolute;left:170px;top:58px;font-size:120px;color:${GREEN}">+1</div>`,{seed:23});gsap.set(g,{rotation:-3});
 const b=paper(s,670,940,350,260,`<div style="position:absolute;left:44px;top:30px;width:80px;height:190px">${CHILLI}</div><div class="an" style="position:absolute;left:150px;top:40px;font-size:70px;line-height:1;color:${RED}">-1<br>DIL</div>`,{seed:29});gsap.set(b,{rotation:2.5});
 pop(ph,t0+.1,-1.5,'whoosh');pop(a,L(2)+.1,3,'pop');pop(arr,L(2)+.3,0,'tick');pop(g,L(2)+LD(2)*.35,-3,'pop');pop(b,L(2)+LD(2)*.7,2.5,'stamp');
}
// ---- REVEAL (line 3)
{const t0=L(3),t1=L(4);const s=scene(GRIDBG,t0,t1);grid(s);
 const q=plate(s,170,170,'YE BANA KAISE?',{fs:104,bg:YEL});gsap.set(q,{rotation:-2});
 const code=['const cup = {x: W/2, w: W*0.22};','function drop(it){ ... }','if (it.bad) lives--;','else score++;','if (lives <= 0) over = true;','requestAnimationFrame(loop);'];
 const pn=mk(s,`<div style="position:absolute;left:0;top:0;right:0;height:64px;background:#2b2f3a;border-radius:24px 24px 0 0"></div>`+[RED,YEL,GREEN].map((c,i)=>`<div style="position:absolute;left:${28+i*40}px;top:20px;width:24px;height:24px;border-radius:50%;background:${c}"></div>`).join('')+`<div style="position:absolute;left:170px;top:14px;font-family:monospace;font-weight:700;font-size:30px;color:#9fb3d9">chai_catcher.html</div>`,`left:80px;top:360px;width:920px;height:640px;background:#1b1e26;border:6px solid ${INK};border-radius:28px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);
 const cl=code.map((c,i)=>mk(pn,c.replace(/</g,'&lt;'),`left:40px;top:${100+i*84}px;font-family:monospace;font-weight:700;font-size:38px;color:${['#f6c933','#9fd3ff','#ff9b8a','#8fe3a8','#ff9b8a','#9fd3ff'][i]};white-space:nowrap`));
 const big=plate(s,120,1080,'CLAUDE NE LIKHA',{fs:124,bg:RED,fg:'#fff',r:8});gsap.set(big,{rotation:-3});
 const chip=plate(s,330,1320,'SIRF 1 HTML FILE',{fs:58,bg:'#fff',r:40});gsap.set(chip,{rotation:2});
 pop(q,t0+.1,-2,'stamp');slide(pn,t0+.3,0,600,0,'whoosh');cl.forEach((n,i)=>pop(n,t0+.5+i*.16,0,'tick'));
 pop(big,L(3)+LD(3)*.6,-3,'stamp');pop(chip,L(3)+LD(3)*.85,2,'pop');
}
// ---- STEP 1 (lines 4-5)
{const t0=L(4),t1=L(6);const s=scene(TERRABG,t0,t1);dots(s,'rgba(0,0,0,.10)');
 const st=plate(s,80,160,'STEP 1',{fs:90,bg:INK,fg:YEL});gsap.set(st,{rotation:-3});
 const br=mk(s,`<div style="position:absolute;left:0;top:0;right:0;height:96px;background:#d9d3c3;border-radius:26px 26px 0 0;border-bottom:5px solid ${INK}"></div><div style="position:absolute;left:30px;top:20px;right:30px;height:56px;background:#fff;border-radius:28px;border:4px solid ${INK};font-weight:900;font-size:36px;line-height:48px;padding-left:28px;color:${INK}">claude.ai</div>`,`left:70px;top:330px;width:940px;height:900px;background:#fff;border:6px solid ${INK};border-radius:30px;box-shadow:0 16px 0 rgba(0,0,0,.3);overflow:hidden`);
 const nav=mk(br,`<div style="font-weight:900;font-size:44px;color:${INK}">Settings</div><div style="margin-top:34px;font-weight:800;font-size:34px;color:#777">General</div><div style="margin-top:22px;font-weight:800;font-size:34px;color:#777">Profile</div>`,'left:40px;top:140px;width:300px;height:400px');
 const cap=mk(br,`<span style="font-weight:900;font-size:36px;color:${INK}">Capabilities</span>`,`left:24px;top:400px;width:300px;height:70px;padding:12px 16px;background:${YEL};border:4px solid ${INK};border-radius:14px`);
  const row=mk(br,`<div style="font-weight:900;font-size:40px;color:${INK};line-height:1.15">Create and<br>edit files</div>`,`left:360px;top:380px;width:540px;height:170px;padding:30px 0 0 30px;background:${CREAM};border:4px solid ${INK};border-radius:18px`);
 const tg=mk(row,`<div id="tgk" style="position:absolute;left:8px;top:8px;width:68px;height:68px;border-radius:50%;background:#fff;border:4px solid ${INK}"></div>`,`left:330px;top:42px;width:170px;height:92px;border-radius:46px;background:#bbb;border:4px solid ${INK}`);
 const on=plate(br,640,590,'ON',{fs:80,bg:GREEN,fg:'#fff',r:12});
 const fr=mk(s,ICON.star(YEL)+`<div class="an" style="position:absolute;left:0;right:0;top:80px;text-align:center;font-size:56px;line-height:1.02;color:${INK}">FREE<br>PLAN PE<br>BHI</div>`,'left:620px;top:1130px;width:380px;height:380px');fr.className='sticker';
 const tgT=L(4)+LD(4)*.78;
 pop(st,t0+.1,-3,'stamp');pop(br,t0+.25,0,'whoosh');pop(nav,L(4)+LD(4)*.3,0,'tick');pop(cap,L(4)+LD(4)*.48,0,'pop');pop(row,L(4)+LD(4)*.62,0,'pop');pop(on,tgT+.15,-4,'stamp');
 pop(fr,L(5)+.1,8,'stamp');
 D.push(t=>{if(t<t0||t>t1)return;const k=sm(tgT,tgT+.25,t);tg.style.background=k>.5?GREEN:'#bbb';const e=document.getElementById('tgk');if(e)e.style.left=(8+k*80)+'px'});
}
// ---- STEP 2 (lines 6-7)
{const t0=L(6),t1=L(8);const s=scene(NAVYBG,t0,t1);dots(s,'rgba(255,255,255,.07)');
 const st=plate(s,80,150,'STEP 2',{fs:90,bg:YEL});gsap.set(st,{rotation:2});
 const msg='Mobile game banao: cup se chai pakdo, mirchi se bacho.';
 const box=mk(s,`<div id="typ" style="font-weight:800;font-size:42px;line-height:1.3;color:${INK}"></div>`,`left:70px;top:300px;width:820px;height:230px;padding:28px 34px;background:#fff;border:6px solid ${INK};border-radius:30px;box-shadow:0 14px 0 rgba(0,0,0,.3)`);
 const send=mk(s,`<svg viewBox="0 0 100 100" width="100%" height="100%"><circle cx="50" cy="50" r="46" fill="${TERRA}" stroke="${INK}" stroke-width="6"/><path d="M50 74 V30 M30 48 L50 28 L70 48" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>`,'left:900px;top:370px;width:120px;height:120px');
 const lab=plate(s,150,590,'CHAT KE BAGAL MEIN',{fs:72,bg:YEL});gsap.set(lab,{rotation:-1.5});
 const chat=mk(s,`<div style="position:absolute;left:24px;top:30px;right:24px;height:150px;background:#dfe7f7;border-radius:22px;font-weight:800;font-size:28px;padding:18px;color:${INK}">Mobile game banao: cup se chai...</div><div style="position:absolute;left:24px;top:210px;right:60px;height:30px;background:#e6e1d4;border-radius:12px"></div><div style="position:absolute;left:24px;top:256px;right:110px;height:30px;background:#e6e1d4;border-radius:12px"></div><div style="position:absolute;left:24px;top:302px;right:80px;height:30px;background:#e6e1d4;border-radius:12px"></div><div style="position:absolute;left:24px;top:370px;right:24px;height:110px;border:4px solid ${INK};border-radius:18px;background:${CREAM};font-weight:900;font-size:30px;padding:16px;color:${INK}">Chai Catcher<br><span style="font-weight:700;font-size:24px;color:#666">HTML</span></div>`,`left:60px;top:740px;width:430px;height:740px;background:#fff;border:6px solid ${INK};border-radius:28px;box-shadow:0 14px 0 rgba(0,0,0,.3)`);
 const gv=gameView(s,530,740,470,740,L(7),t1,{seed:41});
 const one=mk(s,ICON.star(YEL)+`<div class="an" style="position:absolute;left:0;right:0;top:100px;text-align:center;font-size:72px;line-height:1.02;color:${INK}">SIRF<br>1 LINE</div>`,'left:330px;top:780px;width:420px;height:420px');one.className='sticker';
 const play=plate(s,640,1400,'WAHIN KHELO',{fs:58,bg:GREEN,fg:'#fff',r:10});gsap.set(play,{rotation:-3});
 pop(st,t0+.1,2,'stamp');pop(box,t0+.3,0,'whoosh');pop(send,L(6)+LD(6)*.92,0,'pop');pop(one,L(6)+LD(6)*.3,-6,'stamp');tl.to(one,{autoAlpha:0,duration:.2},L(7)-.05);
 slide(chat,L(7)+.05,-600,0,0,'whoosh');slide(gv,L(7)+LD(7)*.3,600,0,0,'whoosh');pop(lab,L(7)+LD(7)*.4,-1.5,'stamp');pop(play,L(7)+LD(7)*.8,-3,'stamp');
 D.push(t=>{if(t<t0||t>t1)return;const k=sm(L(6)+LD(6)*.15,L(6)+LD(6)*.85,t);const e=document.getElementById('typ');if(e)e.textContent=msg.slice(0,Math.round(k*msg.length))+(k<1&&Math.floor(t*3)%2?'|':'')});
}
// ---- STEP 3 (lines 8-9)
{const t0=L(8),t1=L(10);const s=scene(GRIDBG,t0,t1);grid(s);
 const st=plate(s,80,150,'STEP 3',{fs:90,bg:INK,fg:YEL});gsap.set(st,{rotation:-2});
 const bub=mk(s,`<div style="font-weight:900;font-size:50px;color:${INK}">"aur tez karo"</div>`,`left:440px;top:170px;width:560px;height:120px;padding:26px 0 0 40px;background:#fff;border:6px solid ${INK};border-radius:40px 40px 6px 40px;box-shadow:0 12px 0 rgba(0,0,0,.25)`);
 const gv=gameView(s,70,360,470,860,t0,t1,{seed:63,speed:1.9,base:11,badge:'LEVEL 2'});gsap.set(gv,{rotation:-1.5});
 const x2=mk(s,ICON.star(YEL)+`<div class="an" style="position:absolute;left:0;right:0;top:78px;text-align:center;font-size:64px;line-height:1;color:${INK}">SPEED<br>X2</div>`,'left:110px;top:1235px;width:270px;height:270px');x2.className='sticker';
 const sh=mk(s,`<div style="text-align:center;font-weight:900;font-size:52px;color:#fff;line-height:96px">Share</div>`,`left:620px;top:400px;width:360px;height:110px;background:${INK};border-radius:24px;box-shadow:0 10px 0 rgba(0,0,0,.25)`);
 const orr=plate(s,740,540,'YA',{fs:46,bg:'#fff',r:30});
 const pb=mk(s,`<div style="text-align:center;font-weight:900;font-size:52px;color:#fff;line-height:96px">Publish</div>`,`left:620px;top:640px;width:360px;height:110px;background:${BLUE};border:5px solid ${INK};border-radius:24px;box-shadow:0 10px 0 rgba(0,0,0,.25)`);
 const lk=paper(s,610,810,400,150,`<div style="position:absolute;left:26px;top:42px;font-family:monospace;font-weight:700;font-size:40px;color:${BLUE}">claude.ai/...</div>`,{seed:71});gsap.set(lk,{rotation:2});
 const fr=[0,1,2].map(i=>mk(s,`<svg viewBox="0 0 100 100" width="100%" height="100%"><circle cx="50" cy="50" r="46" fill="${[TERRA,GREEN,YEL][i]}" stroke="${INK}" stroke-width="6"/><circle cx="50" cy="40" r="16" fill="#fff"/><path d="M22 80 C26 60 74 60 78 80" fill="#fff"/></svg>`,`left:${640+i*125}px;top:1080px;width:110px;height:110px`));
 const pl=mk(s,`<svg viewBox="0 0 120 120" width="100%" height="100%"><path d="M10 60 L110 14 L80 106 L58 72 Z" fill="#fff" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/><path d="M58 72 L110 14" stroke="${INK}" stroke-width="5"/></svg>`,'left:760px;top:965px;width:100px;height:100px');
 const dst=plate(s,650,1230,'DOST KO BHEJO',{fs:52,bg:RED,fg:'#fff',r:8});gsap.set(dst,{rotation:-2});
 pop(st,t0+.1,-2,'stamp');pop(bub,L(8)+.3,0,'pop');pop(gv,L(8)+LD(8)*.5,-1.5,'whoosh');pop(x2,L(8)+LD(8)*.8,6,'stamp');
 pop(sh,L(9)+.1,0,'pop');pop(orr,L(9)+.3,0,'tick');pop(pb,L(9)+.45,0,'pop');pop(lk,L(9)+LD(9)*.5,2,'whoosh');fr.forEach((n,i)=>pop(n,L(9)+LD(9)*.68+i*.1,0,'tick'));pop(pl,L(9)+LD(9)*.62,0,'whoosh');pop(dst,L(9)+LD(9)*.85,-2,'stamp');
 D.push(t=>{if(t<L(9)||t>t1)return;const k=sm(L(9)+LD(9)*.62,L(9)+LD(9)*1.05,t);gsap.set(pl,{x:Math.sin(k*6.28)*120,y:k*20,rotation:k*40})});
}
// ---- IDEA (line 10)
{const t0=L(10),t1=L(11);const s=scene(TERRABG,t0,t1);dots(s,'rgba(0,0,0,.10)');
 const cod=plate(s,150,220,'CODING?',{fs:130,bg:'#fff'});gsap.set(cod,{rotation:-3});
 const x=mk(s,`<svg viewBox="0 0 600 200" width="100%" height="100%"><path d="M20 180 L580 20" stroke="${RED}" stroke-width="22" stroke-linecap="round"/></svg>`,'left:140px;top:220px;width:600px;height:200px');
 const nz=plate(s,330,460,'ZAROORI NAHI',{fs:76,bg:RED,fg:'#fff',r:6});gsap.set(nz,{rotation:2});
 const bl=mk(s,ICON.bulb,'left:330px;top:640px;width:420px;height:520px');bl.className='sticker';
 const id=plate(s,200,1230,'BAS IDEA CHAHIYE',{fs:100,bg:YEL});gsap.set(id,{rotation:-2});
 pop(cod,t0+.1,-3,'stamp');pop(x,L(10)+LD(10)*.3,0,'stamp');pop(nz,L(10)+LD(10)*.42,2,'stamp');pop(bl,L(10)+LD(10)*.6,0,'pop');pop(id,L(10)+LD(10)*.75,-2,'stamp');
 D.push(t=>{if(t<t0||t>t1)return;gsap.set(bl,{y:Math.sin(t*3)*10})});
}
// ---- CTA (lines 11-12)
{const t0=L(11),t1=DUR;const s=scene(NAVYBG,t0,t1);dots(s,'rgba(255,255,255,.07)');
 const q=plate(s,120,190,'CLAUDE SE BANANA SEEKHNA HAI?',{fs:58,bg:YEL});gsap.set(q,{rotation:-1.5});
 const mini=gameView(s,330,350,420,560,t0,t1,{seed:77,base:20});gsap.set(mini,{rotation:3});
 const fol=mk(s,`<div style="display:flex;align-items:center;justify-content:center;height:100%"><div class="an" style="font-size:120px;color:#fff">FOLLOW</div></div>`,`left:140px;top:960px;width:800px;height:190px;background:${RED};border:7px solid ${INK};border-radius:34px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);
 const hd=plate(s,380,1160,'@TECHNIBABA',{fs:50,bg:'#fff',r:30});
 const cm=mk(s,`<div style="display:flex;align-items:center;justify-content:center;gap:24px;height:100%"><div style="width:110px;height:100px">${ICON.bubble}</div><div class="an" style="font-size:92px;color:${INK}">SEEKHNA HAI</div></div>`,`left:80px;top:1250px;width:920px;height:200px;background:#fff;border:7px solid ${INK};border-radius:34px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);
 pop(q,t0+.1,-1.5,'stamp');pop(mini,t0+.3,3,'whoosh');pop(fol,L(11)+LD(11)*.55,0,'stamp');pop(hd,L(11)+LD(11)*.7,-2,'pop');pop(cm,L(12)+.15,-1.5,'stamp');
 D.push(t=>{if(t<L(11)+LD(11)*.55+.5)return;const f=1+Math.sin(t*6)*.025;gsap.set(fol,{scale:f})});
}

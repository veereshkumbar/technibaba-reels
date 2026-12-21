// ===================================================== SCENES
// ---- HOOK (lines 0-1)
{const t0=0,t1=L(2);const s=scene(TERRABG,t0,t1,true);dots(s,'rgba(0,0,0,.10)');
 const card=paper(s,100,170,880,760,'',{seed:11});gsap.set(card,{rotation:-2});
 tape(card,60,-14,220,-8);tape(card,640,-10,220,7);
 const st=mk(s,ICON.chip('#c6563e'),`left:340,top:260`);st.style.cssText='position:absolute;left:350px;top:250px;width:380px;height:380px';st.className='sticker';
 const nm=plate(s,250,690,'GPT-6.3 ASTRA',{bg:RED,fg:'#fff',fs:84});
 const arr=mk(s,ICON.arrowd(INK,70),'left:505px;top:880px;width:70px;height:140px');
 const bp=paper(s,130,1010,820,430,`<div style="position:absolute;inset:0;background:${BLUE};background-image:linear-gradient(rgba(255,255,255,.22) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.22) 2px,transparent 2px);background-size:46px 46px"></div>`+[[120,120],[120,230],[120,340],[300,160],[300,300],[480,230]].map(([x,y])=>`<div style="position:absolute;left:${x-20}px;top:${y-20}px;width:40px;height:40px;border-radius:50%;border:5px solid #fff"></div>`).join('')+`<div style="position:absolute;left:560px;top:130px;width:170px;height:170px;border:6px solid #fff;border-radius:14px"></div><div style="position:absolute;left:600px;top:170px;width:90px;height:90px;border:6px solid #fff"></div>`,{bg:BLUE,seed:5});gsap.set(bp,{rotation:1.5});
 const lab=plate(s,175,1130,'24 GHANTE NON-STOP?',{fs:86,bg:YEL});gsap.set(lab,{rotation:-3});
 const cal=mk(s,`<div style="width:100%;height:100%;background:#fff;border-radius:16px;border:6px solid ${INK};overflow:hidden"><div class="an" style="background:${RED};color:#fff;font-size:44px;text-align:center;padding:14px 0">DEC</div><div class="an" style="font-size:170px;text-align:center;color:${INK};padding-top:14px">11</div></div>`,'left:760px;top:120px;width:250px;height:290px');cal.className='sticker';
 pop(card,.15,-2,'whoosh');pop(st,.35,0);pop(arr,.8,0,'tick');pop(bp,.95,1.5,'whoosh');pop(lab,1.45,-3,'stamp');
 pop(cal,L(1)+.1,6,'stamp');pop(nm,L(1)+.6,-3,'stamp');
 D.push(t=>{const f=Math.sin(t*2.2)*2.2;gsap.set(st,{y:f})});
}
// ---- DATE (line 2)
{const t0=L(2),t1=L(3);const s=scene(NAVYBG,t0,t1);dots(s,'rgba(255,255,255,.07)');
 const tg=plate(s,90,190,'OPENAI KA POST - 11 DEC',{bg:RED,fg:'#fff',fs:46,r:6});
 const strip=paper(s,70,290,940,400,`<div class="an" style="position:absolute;left:44px;top:34px;font-size:150px;color:${INK}">GPT-6.3 ASTRA</div><div style="position:absolute;left:46px;top:210px;font-size:44px;line-height:1.3;font-weight:800;color:${INK}"><span style="background:linear-gradient(transparent 20%,rgba(246,201,51,.95) 20%,rgba(246,201,51,.95) 88%,transparent 88%);padding:0 6px">new flagship model</span> for your hardest work</div>`,{seed:21});gsap.set(strip,{rotation:-1.4});tape(strip,-20,-10,190,-12);
 const cs=[['CODING',ICON.code],['PROFESSIONAL WORK',ICON.case],['DESIGN',ICON.pen]];const cards=[];
 cs.forEach(([n,ic],i)=>{const c=paper(s,70+i*322,830,296,420,`<div style="position:absolute;left:58px;top:60px;width:180px;height:150px">${ic}</div><div class="an" style="position:absolute;left:0;right:0;top:250px;text-align:center;font-size:${n.length>8?44:60}px;line-height:1.1;color:${INK};padding:0 12px">${n.replace(' ','<br>')}</div>`,{seed:30+i});cards.push(c)});
 const rots=[-4,2,-2.5];
 pop(tg,t0+.2,0,'stamp');slide(strip,t0+.45,-700,0,-1.4,'whoosh');
 cards.forEach((c,i)=>pop(c,t0+LD(2)*(.34+i*.2),rots[i],'pop'));
}
// ---- EAR (lines 3-5)
{const t0=L(3),t1=L(6);const s=scene(GRIDBG,t0,t1);grid(s);
 const tt=plate(s,120,180,'AUDIO = SEEDHA TOKENS',{fs:64});gsap.set(tt,{rotation:-2});
 const wv=paper(s,100,330,880,300,'',{bg:'#2b2f3a',seed:41});gsap.set(wv,{rotation:1});
 const bars=[];for(let i=0;i<34;i++){bars.push(mk(wv,'',`left:${44+i*24}px;top:150px;width:14px;height:20px;border-radius:7px;background:${i%7==3?YEL:'#fff'}`))}
 mk(wv,'<span class="an" style="color:#9fb3d9;font-size:34px;letter-spacing:3px">AWAAZ</span>','left:28px;top:14px');
 const ar=mk(s,ICON.arrowd(INK,60),'left:510px;top:660px;width:60px;height:120px');
 const toks=mk(s,'', 'left:110px;top:800px;width:860px;height:150px');const tk=[];
 for(let i=0;i<6;i++){const c=mk(toks,`<span style="font-weight:900;font-size:50px;color:#fff;font-family:monospace">T${i+1}</span>`,`left:${i*146}px;top:${(i%2)*14}px;width:128px;height:120px;background:${BLUE};border:5px solid ${INK};border-radius:18px;display:flex;align-items:center;justify-content:center;box-shadow:0 9px 0 rgba(0,0,0,.28)`);tk.push(c)}
 const tr=paper(s,90,1010,900,150,`<div class="an" style="position:absolute;left:30px;top:34px;font-size:76px;color:${INK};white-space:nowrap">AUDIO <span style="color:#9a9a9a">&gt; TRANSCRIPT &gt;</span> MODEL</div>`,{seed:51});gsap.set(tr,{rotation:-1});
 const cross=mk(s,`<svg viewBox="0 0 500 140" width="100%" height="100%"><path d="M10 120 L490 20 M20 20 L480 124" stroke="${RED}" stroke-width="18" stroke-linecap="round" fill="none"/></svg>`,'left:360px;top:1015px;width:520px;height:140px');
 const nah=plate(s,610,1130,'ZAROORAT NAHI',{bg:RED,fg:'#fff',fs:58,r:6});
 const ear=mk(s,ICON.ear,'left:90px;top:1250px;width:190px;height:230px');ear.className='sticker';
 const c1=plate(s,330,1290,'TONE',{fs:84,bg:'#fff'}),c2=plate(s,600,1360,'SHOR',{fs:84,bg:YEL});
 tk.forEach((c,i)=>pop(c,L(3)+.6+i*.11,i%2?3:-3,'tick'));
 pop(tt,t0+.15,-2,'stamp');pop(wv,t0+.35,1,'whoosh');pop(ar,L(3)+.5,0,'tick');
 pop(tr,L(4)+.1,-1,'whoosh');pop(cross,L(4)+LD(4)*.45,0,'stamp');pop(nah,L(4)+LD(4)*.7,-4,'stamp');
 pop(ear,L(5)+.1,-5,'pop');pop(c1,L(5)+LD(5)*.3,-3,'stamp');pop(c2,L(5)+LD(5)*.65,3,'stamp');
 D.push(t=>{bars.forEach((b,i)=>{const on=sm(t0+.35,t0+.8,t);const a=(Math.sin(t*9+i*.9)*.5+.5)*(Math.sin(t*3.1+i*.35)*.5+.5);gsap.set(b,{height:18+on*(30+a*190),top:150-(18+on*(30+a*190))/2})})});
}
// ---- VIDEO (lines 6-8)
{const t0=L(6),t1=L(9);const s=scene(NAVYBG,t0,t1);dots(s,'rgba(255,255,255,.07)');
 const tt=plate(s,110,180,'VIDEO ANALYSIS',{fs:70,bg:YEL});gsap.set(tt,{rotation:2});
 const strip=mk(s,'', 'left:70px;top:330px;width:940px;height:330px');
 strip.innerHTML=`<div style="position:absolute;inset:0;background:${INK};border-radius:14px;box-shadow:0 14px 0 rgba(0,0,0,.35)"></div>`+[0,1,2,3,4,5].map(i=>`<div style="position:absolute;left:${22+i*152}px;top:16px;width:90px;height:20px;border-radius:5px;background:${CREAM}"></div><div style="position:absolute;left:${22+i*152}px;top:294px;width:90px;height:20px;border-radius:5px;background:${CREAM}"></div>`).join('')+[0,1,2,3,4].map(i=>`<div style="position:absolute;left:${18+i*180}px;top:56px;width:160px;height:218px;background:${['#e08a5b','#5aa0d9','#8fcf9c','#f2d06b','#c58cd9'][i]};border-radius:8px;overflow:hidden"><div style="position:absolute;left:${30+i*8}px;top:${40+((i*37)%70)}px;width:70px;height:70px;border-radius:50%;background:rgba(255,255,255,.75)"></div></div>`).join('');
 const lab=plate(s,230,690,'FRAMES SAATH MEIN ENCODE',{fs:54,bg:'#fff'});
 const toks=[0,1,2].map(i=>mk(s,`<span style="font-weight:900;font-size:44px;color:#fff;font-family:monospace">T${i+1}</span>`,`left:${330+i*140}px;top:790px;width:122px;height:100px;background:${BLUE};border:5px solid ${INK};border-radius:16px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 0 rgba(0,0,0,.28)`));
 const few=plate(s,250,905,'KAM TOKENS = KAM KHARCHA',{fs:50,bg:GREEN,fg:'#fff',r:6});
 // price tags
 const tagS=(x,y,rot,top,val,col,fg,id)=>{const d=mk(s,`<div class="an" style="font-size:40px;color:${fg};opacity:.85">${top}</div><div class="an" id="${id}" style="font-size:150px;color:${fg};margin-top:8px">${val}</div>`,`left:${x}px;top:${y}px;width:440px;height:290px;padding:30px 20px 0 84px;background:${col};border:6px solid ${INK};border-radius:30px 70px 70px 30px;box-shadow:0 14px 0 rgba(0,0,0,.3)`);mk(d,'',`left:22px;top:122px;width:34px;height:34px;border-radius:50%;background:${NAVY};border:5px solid ${INK}`);gsap.set(d,{rotation:rot});return d};
 const old=tagS(60,1010,-4,'GPT-6.2 ASTRA','$5.11','#d8d2c0',INK,'p_old'),nw=tagS(570,1070,3,'GPT-6.3 ASTRA','$0.26',GREEN,'#fff','p_new');
 const x=mk(s,`<svg viewBox="0 0 440 290" width="100%" height="100%"><path d="M30 250 L410 40 M30 40 L410 250" stroke="${RED}" stroke-width="22" stroke-linecap="round"/></svg>`,'left:60px;top:1010px;width:440px;height:290px');
 const burst=mk(s,ICON.star(YEL)+`<div class="an" style="position:absolute;left:0;right:0;top:56px;text-align:center;font-size:38px;line-height:1;color:${INK}">LAGBHAG<br><span style="font-size:76px">20X</span><br>SASTA</div>`,'left:405px;top:1285px;width:270px;height:270px;');burst.className='sticker';
 slide(strip,t0+.1,-900,0,-1,'whoosh');pop(tt,t0+.05,2,'stamp');pop(lab,L(6)+LD(6)*.5,-2,'stamp');toks.forEach((c,i)=>pop(c,L(6)+LD(6)*.68+i*.12,0,'tick'));pop(few,L(6)+LD(6)*.82,1,'stamp');
 pop(old,L(7)+.15,-4,'whoosh');pop(nw,L(7)+LD(7)*.55,3,'whoosh');pop(x,L(7)+LD(7)*.35,0,'stamp');
 pop(burst,L(8)+.1,8,'stamp');
 D.push(t=>{const k=sm(L(7)+LD(7)*.55,L(7)+LD(7)*.95,t);const e=document.getElementById('p_new');if(e)e.textContent='$'+(5.11+(0.26-5.11)*k).toFixed(2);const f=1+Math.sin(t*9)*.03*sm(L(8),L(8)+.6,t)*(1-sm(L(8)+.6,L(8)+1.2,t));gsap.set(burst.firstChild?burst:burst,{});});
}
// ---- PERSIST (lines 9-11)
{const t0=L(9),t1=L(12);const s=scene(TERRABG,t0,t1);dots(s,'rgba(0,0,0,.10)');
 const clk=mk(s,`<svg viewBox="0 0 600 600" width="100%" height="100%"><circle cx="300" cy="300" r="284" fill="#fff" stroke="${INK}" stroke-width="16"/>${[...Array(60).keys()].map(i=>{const a=i*Math.PI/30,r1=i%5?262:238,r2=268;return `<line x1="${300+Math.cos(a)*r1}" y1="${300+Math.sin(a)*r1}" x2="${300+Math.cos(a)*r2}" y2="${300+Math.sin(a)*r2}" stroke="${INK}" stroke-width="${i%5?4:9}"/>`}).join('')}<text x="300" y="150" text-anchor="middle" font-family="Anton" font-size="84" fill="${INK}">24</text><text x="300" y="498" text-anchor="middle" font-family="Anton" font-size="84" fill="${INK}">12</text><text x="104" y="330" text-anchor="middle" font-family="Anton" font-size="76" fill="${INK}">18</text><text x="496" y="330" text-anchor="middle" font-family="Anton" font-size="76" fill="${INK}">6</text></svg>`,'left:240px;top:170px;width:600px;height:600px');clk.className='sticker';
 const hd=mk(clk,`<div style="position:absolute;left:290px;top:90px;width:20px;height:212px;background:${RED};border-radius:10px;transform-origin:50% 100%"></div>`,'left:0;top:0;width:600px;height:600px');
 const hd2=mk(clk,`<div style="position:absolute;left:293px;top:170px;width:14px;height:132px;background:${INK};border-radius:7px;transform-origin:50% 100%"></div><div style="position:absolute;left:276px;top:276px;width:48px;height:48px;border-radius:50%;background:${INK}"></div>`,'left:0;top:0;width:600px;height:600px');
 const pm=plate(s,120,820,'PERSISTENT MODE',{fs:108,bg:YEL});gsap.set(pm,{rotation:-3});
 const ch1=plate(s,50,1010,'CODEX',{fs:64,bg:'#fff',r:40}),ch2=plate(s,290,1010,'RESPONSES API',{fs:64,bg:'#fff',r:40});
 const bar=mk(s,`<div style="position:absolute;left:0;top:40px;width:900px;height:62px;border:6px solid ${INK};border-radius:34px;background:rgba(255,255,255,.35)"></div><div id="pbar" style="position:absolute;left:6px;top:46px;height:50px;width:10px;border-radius:30px;background:${GREEN}"></div><div class="an" style="position:absolute;left:0;top:112px;font-size:44px;color:#fff">0H</div><div class="an" style="position:absolute;left:400px;top:112px;font-size:44px;color:#fff">12H</div><div class="an" style="position:absolute;left:800px;top:112px;font-size:44px;color:#fff">24H</div>`,'left:90px;top:1090px;width:900px;height:170px');
 const plus=plate(s,790,1010,'1 DIN+',{fs:56,bg:GREEN,fg:'#fff',r:12});
 const c1=paper(s,60,1270,460,250,`<div style="position:absolute;left:24px;top:20px;width:110px;height:110px">${ICON.gear(INK)}</div><div style="position:absolute;left:112px;top:92px;width:80px;height:80px">${ICON.gear(RED)}</div><div class="an" style="position:absolute;left:214px;top:32px;font-size:50px;color:${INK};line-height:1.1">ANIMATION<br>RENDERER</div><div style="position:absolute;left:24px;top:170px;font-weight:800;font-size:30px;color:#555">custom, khud banaya</div>`,{seed:61});gsap.set(c1,{rotation:-2});
 const c2=paper(s,560,1270,460,250,`<div class="an" style="position:absolute;left:24px;top:22px;font-size:50px;color:${INK};line-height:1.1">1000S GAME<br>PLAYTHROUGHS</div><svg style="position:absolute;left:24px;top:116px" width="410" height="110" viewBox="0 0 410 110"><path d="M0 90 L60 80 L110 86 L160 20 L200 84 L250 78 L300 82 L410 76" fill="none" stroke="${RED}" stroke-width="8" stroke-linejoin="round"/><circle cx="160" cy="20" r="11" fill="${RED}"/></svg>`,{seed:62});gsap.set(c2,{rotation:2});
 pop(clk,t0+.1,0,'whoosh');pop(pm,L(9)+LD(9)*.55,-3,'stamp');
 pop(ch1,L(10)+.15,-2,'pop');pop(ch2,L(10)+.5,2,'pop');pop(bar,L(10)+LD(10)*.5,0,'tick');pop(plus,L(10)+LD(10)*.85,3,'stamp');
 pop(c1,L(11)+LD(11)*.3,-2,'whoosh');pop(c2,L(11)+LD(11)*.68,2,'whoosh');
 D.push(t=>{const u=t-t0;gsap.set(hd,{rotation:u*120});gsap.set(hd2.firstChild?hd2:hd2,{});hd2.style.transform='rotate('+(u*10)+'deg)';
  const k=sm(L(10)+LD(10)*.5,L(10)+LD(10)*.95,t);document.getElementById('pbar').style.width=(10+k*880)+'px'});
}
// ---- MATH (lines 12-13)
{const t0=L(12),t1=L(14);const s=scene(GRIDBG,t0,t1);grid(s);
 const tt=plate(s,70,180,'MUSHKIL MATH RESEARCH PROBLEMS',{fs:48,bg:YEL});gsap.set(tt,{rotation:-1.5});
 const pn=paper(s,90,300,900,1130,`<div style="position:absolute;inset:0;background:${BLUE};background-image:linear-gradient(rgba(255,255,255,.2) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.2) 2px,transparent 2px);background-size:50px 50px"></div><div style="position:absolute;left:60px;right:60px;bottom:110px;height:8px;background:#fff"></div>`,{bg:BLUE,seed:71});
 const b1=mk(pn,'','left:150px;top:0;width:260px;height:10px;background:'+GREEN+';border:6px solid '+INK+';border-radius:14px 14px 0 0'),b2=mk(pn,'','left:490px;top:0;width:260px;height:10px;background:#f2f0e6;border:6px solid '+INK+';border-radius:14px 14px 0 0');
 const n1=mk(pn,'0%',`left:120px;top:0;width:320px;text-align:center;color:#fff;font-family:Anton;font-size:120px;text-shadow:0 7px 0 rgba(0,0,0,.35)`),n2=mk(pn,'0%',`left:460px;top:0;width:320px;text-align:center;color:#fff;font-family:Anton;font-size:120px;text-shadow:0 7px 0 rgba(0,0,0,.35)`);
 const l1=mk(pn,'24 GHANTE<br>MILE',`left:120px;top:1024px;width:320px;text-align:center;color:#fff;font-family:Anton;font-size:40px;line-height:1.1`),l2=mk(pn,'MAX<br>EFFORT',`left:460px;top:1024px;width:320px;text-align:center;color:#fff;font-family:Anton;font-size:40px;line-height:1.1`);
 const diff=mk(s,ICON.star(YEL)+`<div class="an" style="position:absolute;left:0;right:0;top:66px;text-align:center;font-size:58px;line-height:1;color:${INK}">+11.2<br>POINTS</div>`,'left:640px;top:360px;width:330px;height:330px');diff.className='sticker';
 pop(tt,t0+.15,-1.5,'stamp');pop(pn,t0+.3,0,'whoosh');pop(diff,L(13)+LD(13)*.55,9,'stamp');
 [b1,b2,n1,n2,l1,l2].forEach(n=>hid(n));tl.set([l1,l2],{autoAlpha:1},t0+.7);
 D.push(t=>{const base=1130-110-8;const k1=sm(L(12)+LD(12)*.3,L(12)+LD(12)*.9,t),k2=sm(L(13)+.05,L(13)+LD(13)*.8,t);
  const h1=k1*78.5/100*740,h2=k2*67.3/100*740;
  [[b1,h1,n1,k1*78.5],[b2,h2,n2,k2*67.3]].forEach(([b,h,n,v])=>{b.style.visibility=h>2?'visible':'hidden';b.style.opacity=1;b.style.height=h+'px';b.style.top=(base-h)+'px';n.style.visibility=h>2?'visible':'hidden';n.style.opacity=1;n.style.top=(base-h-140)+'px';n.textContent=v.toFixed(1)+'%'})});
}
// ---- AVAIL (line 14)
{const t0=L(14),t1=L(15);const s=scene(NAVYBG,t0,t1);dots(s,'rgba(255,255,255,.07)');
 const tt=plate(s,110,200,'ROLLOUT SHURU',{fs:84,bg:YEL});gsap.set(tt,{rotation:-2});
 const names=['PLUS','PRO','BUSINESS','EDU','ENTERPRISE'];
 names.forEach((n,i)=>{const col=i%2,row=Math.floor(i/2);const w=i==4?860:420;const x=i==4?110:100+col*450;const y=380+row*250;
  const c=paper(s,x,y,w,200,`<div class="an" style="position:absolute;left:34px;top:62px;font-size:${n.length>6?74:88}px;color:${INK}">${n}</div><div style="position:absolute;right:30px;top:56px;width:90px;height:90px">${ICON.check}</div>`,{seed:80+i});
  pop(c,t0+LD(14)*(.08+i*.11),[-3,2,2.5,-2,-1][i],'pop')});
 const api=mk(s,`<div class="an" style="font-size:70px;color:${INK}">API DAAM</div><div class="an" style="font-size:150px;color:${RED};margin-top:2px">SAME</div><div style="font-weight:800;font-size:34px;color:#555">GPT-6.2 Astra jitna</div>`,'left:200px;top:1040px;width:680px;height:380px;padding-top:32px;text-align:center;background:#fff;border:6px solid '+INK+';border-radius:34px;box-shadow:0 14px 0 rgba(0,0,0,.3)');
 pop(tt,t0+.1,-2,'stamp');pop(api,t0+LD(14)*.78,2,'stamp');
}
// ---- CTA (lines 15-16)
{const t0=L(15),t1=DUR;const s=scene(GRIDBG,t0,t1);grid(s);
 const post=mk(s,'',`left:520px;top:520px;width:40px;height:620px;background:${INK};border-radius:12px`);mk(s,'',`left:400px;top:1120px;width:280px;height:34px;background:${INK};border-radius:12px`);
 const beam=mk(s,'',`left:210px;top:500px;width:660px;height:30px;background:${INK};border-radius:15px;transform-origin:50% 50%`);
 const pivot=mk(s,'',`left:500px;top:480px;width:80px;height:80px;background:${YEL};border:8px solid ${INK};border-radius:50%`);
 const mkPan=(txt,ic,col)=>{const g=mk(s,'',`left:0;top:0;width:360px;height:420px`);mk(g,`<svg width="360" height="160"><path d="M180 0 L30 152 M180 0 L330 152" stroke="${INK}" stroke-width="7" fill="none"/></svg>`,'left:0;top:0');
  const card=mk(g,`<div style="width:180px;height:160px;margin:0 auto">${ic}</div><div class="an" style="font-size:72px;color:${INK};text-align:center;margin-top:6px">${txt}</div>`,`left:0;top:150px;width:360px;height:270px;padding-top:24px;background:#fff;border:6px solid ${INK};border-radius:26px;box-shadow:0 12px 0 rgba(0,0,0,.28)`);return g};
 const pl=mkPan('MAUKA',ICON.rocket),pr=mkPan('KHATRA',ICON.warn);
 const q=mk(s,`<div class="an" style="font-size:240px;color:${RED};text-shadow:0 10px 0 rgba(0,0,0,.25)">?</div>`,'left:490px;top:200px');
 const btn=mk(s,`<div style="display:flex;align-items:center;justify-content:center;gap:26px;height:100%"><div style="width:130px;height:120px">${ICON.bubble}</div><div class="an" style="font-size:112px;color:${INK}">COMMENT KARO</div><div style="width:70px;height:140px">${ICON.arrowd(RED,70)}</div></div>`,`left:60px;top:1230px;width:960px;height:210px;background:#fff;border:7px solid ${INK};border-radius:34px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);
 [post,beam,pivot].forEach((n,i)=>pop(n,t0+.1+i*.1,0,'tick'));pop(pl,t0+.45,0,'pop');pop(pr,t0+.65,0,'pop');pop(q,t0+.9,6,'stamp');
 pop(btn,L(16)+.2,-1.5,'stamp');
 D.push(t=>{const u=t-t0;const a=Math.sin(u*1.6)*8*sm(0,.8,u);gsap.set(beam,{rotation:a});const r=a*Math.PI/180,cx=540,cy=515,hw=330;
  const lx=cx-Math.cos(r)*hw,ly=cy-Math.sin(r)*hw,rx=cx+Math.cos(r)*hw,ry=cy+Math.sin(r)*hw;
  gsap.set(pl,{x:lx-180,y:ly-6});gsap.set(pr,{x:rx-180,y:ry-6});gsap.set(q,{rotation:Math.sin(u*2.4)*8})});
}

// ===================================================== SCENES (UPI failed payment: T+1 / T+5 / Rs 100 per day; NPCI routing change 23 Dec)
function phoneUI(p,x,y,w,h,inner,rot){const d=mk(p,`<div style="position:absolute;left:18px;top:18px;right:18px;bottom:18px;background:#fff;border-radius:34px;overflow:hidden">${inner}</div><div style="position:absolute;left:50%;top:6px;width:110px;height:10px;margin-left:-55px;border-radius:5px;background:#444"></div>`,`left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:${INK};border-radius:52px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);if(rot)gsap.set(d,{rotation:rot});return d}
function xmark(p,x,y,w,h){return mk(p,`<svg viewBox="0 0 ${w} ${h}" width="100%" height="100%"><path d="M16 ${h-16} L${w-16} 16 M16 16 L${w-16} ${h-16}" stroke="${RED}" stroke-width="12" opacity=".8" stroke-linecap="round"/></svg>`,`left:${x}px;top:${y}px;width:${w}px;height:${h}px`)}
function arrowR(p,x,y,w,c){return mk(p,`<svg viewBox="0 0 ${w} 60" width="${w}" height="60"><path d="M6 30 H${w-30}" stroke="${c}" stroke-width="12" stroke-dasharray="16 12" stroke-linecap="round"/><path d="M${w-44} 8 L${w-8} 30 L${w-44} 52" fill="none" stroke="${c}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>`,`left:${x}px;top:${y}px;width:${w}px;height:60px`)}
function calChip(p,x,y,w,h,mon,day,fs){const d=mk(p,`<div style="width:100%;height:100%;background:#fff;border-radius:16px;border:6px solid ${INK};overflow:hidden"><div class="an" style="background:${RED};color:#fff;font-size:${Math.round(fs*.3)}px;text-align:center;padding:10px 0">${mon}</div><div class="an" style="font-size:${fs}px;text-align:center;color:${INK};padding-top:10px">${day}</div></div>`,`left:${x}px;top:${y}px;width:${w}px;height:${h}px`);d.className='sticker';return d}

// ---- HOOK (lines 0-1)
{const t0=0,t1=L(2);const s=scene(TERRABG,t0,t1,true);dots(s,'rgba(0,0,0,.10)');
 const ph=phoneUI(s,110,170,470,860,`<div style="position:absolute;left:0;right:0;top:0;height:120px;background:${BLUE}"></div><div class="an" style="position:absolute;left:30px;top:36px;font-size:50px;color:#fff">UPI PAYMENT</div>
  <div style="position:absolute;left:50%;top:170px;margin-left:-90px;width:180px;height:180px;border-radius:50%;background:${RED};display:flex;align-items:center;justify-content:center"><svg width="100" height="100" viewBox="0 0 100 100"><path d="M20 20 L80 80 M80 20 L20 80" stroke="#fff" stroke-width="16" stroke-linecap="round"/></svg></div>
  <div class="an" style="position:absolute;left:0;right:0;top:380px;text-align:center;font-size:76px;color:${RED}">FAILED</div>
  <div class="an" style="position:absolute;left:0;right:0;top:480px;text-align:center;font-size:110px;color:${INK}">Rs 500</div>
  <div style="position:absolute;left:30px;right:30px;top:620px;padding:16px 0;border-radius:16px;background:#fde3df;text-align:center;font-weight:900;font-size:36px;color:${RED}">ACCOUNT SE KAT GAYA</div>`,-3);
 const lab=plate(s,560,300,'PAISA KATA',{fs:86,bg:YEL});gsap.set(lab,{rotation:4});
 const lab2=plate(s,600,440,'PAYMENT FAIL?',{fs:66,bg:'#fff'});gsap.set(lab2,{rotation:-3});
 const tag=mk(s,`<div class="an" style="font-size:44px;color:#fff;opacity:.9">BANK DEGA</div><div class="an" style="font-size:136px;color:#fff;margin-top:10px;white-space:nowrap">Rs 100</div><div class="an" style="font-size:74px;color:${YEL};margin-top:14px">HAR DIN</div>`,`left:500px;top:990px;width:530px;height:410px;padding:34px 20px 0 96px;background:${GREEN};border:6px solid ${INK};border-radius:40px 90px 90px 40px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);
 mk(tag,'',`left:28px;top:180px;width:42px;height:42px;border-radius:50%;background:#b94d36;border:6px solid ${INK}`);gsap.set(tag,{rotation:-4});
 const cond=plate(s,80,1180,'AGAR DER HUI',{fs:64,bg:INK,fg:'#fff'});gsap.set(cond,{rotation:-2});
 const arr=arrowR(s,180,1310,300,'#fff');
 const cal0=calChip(s,820,580,180,220,'DEC','22',120);
 pop(ph,.1,-3,'whoosh');pop(lab,.35,4,'stamp');pop(lab2,.6,-3,'stamp');
 pop(tag,.95,-4,'stamp');pop(cal0,1.35,6,'pop');pop(cond,L(1)+.1,-2,'stamp');pop(arr,L(1)+.45,0,'tick');
 D.push(t=>{gsap.set(ph,{y:Math.sin(t*2.1)*5})});
}
// ---- SOURCE (lines 2-3)
{const t0=L(2),t1=L(4);const s=scene(NAVYBG,t0,t1);dots(s,'rgba(255,255,255,.07)');
 const tg=plate(s,70,180,'NPCI KA CIRCULAR - 4 NOV 2026',{bg:RED,fg:'#fff',fs:50,r:6});
 const cal=calChip(s,90,330,300,340,'DEC','23',190);
 const kal=plate(s,430,380,'KAL SE LAGU',{fs:96,bg:YEL});gsap.set(kal,{rotation:-3});
 const oc=plate(s,460,540,'OC NO. 241/2026-27',{fs:50,bg:'#fff'});gsap.set(oc,{rotation:2});
 const strip=paper(s,70,740,940,250,`<div class="an" style="position:absolute;left:40px;top:30px;font-size:56px;color:${INK}">MERCHANT (P2M) DISPUTE</div><div style="position:absolute;left:40px;top:118px;right:30px;font-size:46px;line-height:1.3;font-weight:800;color:${INK}">ab jayega <span style="background:linear-gradient(transparent 18%,rgba(246,201,51,.95) 18%,rgba(246,201,51,.95) 90%,transparent 90%);padding:0 6px">merchant ke PSP bank</span> ke paas</div>`,{seed:23});gsap.set(strip,{rotation:-1.2});tape(strip,-16,-12,180,-10);
 const b1=paper(s,60,1100,420,200,`<div class="an" style="position:absolute;left:0;right:0;top:44px;text-align:center;font-size:52px;color:#888;line-height:1.1">PEHLE:<br>BENEFICIARY BANK</div>`,{seed:31});
 const x=xmark(s,90,1110,360,180);
 const ar=arrowR(s,490,1170,110,YEL);
 const b2=paper(s,610,1080,410,240,`<div class="an" style="position:absolute;left:0;right:0;top:44px;text-align:center;font-size:60px;color:${INK};line-height:1.1">AB:<br>PAYEE PSP BANK</div>`,{bg:YEL,seed:32});gsap.set(b2,{rotation:2});
 const ex=plate(s,170,1380,'TIMED-OUT CASES: PURANA RAASTA',{fs:44,bg:'#fff',r:30});
 pop(tg,t0+.15,0,'stamp');pop(cal,t0+.4,-5,'pop');pop(kal,t0+LD(2)*.5,-3,'stamp');pop(oc,L(3)+.1,2,'pop');
 slide(strip,L(2)+LD(2)*.72,-900,0,-1.2,'whoosh');pop(b1,L(3)+LD(3)*.45,0,'pop');pop(x,L(3)+LD(3)*.6,0,'stamp');pop(ar,L(3)+LD(3)*.68,0,'tick');pop(b2,L(3)+LD(3)*.76,2,'stamp');pop(ex,L(3)+LD(3)*.9,0,'pop');
}
// ---- SAME FOR YOU (line 4)
{const t0=L(4),t1=L(5);const s=scene(GRIDBG,t0,t1);grid(s);
 const tt=plate(s,150,200,'TUMHARE LIYE KYA BADLA?',{fs:72,bg:YEL});gsap.set(tt,{rotation:-2});
 const c1=paper(s,90,470,900,300,`<div style="position:absolute;left:40px;top:60px;width:170px;height:170px">${ICON.check}</div><div class="an" style="position:absolute;left:250px;top:56px;font-size:110px;color:${INK}">TIMELINE</div><div class="an" style="position:absolute;left:254px;top:184px;font-size:58px;color:${GREEN}">SAME</div>`,{seed:41});gsap.set(c1,{rotation:-1.5});
 const c2=paper(s,90,860,900,300,`<div style="position:absolute;left:40px;top:60px;width:170px;height:170px">${ICON.check}</div><div class="an" style="position:absolute;left:250px;top:56px;font-size:110px;color:${INK}">MUAAVZA</div><div class="an" style="position:absolute;left:254px;top:184px;font-size:58px;color:${GREEN}">SAME</div>`,{seed:42});gsap.set(c2,{rotation:1.5});
 const nt=plate(s,120,1290,'PURANI COMPLAINT DOBARA NAHI',{fs:56,bg:'#fff'});gsap.set(nt,{rotation:-1});
 pop(tt,t0+.1,-2,'stamp');pop(c1,t0+LD(4)*.3,-1.5,'whoosh');pop(c2,t0+LD(4)*.62,1.5,'whoosh');pop(nt,t0+LD(4)*.85,-1,'pop');
}
// ---- P2P: friend transfer (lines 5-6)
{const t0=L(5),t1=L(7);const s=scene(TERRABG,t0,t1);dots(s,'rgba(0,0,0,.10)');
 const tt=plate(s,110,180,'DOST KO BHEJA',{fs:80,bg:YEL});gsap.set(tt,{rotation:-2});
 const p1=phoneUI(s,60,330,330,560,`<div class="an" style="position:absolute;left:0;right:0;top:60px;text-align:center;font-size:64px;color:${INK}">TUM</div><div class="an" style="position:absolute;left:0;right:0;top:200px;text-align:center;font-size:72px;color:${RED}">-Rs 500</div><div style="position:absolute;left:24px;right:24px;top:330px;padding:12px 0;border-radius:14px;background:#fde3df;text-align:center;font-weight:900;font-size:30px;color:${RED}">DEBITED</div>`,-3);
 const p2=phoneUI(s,690,330,330,560,`<div class="an" style="position:absolute;left:0;right:0;top:60px;text-align:center;font-size:64px;color:${INK}">DOST</div><div class="an" style="position:absolute;left:0;right:0;top:200px;text-align:center;font-size:72px;color:#aaa">Rs 0</div><div style="position:absolute;left:24px;right:24px;top:330px;padding:12px 0;border-radius:14px;background:#eee;text-align:center;font-weight:900;font-size:30px;color:#777">NAHI AAYA</div>`,3);
 const coin=mk(s,`<div class="an" style="font-size:54px;color:${INK}">500</div>`,`left:470px;top:540px;width:140px;height:140px;border-radius:50%;background:${YEL};border:7px solid ${INK};display:flex;align-items:center;justify-content:center;box-shadow:0 10px 0 rgba(0,0,0,.3)`);
 const q=mk(s,`<div class="an" style="font-size:150px;color:#fff;text-shadow:0 8px 0 rgba(0,0,0,.3)">?</div>`,'left:505px;top:330px');
 const big=plate(s,330,960,'T+1',{fs:200,bg:'#fff',px:50});gsap.set(big,{rotation:-3});
 const lab=plate(s,90,1250,'AGLE DIN TAK',{fs:64,bg:INK,fg:'#fff'});
 const back=plate(s,520,1330,'APNE AAP WAPAS',{fs:60,bg:GREEN,fg:'#fff'});gsap.set(back,{rotation:2});
 pop(tt,t0+.1,-2,'stamp');pop(p1,t0+.3,-3,'whoosh');pop(p2,t0+LD(5)*.35,3,'whoosh');pop(coin,t0+LD(5)*.25,0,'pop');pop(q,t0+LD(5)*.8,0,'stamp');
 pop(big,L(6)+LD(6)*.25,-3,'stamp');pop(lab,L(6)+.1,0,'pop');pop(back,L(6)+LD(6)*.6,2,'stamp');
 D.push(t=>{const k=sm(t0+LD(5)*.25,t0+LD(5)*.7,t);const r=sm(L(6)+LD(6)*.55,L(6)+LD(6)*.95,t);gsap.set(coin,{x:(k-r*1.0)*60-r*300,y:-Math.sin(k*Math.PI)*60})});
}
// ---- SHOP payment (lines 7-8)
{const t0=L(7),t1=L(9);const s=scene(NAVYBG,t0,t1);dots(s,'rgba(255,255,255,.07)');
 const tt=plate(s,110,180,'DUKAAN PE PAYMENT',{fs:76,bg:YEL});gsap.set(tt,{rotation:2});
 const shop=mk(s,`<svg viewBox="0 0 420 380" width="100%" height="100%"><rect x="30" y="140" width="360" height="230" fill="${CREAM}" stroke="${INK}" stroke-width="8"/><path d="M10 140 L40 40 H380 L410 140Z" fill="${RED}" stroke="${INK}" stroke-width="8" stroke-linejoin="round"/>${[0,1,2,3,4].map(i=>`<path d="M${10+i*80} 140 q40 50 80 0" fill="${i%2?'#fff':RED}" stroke="${INK}" stroke-width="7"/>`).join('')}<rect x="160" y="230" width="100" height="140" fill="${BLUE}" stroke="${INK}" stroke-width="7"/><rect x="60" y="220" width="70" height="60" fill="#9fc3e6" stroke="${INK}" stroke-width="6"/><rect x="290" y="220" width="70" height="60" fill="#9fc3e6" stroke="${INK}" stroke-width="6"/></svg>`,'left:80px;top:320px;width:420px;height:380px');shop.className='sticker';
 const qr=paper(s,560,330,420,400,`<div style="position:absolute;left:60px;top:40px;width:300px;height:300px;background-image:repeating-linear-gradient(90deg,${INK} 0 26px,transparent 26px 44px),repeating-linear-gradient(0deg,${INK} 0 26px,transparent 26px 50px);opacity:.85"></div><div style="position:absolute;left:150px;top:130px;width:120px;height:120px;background:#fff;border:10px solid ${INK}"></div><div class="an" style="position:absolute;left:0;right:0;top:346px;text-align:center;font-size:40px;color:${INK}">SCAN &amp; PAY</div>`,{seed:51});gsap.set(qr,{rotation:3});
 const st=plate(s,120,790,'CONFIRM NAHI HUA',{fs:84,bg:RED,fg:'#fff'});gsap.set(st,{rotation:-3});
 const days=[1,2,3,4,5].map(i=>{const d=mk(s,`<div class="an" style="font-size:30px;color:#fff;background:${RED};padding:8px 0;text-align:center">DIN</div><div class="an" style="font-size:96px;color:${INK};text-align:center;padding-top:6px">${i}</div>`,`left:${70+(i-1)*190}px;top:1000px;width:170px;height:190px;background:#fff;border:6px solid ${INK};border-radius:14px;overflow:hidden;box-shadow:0 10px 0 rgba(0,0,0,.3)`);return d});
 const big=plate(s,300,1260,'T+5',{fs:170,bg:YEL,px:50});gsap.set(big,{rotation:3});
 pop(tt,t0+.1,2,'stamp');pop(shop,t0+.3,-3,'whoosh');pop(qr,t0+LD(7)*.3,3,'whoosh');pop(st,t0+LD(7)*.72,-3,'stamp');
 days.forEach((d,i)=>pop(d,L(8)+.1+i*.22,[-3,2,-2,3,-1][i],'tick'));pop(big,L(8)+LD(8)*.65,3,'stamp');
}
// ---- FINE: Rs 100 per day (lines 9-10)
{const t0=L(9),t1=L(11);const s=scene(GRIDBG,t0,t1);grid(s);
 const tt=plate(s,90,180,'DEADLINE KE BAAD',{fs:80,bg:INK,fg:'#fff'});gsap.set(tt,{rotation:-2});
 const tag=mk(s,`<div class="an" style="font-size:52px;color:#fff;opacity:.9">HAR DIN KI DERI</div><div class="an" id="fine" style="font-size:210px;color:#fff;margin-top:8px">Rs 100</div>`,`left:110px;top:340px;width:860px;height:400px;padding:40px 20px 0 150px;background:${GREEN};border:7px solid ${INK};border-radius:50px 130px 130px 50px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);
 mk(tag,'',`left:44px;top:170px;width:56px;height:56px;border-radius:50%;background:${CREAM};border:7px solid ${INK}`);gsap.set(tag,{rotation:-2});
 const cnt=paper(s,140,790,800,170,`<div class="an" id="cnt" style="position:absolute;left:0;right:0;top:46px;text-align:center;font-size:80px;color:${INK}">DIN 1 = Rs 100</div>`,{seed:61});gsap.set(cnt,{rotation:1});
 const bm=mk(s,ICON.star(YEL)+`<div class="an" style="position:absolute;left:0;right:0;top:84px;text-align:center;font-size:52px;line-height:1.05;color:${INK}">BINA<br>MAANGE</div>`,'left:700px;top:960px;width:300px;height:300px');bm.className='sticker';
 const acc=plate(s,90,1040,'SEEDHA KHAATE MEIN',{fs:60,bg:'#fff'});gsap.set(acc,{rotation:-2});
 const rbi=plate(s,110,1280,'RBI CIRCULAR - 20 SEP 2019',{fs:60,bg:RED,fg:'#fff',r:6});gsap.set(rbi,{rotation:1.5});
 const sub=plate(s,250,1410,'RBI/2019-20/67',{fs:44,bg:'#fff',r:30});
 pop(tt,t0+.1,-2,'stamp');pop(tag,t0+LD(9)*.2,-2,'whoosh');pop(cnt,t0+LD(9)*.35,1,'pop');pop(bm,t0+LD(9)*.6,8,'stamp');pop(acc,t0+LD(9)*.8,-2,'stamp');
 pop(rbi,L(10)+.2,1.5,'stamp');pop(sub,L(10)+LD(10)*.6,0,'pop');
 D.push(t=>{const k=sm(t0+LD(9)*.4,t0+LD(9)*.95,t);const n=1+Math.floor(k*4.999);const e=document.getElementById('cnt');if(e)e.textContent='DIN '+n+' = Rs '+(n*100)});
}
// ---- STEPS (lines 11-13)
{const t0=L(11),t1=L(14);const s=scene(TERRABG,t0,t1);dots(s,'rgba(0,0,0,.10)');
 const tt=plate(s,110,180,'PAISA NAHI AAYA? YE KARO',{fs:70,bg:YEL});gsap.set(tt,{rotation:-2});
 const st=(n,y,h1,h2,rot,seed)=>{const c=paper(s,70,y,940,330,`<div style="position:absolute;left:34px;top:70px;width:150px;height:150px;border-radius:50%;background:${INK};display:flex;align-items:center;justify-content:center"><span class="an" style="font-size:100px;color:${YEL}">${n}</span></div><div class="an" style="position:absolute;left:220px;top:58px;font-size:72px;line-height:1.05;color:${INK}">${h1}</div><div style="position:absolute;left:222px;top:${h1.includes('<br>')?212:150}px;right:30px;font-weight:800;font-size:40px;line-height:1.25;color:#444">${h2}</div>`,{seed});gsap.set(c,{rotation:rot});return c};
 const a=st(1,330,'USI UPI APP MEIN<br>COMPLAINT','Help / Raise dispute, jisse pay kiya',-1.5,71);
 const b=st(2,700,'UTR NUMBER<br>+ SCREENSHOT','date, amount, merchant ka naam',1.5,72);
 const c=st(3,1070,'30 DIN, JAWAB NAHI?','RBI Ombudsman: cms.rbi.org.in',-1,73);
 pop(tt,t0+.1,-2,'stamp');slide(a,t0+LD(11)*.25,-900,0,-1.5,'whoosh');slide(b,L(12)+.1,900,0,1.5,'whoosh');slide(c,L(13)+.1,-900,0,-1,'whoosh');
}
// ---- CARE: send to Papa (line 14)
{const t0=L(14),t1=L(15);const s=scene(NAVYBG,t0,t1);dots(s,'rgba(255,255,255,.07)');
 const tt=plate(s,200,190,'PAPA KO BHEJO',{fs:110,bg:YEL});gsap.set(tt,{rotation:-3});
 const ph=phoneUI(s,250,400,580,780,`<div class="an" style="position:absolute;left:30px;top:40px;font-size:48px;color:${INK}">HISTORY</div>${[['Rs 500','FAILED',RED,'#fde3df'],['Rs 500','DOBARA BHEJA','#c47a00','#fff1cc'],['Rs 500','DOBARA BHEJA','#c47a00','#fff1cc']].map(([a,b,c,bg],i)=>`<div style="position:absolute;left:24px;right:24px;top:${130+i*170}px;height:140px;border-radius:20px;background:${bg};border:4px solid ${c}" class="row${i}"><div class="an" style="position:absolute;left:24px;top:36px;font-size:66px;color:${INK}">${a}</div><div class="an" style="position:absolute;right:20px;top:46px;font-size:40px;color:${c}">${b}</div></div>`).join('')}`,2);
 const rows=[0,1,2].map(i=>ph.querySelector('.row'+i));
 const w=plate(s,110,1240,'GHABRAO MAT, PEHLE STATUS DEKHO',{fs:56,bg:'#fff'});gsap.set(w,{rotation:-1.5});
 pop(tt,t0+.1,-3,'stamp');pop(ph,t0+.3,2,'whoosh');rows.forEach((r,i)=>pop(r,t0+.5+i*LD(14)*.2,0,'tick'));pop(w,t0+LD(14)*.8,-1.5,'stamp');
}
// ---- CTA (lines 15-16)
{const t0=L(15),t1=DUR;const s=scene(GRIDBG,t0,t1);grid(s);
 const tt=plate(s,170,170,'KABHI PAISA ATKA?',{fs:90,bg:YEL});gsap.set(tt,{rotation:-2});
 const post=mk(s,'',`left:520px;top:520px;width:40px;height:620px;background:${INK};border-radius:12px`),base=mk(s,'',`left:400px;top:1120px;width:280px;height:34px;background:${INK};border-radius:12px`);
 const beam=mk(s,'',`left:210px;top:500px;width:660px;height:30px;background:${INK};border-radius:15px;transform-origin:50% 50%`);
 const pivot=mk(s,'',`left:500px;top:480px;width:80px;height:80px;background:${YEL};border:8px solid ${INK};border-radius:50%`);
 const mkPan=(txt,ic)=>{const g=mk(s,'',`left:0;top:0;width:360px;height:420px`);mk(g,`<svg width="360" height="160"><path d="M180 0 L30 152 M180 0 L330 152" stroke="${INK}" stroke-width="7" fill="none"/></svg>`,'left:0;top:0');
  mk(g,`<div style="width:170px;height:150px;margin:0 auto">${ic}</div><div class="an" style="font-size:84px;color:${INK};text-align:center;margin-top:6px">${txt}</div>`,`left:0;top:150px;width:360px;height:270px;padding-top:22px;background:#fff;border:6px solid ${INK};border-radius:26px;box-shadow:0 12px 0 rgba(0,0,0,.28)`);return g};
 const pl=mkPan('HAAN',ICON.warn),pr=mkPan('NA',ICON.check);
 const btn=mk(s,`<div style="display:flex;align-items:center;justify-content:center;gap:26px;height:100%"><div style="width:130px;height:120px">${ICON.bubble}</div><div class="an" style="font-size:112px;color:${INK}">COMMENT KARO</div><div style="width:70px;height:140px">${ICON.arrowd(RED,70)}</div></div>`,`left:60px;top:1230px;width:960px;height:210px;background:#fff;border:7px solid ${INK};border-radius:34px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);
 pop(tt,t0+.1,-2,'stamp');[post,base,beam,pivot].forEach((n,i)=>pop(n,t0+.2+i*.08,0,'tick'));pop(pl,t0+.5,0,'pop');pop(pr,t0+.7,0,'pop');
 pop(btn,L(16)+.1,-1.5,'stamp');
 D.push(t=>{const u=t-t0;const a=Math.sin(u*1.6)*8*sm(0,.8,u);gsap.set(beam,{rotation:a});const r=a*Math.PI/180,cx=540,cy=515,hw=330;
  gsap.set(pl,{x:cx-Math.cos(r)*hw-180,y:cy-Math.sin(r)*hw-6});gsap.set(pr,{x:cx+Math.cos(r)*hw-180,y:cy+Math.sin(r)*hw-6})});
}

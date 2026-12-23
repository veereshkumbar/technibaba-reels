// ===================================================== SCENES (Bank SMS alerts stop for Rs 500 or less from 1 Jan 2027)
function phoneUI(p,x,y,w,h,inner,rot){const d=mk(p,`<div style="position:absolute;left:18px;top:18px;right:18px;bottom:18px;background:#fff;border-radius:34px;overflow:hidden">${inner}</div><div style="position:absolute;left:50%;top:6px;width:110px;height:10px;margin-left:-55px;border-radius:5px;background:#444"></div>`,`left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:${INK};border-radius:52px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);if(rot)gsap.set(d,{rotation:rot});return d}
function xmark(p,x,y,w,h){return mk(p,`<svg viewBox="0 0 ${w} ${h}" width="100%" height="100%"><path d="M16 ${h-16} L${w-16} 16 M16 16 L${w-16} ${h-16}" stroke="${RED}" stroke-width="14" opacity=".9" stroke-linecap="round"/></svg>`,`left:${x}px;top:${y}px;width:${w}px;height:${h}px`)}
function calChip(p,x,y,w,h,mon,day,fs){const d=mk(p,`<div style="width:100%;height:100%;background:#fff;border-radius:16px;border:6px solid ${INK};overflow:hidden"><div class="an" style="background:${RED};color:#fff;font-size:${Math.round(fs*.3)}px;text-align:center;padding:10px 0">${mon}</div><div class="an" style="font-size:${fs}px;text-align:center;color:${INK};padding-top:10px">${day}</div></div>`,`left:${x}px;top:${y}px;width:${w}px;height:${h}px`);d.className='sticker';return d}
function smsIcon(c){return `<svg viewBox="0 0 120 100" width="100%" height="100%"><rect x="8" y="10" width="104" height="66" rx="14" fill="${c}" stroke="${INK}" stroke-width="7"/><path d="M30 74 L24 96 L52 76" fill="${c}" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/><text x="60" y="56" text-anchor="middle" font-family="Anton" font-size="34" fill="#fff">SMS</text></svg>`}
function mailIcon(){return `<svg viewBox="0 0 160 120" width="100%" height="100%"><rect x="8" y="10" width="144" height="100" rx="12" fill="#fff" stroke="${INK}" stroke-width="8"/><path d="M12 16 L80 70 L148 16" fill="none" stroke="${RED}" stroke-width="9" stroke-linejoin="round"/></svg>`}
function toggle(p,x,y,on){const d=mk(p,`<div class="knob" style="position:absolute;top:10px;left:${on?96:10}px;width:84px;height:84px;border-radius:50%;background:#fff;border:6px solid ${INK}"></div>`,`left:${x}px;top:${y}px;width:190px;height:104px;border-radius:52px;background:${on?GREEN:'#bbb'};border:6px solid ${INK}`);return d}

// ---- HOOK (lines 0-1): SMS band from 1 Jan for Rs 500 or less
{const t0=0,t1=L(2);const s=scene(TERRABG,t0,t1,true);dots(s,'rgba(0,0,0,.10)');
 const chip=plate(s,40,120,'23 DEC 2026 - TECH NEWS',{fs:40,bg:INK,fg:'#fff',r:30});
 const ph=phoneUI(s,90,250,480,860,`<div style="position:absolute;left:0;right:0;top:0;height:120px;background:${BLUE}"></div><div class="an" style="position:absolute;left:30px;top:38px;font-size:48px;color:#fff">MESSAGES</div>
  <div class="row0" style="position:absolute;left:22px;right:22px;top:150px;height:150px;border-radius:22px;background:#eef3fb;border:4px solid ${BLUE}"><div class="an" style="position:absolute;left:22px;top:24px;font-size:40px;color:${BLUE}">BANK ALERT</div><div style="position:absolute;left:22px;top:84px;font-weight:900;font-size:36px;color:${INK}">Rs 450 debited - UPI</div></div>
  <div class="row1" style="position:absolute;left:22px;right:22px;top:330px;height:150px;border-radius:22px;background:#eef3fb;border:4px solid ${BLUE}"><div class="an" style="position:absolute;left:22px;top:24px;font-size:40px;color:${BLUE}">BANK ALERT</div><div style="position:absolute;left:22px;top:84px;font-weight:900;font-size:36px;color:${INK}">Rs 120 debited - UPI</div></div>
  <div class="an" style="position:absolute;left:0;right:0;top:560px;text-align:center;font-size:52px;color:#aaa">KOI SMS NAHI</div>`,-3);
 const rows=[ph.querySelector('.row0'),ph.querySelector('.row1')];
 const x=xmark(s,130,390,400,330);
 const big=plate(s,560,330,'SMS BAND',{fs:110,bg:YEL});gsap.set(big,{rotation:4});
 const tag=mk(s,`<div class="an" style="font-size:44px;color:#fff;opacity:.92">UPI PAYMENT</div><div class="an" style="font-size:120px;color:#fff;margin-top:8px;white-space:nowrap">Rs 500</div><div class="an" style="font-size:66px;color:${YEL};margin-top:10px">TAK</div>`,`left:560px;top:540px;width:470px;height:360px;padding:30px 20px 0 92px;background:${RED};border:6px solid ${INK};border-radius:40px 90px 90px 40px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);
 mk(tag,'',`left:26px;top:150px;width:42px;height:42px;border-radius:50%;background:#b94d36;border:6px solid ${INK}`);gsap.set(tag,{rotation:-4});
 const cal=calChip(s,800,950,200,240,'JAN','1',130);
 const se=plate(s,560,1020,'SE',{fs:80,bg:'#fff'});gsap.set(se,{rotation:-3});
 const kat=plate(s,80,1215,'PAISA KATEGA',{fs:84,bg:INK,fg:'#fff'});gsap.set(kat,{rotation:-2});
 const msg=plate(s,330,1345,'MESSAGE NAHI AAYEGA',{fs:66,bg:YEL});gsap.set(msg,{rotation:2});
 pop(ph,.05,-3,'whoosh');pop(big,.25,4,'stamp');pop(tag,.55,-4,'stamp');pop(x,.85,0,'stamp');pop(chip,.2,0,'pop');
 pop(se,1.05,-3,'pop');pop(cal,1.2,6,'pop');const srcs=plate(s,60,1450,'SOURCE: BUSINESS STANDARD, BUSINESS TODAY',{fs:34,bg:'#fff',r:30});pop(srcs,1.45,0,'pop');
 pop(kat,L(1)+.05,-2,'stamp');pop(msg,L(1)+LD(1)*.5,2,'stamp');
 D.push(t=>{gsap.set(ph,{y:Math.sin(t*2.1)*5});const k=sm(.6,1.2,t);rows.forEach(r=>{if(r)r.style.opacity=String(1-k*.75)})});
}
// ---- SOURCE (lines 2-3): RBI rule, threshold Rs 500
{const t0=L(2),t1=L(4);const s=scene(NAVYBG,t0,t1);dots(s,'rgba(255,255,255,.07)');
 const tg=plate(s,60,160,'RBI KA NAYA NIYAM - LAGU 1 JAN 2027',{bg:RED,fg:'#fff',fs:46,r:6});
 const strip=paper(s,60,290,960,230,`<div class="an" style="position:absolute;left:40px;top:30px;font-size:50px;color:${INK}">REVISED GUIDELINES</div><div style="position:absolute;left:40px;top:108px;right:30px;font-size:44px;line-height:1.3;font-weight:800;color:${INK}">Rs 500 se upar: <span style="background:linear-gradient(transparent 18%,rgba(246,201,51,.95) 18%,rgba(246,201,51,.95) 90%,transparent 90%);padding:0 6px">SMS alert zaroori</span></div>`,{seed:23});gsap.set(strip,{rotation:-1.2});tape(strip,-16,-12,180,-10);
 const up=paper(s,90,600,900,330,`<div style="position:absolute;left:40px;top:80px;width:170px;height:170px">${ICON.check}</div><div class="an" style="position:absolute;left:250px;top:50px;font-size:96px;color:${INK}">Rs 501+</div><div class="an" style="position:absolute;left:254px;top:170px;font-size:64px;color:${GREEN}">SMS PAKKA</div>`,{seed:41});gsap.set(up,{rotation:1.5});
 const line=mk(s,`<div class="an" style="position:absolute;right:0;top:-70px;font-size:44px;color:${YEL}">Rs 500 KI LINE</div>`,`left:60px;top:1000px;width:960px;height:14px;background:repeating-linear-gradient(90deg,${YEL} 0 40px,transparent 40px 64px)`);
 const dn=paper(s,90,1080,900,330,`<div style="position:absolute;left:40px;top:80px;width:170px;height:155px">${ICON.warn}</div><div class="an" style="position:absolute;left:250px;top:50px;font-size:96px;color:${INK}">Rs 500 YA KAM</div><div class="an" style="position:absolute;left:254px;top:170px;font-size:64px;color:${RED}">BANK KI MARZI</div>`,{seed:42,bg:'#fff'});gsap.set(dn,{rotation:-1.5});
 pop(tg,t0+.12,0,'stamp');slide(strip,t0+LD(2)*.2,-900,0,-1.2,'whoosh');pop(up,t0+LD(2)*.35,1.5,'pop');
 slide(line,L(3)+.05,900,0,0,'whoosh');pop(dn,L(3)+LD(3)*.35,-1.5,'stamp');
}
// ---- BANKS (lines 4-6): HDFC 1 Jan, ICICI 7 Jan, Canara > Rs 200 debit
{const t0=L(4),t1=L(7);const s=scene(GRIDBG,t0,t1);grid(s);
 const tt=plate(s,120,150,'KAUN SA BANK, KAB SE?',{fs:74,bg:YEL});gsap.set(tt,{rotation:-2});
 const card=(y,name,cm,cd,l1,l2,rot,seed,bg)=>{const c=paper(s,60,y,960,330,`<div style="position:absolute;left:30px;top:40px;width:200px;height:240px;background:#fff;border:6px solid ${INK};border-radius:16px;overflow:hidden"><div class="an" style="background:${RED};color:#fff;font-size:44px;text-align:center;padding:10px 0">${cm}</div><div class="an" style="font-size:130px;text-align:center;color:${INK};padding-top:12px">${cd}</div></div><div class="an" style="position:absolute;left:270px;top:44px;font-size:84px;color:${INK}">${name}</div><div class="an" style="position:absolute;left:272px;top:150px;font-size:54px;color:${RED}">${l1}</div><div style="position:absolute;left:274px;top:224px;right:24px;font-weight:800;font-size:38px;color:#444">${l2}</div>`,{seed,bg:bg||CREAM});gsap.set(c,{rotation:rot});return c};
 const a=card(300,'HDFC BANK','JAN','1','UPI Rs 500 TAK: NO SMS','Email alert jaari',-1.5,71);
 const b=card(670,'ICICI BANK','JAN','7','Rs 500 TAK: NO SMS','Email alert jaari',1.5,72,'#fff');
 const c=card(1040,'CANARA BANK','JAN','1','DEBIT SMS: Rs 200+','Credit SMS: Rs 500+',-1,73);
 const src=plate(s,560,1400,'SOURCE: BUSINESS TODAY, 14 DEC',{fs:34,bg:INK,fg:'#fff',r:30});
 pop(tt,t0+.1,-2,'stamp');slide(a,t0+LD(4)*.15,-900,0,-1.5,'whoosh');slide(b,L(5)+.05,900,0,1.5,'whoosh');slide(c,L(6)+.05,-900,0,-1,'whoosh');pop(src,L(6)+LD(6)*.6,0,'pop');
}
// ---- RISK (lines 7-8): five small debits, zero SMS
{const t0=L(7),t1=L(9);const s=scene(TERRABG,t0,t1);dots(s,'rgba(0,0,0,.10)');
 const tt=plate(s,110,150,'EK DIN, 5 CHHOTE PAYMENT',{fs:70,bg:YEL});gsap.set(tt,{rotation:-2});
 const ph=phoneUI(s,70,290,560,980,`<div class="an" style="position:absolute;left:30px;top:36px;font-size:48px;color:${INK}">PASSBOOK</div>${[0,1,2,3,4].map(i=>`<div class="d${i}" style="position:absolute;left:22px;right:22px;top:${120+i*156}px;height:136px;border-radius:20px;background:#fde3df;border:4px solid ${RED}"><div class="an" style="position:absolute;left:22px;top:38px;font-size:60px;color:${RED}">-Rs 100</div><div class="an" style="position:absolute;right:20px;top:48px;font-size:38px;color:#888">UPI</div></div>`).join('')}`,-2);
 const ds=[0,1,2,3,4].map(i=>ph.querySelector('.d'+i));
 const cnt=paper(s,660,400,360,330,`<div style="position:absolute;left:100px;top:24px;width:160px;height:134px">${smsIcon(BLUE)}</div><div class="an" id="smsn" style="position:absolute;left:0;right:0;top:170px;text-align:center;font-size:120px;color:${INK}">0</div>`,{seed:81,bg:'#fff'});gsap.set(cnt,{rotation:3});
 const tot=mk(s,ICON.star(YEL)+`<div class="an" style="position:absolute;left:0;right:0;top:92px;text-align:center;font-size:58px;line-height:1.05;color:${INK}">Rs 500<br>GAYE</div>`,'left:690px;top:790px;width:320px;height:320px');tot.className='sticker';
 const pn=plate(s,140,1320,'PATA HI NAHI CHALEGA',{fs:84,bg:INK,fg:'#fff'});gsap.set(pn,{rotation:-2});
 pop(tt,t0+.1,-2,'stamp');pop(ph,t0+.25,-2,'whoosh');ds.forEach((d,i)=>pop(d,t0+.5+i*.4,0,'tick'));pop(cnt,t0+.7,3,'pop');
 pop(tot,L(8)+.1,6,'stamp');pop(pn,L(8)+LD(8)*.45,-2,'stamp');
}
// ---- EMAIL (lines 9-10): bank app > Profile > email
{const t0=L(9),t1=L(11);const s=scene(NAVYBG,t0,t1);dots(s,'rgba(255,255,255,.07)');
 const tt=plate(s,110,150,'AAJ HI KARO: STEP 1',{fs:76,bg:YEL});gsap.set(tt,{rotation:-2});
 const ph=phoneUI(s,70,290,520,900,`<div style="position:absolute;left:0;right:0;top:0;height:120px;background:${GREEN}"></div><div class="an" style="position:absolute;left:30px;top:38px;font-size:46px;color:#fff">BANK APP</div>
  <div style="position:absolute;left:50%;top:160px;margin-left:-80px;width:160px;height:160px;border-radius:50%;background:#ddd;border:6px solid ${INK}"></div>
  <div class="an" style="position:absolute;left:0;right:0;top:340px;text-align:center;font-size:58px;color:${INK}">PROFILE</div>
  <div class="em" style="position:absolute;left:24px;right:24px;top:450px;height:130px;border-radius:20px;background:#fff7d6;border:5px solid ${INK}"><div class="an" style="position:absolute;left:20px;top:18px;font-size:34px;color:#777">EMAIL</div><div style="position:absolute;left:20px;top:66px;font-weight:900;font-size:34px;color:${INK}">aapka@email.com</div></div>
  <div style="position:absolute;left:24px;right:24px;top:610px;height:110px;border-radius:20px;background:#f1f1f1;border:4px solid #ccc"><div class="an" style="position:absolute;left:20px;top:30px;font-size:40px;color:#999">MOBILE</div></div>`,-2);
 const ring=mk(s,'',`left:76px;top:722px;width:508px;height:170px;border:9px solid ${YEL};border-radius:30px`);
 const mail=mk(s,mailIcon(),'left:640px;top:420px;width:360px;height:270px');mail.className='sticker';
 const chk=plate(s,620,740,'CHECK KARO',{fs:70,bg:'#fff'});gsap.set(chk,{rotation:3});
 const all=paper(s,90,1240,900,220,`<div class="an" style="position:absolute;left:40px;top:34px;font-size:72px;color:${INK}">EMAIL ALERT:</div><div class="an" style="position:absolute;left:44px;top:120px;font-size:64px;color:${GREEN}">HAR AMOUNT PE JAARI</div>`,{seed:91});gsap.set(all,{rotation:-1});
 pop(tt,t0+.1,-2,'stamp');pop(ph,t0+.3,-2,'whoosh');pop(ring,t0+LD(9)*.6,0,'tick');pop(mail,t0+LD(9)*.7,5,'pop');pop(chk,t0+LD(9)*.85,3,'stamp');
 slide(all,L(10)+.05,-900,0,-1,'whoosh');
 D.push(t=>{const u=t-t0;gsap.set(mail,{y:Math.sin(u*2.4)*8})});
}
// ---- NOTIF (lines 11-12): notifications ON, unknown payment -> bank + 1930
{const t0=L(11),t1=L(13);const s=scene(GRIDBG,t0,t1);grid(s);
 const tt=plate(s,110,150,'STEP 2: NOTIFICATION ON',{fs:72,bg:YEL});gsap.set(tt,{rotation:-2});
 const card=paper(s,70,300,940,300,`<div style="position:absolute;left:40px;top:60px;width:170px;height:170px">${ICON.gear(INK)}</div><div class="an" style="position:absolute;left:240px;top:50px;font-size:60px;color:${INK}">SETTINGS &gt; NOTIFICATIONS</div><div class="an" style="position:absolute;left:240px;top:150px;font-size:70px;color:${BLUE}">BANK APP</div>`,{seed:101,bg:'#fff'});gsap.set(card,{rotation:-1});
 const tg=toggle(s,780,470,true);
 const step3=plate(s,110,690,'STEP 3: ANJAAN PAYMENT?',{fs:66,bg:INK,fg:'#fff'});gsap.set(step3,{rotation:1.5});
 const bank=paper(s,70,830,430,300,`<div style="position:absolute;left:135px;top:30px;width:160px;height:150px"><svg viewBox="0 0 120 110" width="100%" height="100%"><path d="M10 40 L60 8 L110 40Z" fill="${RED}" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/>${[0,1,2,3].map(i=>`<rect x="${20+i*24}" y="46" width="12" height="44" fill="${INK}"/>`).join('')}<rect x="8" y="92" width="104" height="12" fill="${INK}"/></svg></div><div class="an" style="position:absolute;left:0;right:0;top:200px;text-align:center;font-size:62px;color:${INK}">TURANT BANK</div>`,{seed:102});gsap.set(bank,{rotation:-2});
 const help=mk(s,`<div class="an" style="font-size:44px;color:#fff;text-align:center">CYBER HELPLINE</div><div class="an" style="font-size:150px;color:${YEL};text-align:center;margin-top:6px">1930</div>`,`left:540px;top:830px;width:470px;height:300px;padding-top:30px;background:${RED};border:7px solid ${INK};border-radius:34px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);gsap.set(help,{rotation:2});
 const fast=plate(s,190,1300,'JITNI JALDI, UTNA ACHHA',{fs:66,bg:'#fff'});gsap.set(fast,{rotation:-1.5});
 pop(tt,t0+.1,-2,'stamp');slide(card,t0+LD(11)*.2,900,0,-1,'whoosh');pop(tg,t0+LD(11)*.75,0,'tick');
 pop(step3,L(12)+.05,1.5,'stamp');pop(bank,L(12)+LD(12)*.25,-2,'pop');pop(help,L(12)+LD(12)*.5,2,'stamp');pop(fast,L(12)+LD(12)*.75,-1.5,'pop');
 D.push(t=>{const k=sm(t0+LD(11)*.8,t0+LD(11)*.95,t);const kn=tg.querySelector('.knob');if(kn)kn.style.left=(10+86*k)+'px';tg.style.background=k>.5?GREEN:'#bbb'});
}
// ---- CARE (line 13): send to Papa
{const t0=L(13),t1=L(14);const s=scene(TERRABG,t0,t1);dots(s,'rgba(0,0,0,.10)');
 const tt=plate(s,200,160,'PAPA KO BHEJO',{fs:110,bg:YEL});gsap.set(tt,{rotation:-3});
 const ph=phoneUI(s,90,380,480,820,`<div class="an" style="position:absolute;left:30px;top:40px;font-size:46px;color:${INK}">SMS INBOX</div>${[0,1,2].map(i=>`<div style="position:absolute;left:22px;right:22px;top:${130+i*170}px;height:140px;border-radius:20px;background:${i==2?'#eee':'#eef3fb'};border:4px solid ${i==2?'#bbb':BLUE}"><div class="an" style="position:absolute;left:20px;top:44px;font-size:48px;color:${i==2?'#aaa':BLUE}">${i==2?'??? Rs 300':'Rs 800 DEBIT'}</div></div>`).join('')}`,2);
 const q=mk(s,`<div class="an" style="font-size:170px;color:#fff;text-shadow:0 8px 0 rgba(0,0,0,.3)">?</div>`,'left:620px;top:520px');
 const note=paper(s,600,760,420,330,`<div class="an" style="position:absolute;left:0;right:0;top:40px;text-align:center;font-size:58px;line-height:1.15;color:${INK}">SIRF SMS<br>DEKH KE<br>HISAAB?</div>`,{seed:111,bg:'#fff'});gsap.set(note,{rotation:3});
 const w=plate(s,110,1290,'EMAIL + APP BHI DEKHO',{fs:70,bg:INK,fg:'#fff'});gsap.set(w,{rotation:-1.5});
 pop(tt,t0+.1,-3,'stamp');pop(ph,t0+.3,2,'whoosh');pop(q,t0+LD(13)*.4,0,'stamp');pop(note,t0+LD(13)*.5,3,'pop');pop(w,t0+LD(13)*.8,-1.5,'stamp');
}
// ---- CTA (lines 14-15): balance HAAN vs NA
{const t0=L(14),t1=DUR;const s=scene(NAVYBG,t0,t1);dots(s,'rgba(255,255,255,.07)');
 const tt=plate(s,120,170,'EMAIL REGISTERED HAI?',{fs:82,bg:YEL});gsap.set(tt,{rotation:-2});
 const post=mk(s,'',`left:520px;top:520px;width:40px;height:620px;background:${CREAM};border-radius:12px`),base=mk(s,'',`left:400px;top:1120px;width:280px;height:34px;background:${CREAM};border-radius:12px`);
 const beam=mk(s,'',`left:210px;top:500px;width:660px;height:30px;background:${CREAM};border-radius:15px;transform-origin:50% 50%`);
 const pivot=mk(s,'',`left:500px;top:480px;width:80px;height:80px;background:${YEL};border:8px solid ${INK};border-radius:50%`);
 const mkPan=(txt,ic)=>{const g=mk(s,'',`left:0;top:0;width:360px;height:420px`);mk(g,`<svg width="360" height="160"><path d="M180 0 L30 152 M180 0 L330 152" stroke="${CREAM}" stroke-width="7" fill="none"/></svg>`,'left:0;top:0');
  mk(g,`<div style="width:170px;height:150px;margin:0 auto">${ic}</div><div class="an" style="font-size:84px;color:${INK};text-align:center;margin-top:6px">${txt}</div>`,`left:0;top:150px;width:360px;height:270px;padding-top:22px;background:#fff;border:6px solid ${INK};border-radius:26px;box-shadow:0 12px 0 rgba(0,0,0,.28)`);return g};
 const pl=mkPan('HAAN',ICON.check),pr=mkPan('NA',ICON.warn);
 const btn=mk(s,`<div style="display:flex;align-items:center;justify-content:center;gap:26px;height:100%"><div style="width:130px;height:120px">${ICON.bubble}</div><div class="an" style="font-size:112px;color:${INK}">COMMENT KARO</div><div style="width:70px;height:140px">${ICON.arrowd(RED,70)}</div></div>`,`left:60px;top:1230px;width:960px;height:210px;background:#fff;border:7px solid ${INK};border-radius:34px;box-shadow:0 16px 0 rgba(0,0,0,.3)`);
 pop(tt,t0+.1,-2,'stamp');[post,base,beam,pivot].forEach((n,i)=>pop(n,t0+.2+i*.08,0,'tick'));pop(pl,t0+.5,0,'pop');pop(pr,t0+.7,0,'pop');
 pop(btn,L(15)+.05,-1.5,'stamp');
 D.push(t=>{const u=t-t0;const a=Math.sin(u*1.6)*8*sm(0,.8,u);gsap.set(beam,{rotation:a});const r=a*Math.PI/180,cx=540,cy=515,hw=330;
  gsap.set(pl,{x:cx-Math.cos(r)*hw-180,y:cy-Math.sin(r)*hw-6});gsap.set(pr,{x:cx+Math.cos(r)*hw-180,y:cy+Math.sin(r)*hw-6})});
}

# Plain split layout (old look, 14 Dec 2026 5 PM): "Do century, phir bhi haar: farak partnership ke BAAD". IND v SL 1st ODI, Visakhapatnam, 13 Dec 2026.  c = Chotu, b = Techni Baba.
# Script format 2 (not A, not B, actually C): not A 'Ro-Ko fail' (136 + 116), not B 'Lanka ki century' (they also made two), actually C: what came AFTER the partnerships.
# Facts (Yahoo Sports x2, The Express Tribune, India.com, myKhel, ESPNcricinfo headline, 13-14 Dec 2026): India 340 all out (49.5 ov); Kohli 136, Rohit 116, 230 for the 2nd wkt;
# India 276/2 when the stand broke, then 340 all out (276 -> 340 = 8 wickets for 64 runs). SL 345/4 in 42.1 ov, won by 6 wkts with 47 balls left;
# Mendis 123 + Rathnayake 119 = 243 for the 3rd wkt. 2nd ODI Wednesday 16 Dec, Bengaluru.
LINES=[
('q','बाबा! रोहित कोहली दोनों की सेंचुरी, फिर भी इंडिया हारी?','Baba! Rohit Kohli dono ki century, phir bhi India haari?','c',''),
('notab','रोहित कोहली फेल? नहीं! एक सौ छत्तीस, और एक सौ सोलह.','Ro-Ko fail? Nahi! 136 aur 116.','b',''),
('notab','लंका की सेंचुरी? उनकी भी दो. असली फ़र्क, पार्टनरशिप के बाद!','Lanka ki century? Unki bhi do. Asli farak, partnership ke BAAD!','b',''),
('share','रुको! उस दोस्त को भेजो, जो बोले, कोहली ने सौ मारा, जीत पक्की!','Ruko! Us dost ko bhejo, jo bole, Kohli ne sau maara, jeet pakki!','c',''),
('how','इंडिया, दो सौ छिहत्तर पे दो. फिर, तीन सौ चालीस ऑल आउट.','India 276 pe 2. Phir 340 all out.','b',''),
('how','मतलब आखिरी आठ विकेट, सिर्फ़ चौंसठ रन में?','Matlab aakhri 8 wicket, sirf 64 run mein?','c',''),
('end','हाँ. और लंका? मेंडिस और रत्नायके की, दो सौ तैंतालीस की पार्टनरशिप.','Haan. Aur Lanka? Mendis-Rathnayake ki 243 ki partnership.','b',''),
('end','चेज़, बयालीस ओवर में. सैंतालीस गेंद पहले!','Chase 42 over mein. 47 gend pehle!','b',''),
('end','बुधवार बेंगलुरु में, कौन जीतेगा? इंडिया या लंका?','Wednesday Bengaluru mein: INDIA ya LANKA?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='holds up two fingers, then shrugs',rule='hook by 1.5s, payoff visual (2 centuries + LOST) on frame 0',
      keys=[(None,'c','blown','shocked',1),(None,'b','idle','neutral',0),('dono','c','count','shocked',1),('phir','c','shrug','confused',1)],caps=[('baba','*Do century*'),('phir','Phir bhi *haar*?')]),
 dict(emotion='smug',action='stop hand, then counts',rule='format 2: not A (Ro-Ko failed)',
      keys=[(None,'b','stop','smug',1),(None,'c','leanin','confused',0),('nahi','b','count','explaining',1)],caps=[('fail','Ro-Ko *fail*?'),('nahi','136 aur *116*')]),
 dict(emotion='explaining',action='palm, then points down hard',rule='not B (their centuries) + actually C by 10s',
      keys=[(None,'b','palm','explaining',1),(None,'c','leanin','confused',0),('unki','b','count','explaining',1),('asli','b','point','smug',1),('baad','c','blown','shocked',1)],caps=[('lanka','Lanka ki *century*?'),('unki','Unki bhi *do*'),('asli','Farak: partnership ke *BAAD*')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('kohli','c','palm','happy',1)],caps=[('ruko','Us *dost* ko bhejo...'),('kohli','"Sau maara = *jeet pakki*"')]),
 dict(emotion='explaining',action='explains along the scoreboard',rule='one visual: 276/2 -> 340 all out',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('276','b','count','explaining',1),('phir','b','point','explaining',1)],caps=[('india','India *276/2*'),('phir','Phir *340 all out*')]),
 dict(emotion='shocked',action='counts on fingers, blown',rule='hit-stop on 64',hit='64',
      keys=[(None,'c','count','shocked',1),(None,'b','idle','smug',0),('64','c','blown','shocked',1)],caps=[('matlab','Aakhri *8 wicket*'),('sirf','Sirf *64 run*')]),
 dict(emotion='calm',action='nods, explains the partnership',rule='close the loop: their partnership was bigger and set up the chase',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','neutral',0),('mendis','b','explain','explaining',1),('243','b','up','explaining',1)],caps=[('haan','Aur *Lanka*?'),('mendis','*243* ki partnership')]),
 dict(emotion='calm',action='points at the final card',rule='proof numbers; hit-stop on 47',hit='47',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','neutral',0),('47','c','blown','shocked',1)],caps=[('chase','Chase *42.1 over*'),('47','*47 gend* pehle')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('india','b','wave','happy',1)],caps=[('wednesday','Bengaluru, *16 Dec*'),('india','*INDIA ya LANKA?*')]),
]

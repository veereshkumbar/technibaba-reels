# Plain split layout (old look, 4 Dec 2026 5 PM): "30 pe 3, phir bhi 204 chase: gend ka maths". SMAT Super League, Nagpur, Andhra vs Punjab.  c = Chotu, b = Techni Baba.
LINES=[
('q','बाबा! तीस पे तीन, फिर भी दो सौ चार चेज़ हो गया?','Baba! 30 pe 3, phir bhi 204 chase ho gaya?','c',''),
('claim','दोस्त बोलता है, तीन विकेट गए तो मैच गया. गलत!','Dost bolta hai, 3 wicket gaye toh match gaya. Galat!','b',''),
('claim','टी ट्वेंटी में विकेट से ज़्यादा, गेंदें गिनो.','T20 mein wicket se zyada, gendein gino.','b',''),
('share','उस दोस्त को भेजो, जो तीस पे तीन पे टीवी ऑफ़ करता है!','Us dost ko bhejo, jo 30 pe 3 pe TV off karta hai!','c',''),
('how','चाहिए एक सौ चौहत्तर रन, छियानवे गेंद में. यानी हर गेंद पे एक दशमलव आठ.','Chahiye 174 run, 96 gend mein. Yaani har gend pe 1.8.','b',''),
('how','फिर हेब्बार ने अट्ठाईस गेंद में छियासठ मारे. स्ट्राइक रेट दो सौ पैंतीस!','Phir Hebbar ne 28 gend mein 66 maare. Strike rate 235!','b',''),
('how','मतलब हर गेंद पे दो से ज़्यादा रन?','Matlab har gend pe 2 se zyada run?','c',''),
('end','हाँ. रशीद के साथ एक सौ पंद्रह की पार्टनरशिप, और जीत पाँच गेंद पहले.','Haan. Rasheed ke saath 115 ki partnership, aur jeet 5 gend pehle.','b',''),
('end','तीस पे तीन हो, तो आप? टीवी ऑन या ऑफ़?','30 pe 3 ho, toh aap? TV ON ya OFF?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='points at the scoreboard, counts three fingers, then shrugs',rule='hook by 1.5s, payoff visual (30/3 and 204/5 JEETA) on frame 0',
      keys=[(None,'c','point','shocked',1),(None,'b','idle','neutral',0),('3','c','count','shocked',1),('phir','c','shrug','confused',1)],caps=[('baba','*30 pe 3*'),('phir','Phir bhi *204 chase*?')]),
 dict(emotion='stern',action='mimics the friend, then stop hand on GALAT',rule='format 3: common belief then contradict; hit-stop on GALAT',hit='galat',
      keys=[(None,'b','explain','smug',1),(None,'c','idle','neutral',0),('match','b','shrug','sideeye',1),('galat','b','stop','angry',1),('galat','c','blown','shocked',1)],caps=[('dost','"3 gaye toh *match gaya*"'),('galat','*GALAT!*')]),
 dict(emotion='explaining',action='taps the ball, counts',rule='claim lands by 6-10s: balls matter more than wickets',
      keys=[(None,'b','point','explaining',1),(None,'c','leanin','confused',0),('gendein','b','count','explaining',1)],caps=[('t20','Wicket se *zyada*'),('gendein','*Gendein* gino')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('tv','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('30','30 pe 3 = *TV off*?')]),
 dict(emotion='explaining',action='writes a division in the air, counts',rule='one visual: 96 balls fill in, 1.8 per ball',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('174','b','count','explaining',1),('yaani','b','point','explaining',1),('18','c','up','shocked',1)],caps=[('chahiye','*174* run, 96 gend'),('yaani','Har gend pe *1.8*')]),
 dict(emotion='excited',action='swings an imaginary bat, points at the meter',rule='visual change: strike-rate meter overtakes the needed rate; hit-stop on 235',hit='235',
      keys=[(None,'b','up','happy',1),(None,'c','idle','neutral',0),('66','b','point','explaining',1),('235','b','thumb','happy',1),('235','c','blown','shocked',1)],caps=[('phir','Hebbar: *66* (28 gend)'),('strike','Strike rate *235*')]),
 dict(emotion='curious',action='leans in, two fingers up',rule='short reaction beat',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0),('2','c','count','shocked',1)],caps=[('matlab','Har gend pe *2+* run?')]),
 dict(emotion='calm',action='nods, counts, points at the final card',rule='close the loop in the last 20%',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','neutral',0),('partnership','b','explain','explaining',1),('jeet','b','count','explaining',1),('pehle','c','thumb','happy',1)],caps=[('haan','*115* ki partnership'),('jeet','Jeet *5 gend* pehle')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('toh','c','count','happy',1),('ya','b','wave','happy',1)],caps=[('30','30 pe 3 ho toh *aap*?'),('tv','*TV ON ya OFF?*')]),
]

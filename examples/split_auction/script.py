# Plain split layout (old look, 2 Dec 2026 5 PM): "1,220 naam, 66 jagah" IPL 2027 auction maths.  c = Chotu, b = Techni Baba.
LINES=[
('q','बाबा! आईपीएल ऑक्शन में बारह सौ बीस खिलाड़ी. नाम दिया, मतलब आईपीएल पक्का?','Baba! IPL auction mein 1,220 players. Naam diya, matlab IPL pakka?','c',''),
('claim','बिल्कुल नहीं. बारह सौ बीस नाम, और जगह सिर्फ़ छियासठ.','Bilkul nahi. 1,220 naam, aur jagah sirf 66.','b',''),
('claim','मतलब सौ में से लगभग पाँच.','Matlab 100 mein se lagbhag 5.','b',''),
('share','उस दोस्त को भेजो, जो बोलता है रजिस्टर किया तो बिक गया!','Us dost ko bhejo, jo bolta hai register kiya toh bik gaya!','c',''),
('math','हर टीम में ज़्यादा से ज़्यादा पच्चीस खिलाड़ी. दस टीम, यानी ढाई सौ.','Har team mein max 25 players. 10 team, yaani 250.','b',''),
('math','एक सौ चौरासी पहले से टीमों में हैं. बचे सिर्फ़ छियासठ.','184 pehle se teams mein hain. Bache sirf 66.','b',''),
('math','और विदेशी खिलाड़ी?','Aur videshi players?','c',''),
('end','दो सौ इक्यासी विदेशी नाम, जगह सिर्फ़ पच्चीस. सोलह दिसंबर, गोवा में ऑक्शन.','281 videshi naam, jagah sirf 25. 16 December, Goa mein auction.','b',''),
('end','आप बताओ, आपकी टीम को क्या चाहिए? बैटर या बॉलर?','Aap batao, aapki team ko kya chahiye? BATTER ya BOWLER?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='excited',action='points at the big number, then shrugs hopefully',rule='hook by 1.5s, full-screen payoff before the split',
      keys=[(None,'c','point','happy',1),(None,'b','idle','neutral',0),('1220','c','count','shocked',1),('pakka','c','shrug','confused',1)],caps=[('baba','*1,220* players'),('naam','Naam diya = *IPL pakka*?')]),
 dict(emotion='stern',action='stop hand, then points at the 66 card',rule='format 3: contradict the belief, hit-stop on 66',hit='66',
      keys=[(None,'b','stop','smug',1),(None,'c','idle','neutral',0),('1220','b','explain','explaining',1),('66','b','point','explaining',1),('66','c','blown','shocked',1)],caps=[('bilkul','Bilkul *nahi*'),('1220','1,220 naam, jagah *66*')]),
 dict(emotion='explaining',action='counts on fingers at the dot grid',rule='claim lands by 6-10s: 100 mein 5',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('5','b','point','explaining',1)],caps=[('matlab','100 mein se *5*')]),
 dict(emotion='sheepish',action='laughs, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('bik','c','up','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('register','Register = *bik gaya*?')]),
 dict(emotion='explaining',action='counts teams on fingers',rule='one visual: 10 x 25 = 250',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('25','b','count','explaining',1),('10','b','point','explaining',1)],caps=[('har','Har team max *25*'),('10','10 team = *250*')]),
 dict(emotion='explaining',action='points at the filled bar',rule='visual change: 184 filled, 66 left',
      keys=[(None,'b','explain','explaining',0),(None,'c','leanin','confused',0),('184','b','point','explaining',1),('bache','b','count','explaining',1)],caps=[('184','*184* pehle se teams mein'),('bache','Bache sirf *66*')]),
 dict(emotion='curious',action='leans in, hand up',rule='short reaction beat',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0),('videshi','c','up','shocked',1)],caps=[('aur','Aur *videshi*?')]),
 dict(emotion='calm',action='thumb, then points at the board',rule='close the loop in the last 20%, hit on 25',hit='25',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','neutral',0),('25','b','point','explaining',1),('16','b','count','explaining',1)],caps=[('281','281 videshi, jagah *25*'),('16','16 Dec, *Goa*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('batter','b','wave','happy',1)],caps=[('aap','Aapki *team* ko kya chahiye?'),('batter','*BATTER ya BOWLER?*')]),
]

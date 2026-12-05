# Plain split layout (old look, 5 Dec 2026 5 PM): "Rohit-Kohli T20 team mein kyun nahi? Drop nahi, retire." India squads for the Sri Lanka series (BCCI, 4 Dec 2026).  c = Chotu, b = Techni Baba.
LINES=[
('q','बाबा! रोहित कोहली, टी ट्वेंटी टीम में नहीं? ड्रॉप?','Baba! Rohit Kohli, T20 team mein nahi? Drop?','c',''),
('claim','ड्रॉप नहीं. इंजरी भी नहीं. गलत सोचा!','Drop nahi. Injury bhi nahi. Galat socha!','b',''),
('claim','दो हज़ार चौबीस वर्ल्ड कप जीत के, दोनों ने टी ट्वेंटी छोड़ा. जडेजा ने भी.','2024 World Cup jeet ke, dono ne T20I chhoda. Jadeja ne bhi.','b',''),
('share','उस दोस्त को भेजो, जो टी ट्वेंटी टीम में कोहली ढूँढ रहा है!','Us dost ko bhejo, jo T20 team mein Kohli dhoondh raha hai!','c',''),
('how','इसलिए श्रीलंका सीरीज़ में दो टीम. पंद्रह वनडे, पंद्रह टी ट्वेंटी.','Isliye Sri Lanka series mein do team. 15 ODI, 15 T20.','b',''),
('how','और दोनों में सिर्फ़ पाँच नाम कॉमन. यानी कुल पच्चीस खिलाड़ी!','Aur dono mein sirf 5 naam common. Yaani kul 25 khiladi!','b',''),
('how','तो रोहित कोहली को कब देखें?','Toh Rohit Kohli ko kab dekhein?','c',''),
('end','वनडे में. तेरह, सोलह और उन्नीस दिसंबर.','ODI mein. 13, 16 aur 19 December.','b',''),
('end','आप कौनसी सीरीज़ देखोगे? वनडे या टी ट्वेंटी?','Aap kaunsi series dekhoge? ODI ya T20?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='points at the empty T20 card, shrugs',rule='hook by 1.5s, payoff visual (RETIRE 2024 stamp) on frame 0',
      keys=[(None,'c','point','shocked',1),(None,'b','idle','neutral',0),('kohli','c','count','shocked',1),('drop','c','shrug','confused',1)],caps=[('baba','*Rohit-Kohli* T20 mein nahi?'),('drop','*Drop?*')]),
 dict(emotion='stern',action='counts off two wrong guesses, stop hand on GALAT',rule='format 2: not A (drop), not B (injury); hit-stop on GALAT',hit='galat',
      keys=[(None,'b','explain','smug',1),(None,'c','idle','neutral',0),('injury','b','count','sideeye',1),('galat','b','stop','angry',1),('galat','c','blown','shocked',1)],caps=[('drop','Drop nahi. *Injury* nahi.'),('galat','*GALAT* socha!')]),
 dict(emotion='explaining',action='lifts an imaginary trophy, points at the card',rule='claim C lands by 6-10s: retired from T20Is in 2024',
      keys=[(None,'b','up','happy',1),(None,'c','leanin','confused',0),('dono','b','point','explaining',1),('chhoda','b','palm','explaining',1),('jadeja','b','count','explaining',1)],caps=[('2024','2024 WC jeet ke *T20I chhoda*'),('jadeja','*Jadeja* ne bhi')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('kohli','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('jo','T20 mein *Kohli* dhoondh raha')]),
 dict(emotion='explaining',action='two hands = two teams',rule='one visual: two squad cards',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('15','b','count','explaining',1),('t20','b','point','explaining',1)],caps=[('isliye','SL series: *do* team'),('15','15 ODI, *15 T20*')]),
 dict(emotion='excited',action='circles fingers together, big reveal 25',rule='visual change: overlap of 5, total 25; hit-stop on 5',hit='5',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','neutral',0),('5','b','count','happy',1),('25','b','thumb','happy',1),('25','c','blown','shocked',1)],caps=[('aur','Sirf *5* common'),('yaani','Kul *25* khiladi')]),
 dict(emotion='curious',action='leans in',rule='short reaction beat',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0),('kab','c','shrug','confused',1)],caps=[('toh','Rohit-Kohli *kab*?')]),
 dict(emotion='calm',action='counts the dates on fingers',rule='close the loop in the last 20%',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','neutral',0),('13','b','count','explaining',1),('19','c','thumb','happy',1)],caps=[('odi','Sirf *ODI* mein'),('13','*13, 16, 19* Dec')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('odi','c','count','happy',1),('ya','b','wave','happy',1)],caps=[('aap','Aap kaunsi *dekhoge*?'),('odi','*ODI ya T20?*')]),
]

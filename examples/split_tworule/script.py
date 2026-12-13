# Plain split layout (old look, 13 Dec 2026 5 PM): "Over 35 ke baad: sirf EK ball"  c = Chotu, b = Techni Baba.
# Script format 2 (not A, not B, actually C): not a new ball, not both balls, actually ONE ball the bowling side picks (the older one gets used).
# Facts: ICC men's ODI playing conditions from 2 Jul 2025: two new balls for overs 1-34, then the fielding team chooses one of the two
# for overs 35-50 (ICC news; ESPNcricinfo; CricTracker). Reason per ICC: rebalance bat and ball.
# Effect (Gulf News, 19 Oct 2026): half of fast bowlers' full balls in the last 10 overs swing > 1 degree (35% before);
# pace economy in the last 5 overs 8.40 -> 7.95. IND v SL 1st ODI, Visakhapatnam, 13 Dec 2026 (ESPNcricinfo).
LINES=[
('q','बाबा! वनडे में पैंतीस ओवर के बाद, नई बॉल?','Baba! ODI mein 35 over ke baad, nayi ball?','c',''),
('notab','नहीं. नई भी नहीं, दोनों भी नहीं.','Nahi. Nayi bhi nahi, dono bhi nahi.','b',''),
('notab','सिर्फ़ एक बॉल. बॉलिंग टीम चुनती है, अक्सर पुरानी!','Sirf ek ball. Bowling team chunti hai, aksar purani!','b',''),
('share','रुको! उस दोस्त को भेजो, जो बोले, पचास ओवर, दो नई बॉल!','Ruko! Us dost ko bhejo, jo bole, 50 over, do nayi ball!','c',''),
('how','आईसीसी नियम, दो हज़ार पच्चीस से. चौंतीस ओवर तक दो, फिर एक.','ICC niyam, 2025 se. 34 over tak do, phir ek.','b',''),
('how','पर पुरानी क्यों?','Par purani kyun?','c',''),
('how','पुरानी बॉल रिवर्स स्विंग करती है. बल्लेबाज़ फँसता है.','Purani ball reverse swing karti hai. Ballebaaz phansta hai.','b',''),
('end','रिपोर्ट: आखिरी पाँच ओवर में, पेसर्स की इकॉनमी आठ चालीस से, सात पंचानवे.','Report: aakhri 5 over mein, pacers ki economy 8.40 se 7.95.','b',''),
('end','आज विज़ाग में भी. आखिरी दस ओवर, बैट या बॉल?','Aaj Vizag mein bhi. Aakhri 10 over, bat ya ball?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='confused',action='holds up a ball, then shrugs',rule='hook by 1.5s, payoff visual (35+ = 1 BALL) on frame 0',
      keys=[(None,'c','blown','shocked',1),(None,'b','idle','neutral',0),('over','c','point','confused',1),('nayi','c','shrug','confused',1)],caps=[('baba','*35 over* ke baad'),('nayi','*Nayi ball*?')]),
 dict(emotion='smug',action='stop hand, then counts two',rule='format 2: not A (new ball), not B (both balls)',
      keys=[(None,'b','stop','smug',1),(None,'c','leanin','confused',0),('nayi','b','count','explaining',1),('dono','b','palm','explaining',1)],caps=[('nahi','Nayi ball *NAHI*'),('dono','Dono bhi *NAHI*')]),
 dict(emotion='explaining',action='one finger up, then points down hard',rule='actually C by 10s; hit-stop on PURANI',hit='purani',
      keys=[(None,'b','up','explaining',1),(None,'c','leanin','shocked',1),('ek','b','point','smug',1),('purani','c','blown','shocked',1)],caps=[('sirf','Sirf *EK ball*'),('aksar','Aksar *PURANI*')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('nayi','c','palm','happy',1)],caps=[('ruko','Us *dost* ko bhejo...'),('nayi','"50 over, *2 ball*"')]),
 dict(emotion='explaining',action='explains along a timeline',rule='one visual: the 1-34 / 35-50 timeline',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('34','b','count','explaining',1),('phir','b','up','explaining',1)],caps=[('icc','ICC, *July 2025*'),('34','1-34: *2 ball*'),('phir','35-50: *1 ball*')]),
 dict(emotion='curious',action='palms up',rule='plants the last why',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0)],caps=[('par','*Purani* kyun?')]),
 dict(emotion='calm',action='curves a hand through the air',rule='visual change: the swinging ball path; hit-stop on REVERSE',hit='reverse',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('reverse','c','blown','shocked',1),('ballebaaz','b','point','smug',1)],caps=[('purani','*Reverse swing*'),('ballebaaz','Batter *phansta*')]),
 dict(emotion='calm',action='counts the numbers',rule='close the loop in the last 20%: the proof numbers',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('pacers','c','leanin','confused',0),('economy','b','up','explaining',1),('se','b','thumb','happy',1)],caps=[('report','Last *5 over*'),('economy','*8.40 se 7.95*')]),
 dict(emotion='proud',action='points at the comment box',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','count','happy',1),(None,'b','idle','happy',0),('aakhri','c','point','happy',1),('bat','b','wave','happy',1)],caps=[('aaj','Aaj *Vizag* ODI'),('aakhri','*BAT ya BALL?*')]),
]

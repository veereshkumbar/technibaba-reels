# Plain split layout (old look, 10 Dec 2026 5 PM): "Test match, aur DRS hi nahi?" SA women vs India women one-off Test, Gqeberha (9-12 Dec): first women's Test in South Africa with DRS; the 2024 SA-England women's Test had none (only 1 of 21 internationals that season), CSA cited finances + white-ball priority. Day 1: Candler lbw given on review (ball tracking).  c = Chotu, b = Techni Baba.
LINES=[
('q','बाबा! टेस्ट मैच, और डी आर एस ही नहीं?','Baba! Test match, aur DRS hi nahi?','c',''),
('claim','हुआ है. दो हज़ार चौबीस, साउथ अफ्रीका विमेंस टेस्ट, बिना डी आर एस.',"Hua hai. 2024, South Africa women's Test, bina DRS.",'b',''),
('claim','और कल से, इंडिया के ख़िलाफ़, वहाँ पहली बार डी आर एस.','Aur kal se, India ke khilaaf, wahan pehli baar DRS.','b',''),
('share','उस दोस्त को भेजो, जो बोलता है, टेस्ट है तो डी आर एस है!','Us dost ko bhejo, jo bolta hai: Test hai toh DRS hai!','c',''),
('how','पर पहले डी आर एस क्यों नहीं था?','Par pehle DRS kyun nahi tha?','c',''),
('how','रिपोर्ट के मुताबिक़, पैसा. डी आर एस पहले वनडे, टी ट्वेंटी को दिया.','Report ke mutabik, paisa. DRS pehle ODI, T20 ko diya.','b',''),
('end','उस सीज़न के इक्कीस मैच में, सिर्फ़ टेस्ट बिना डी आर एस.','Us season ke 21 match mein, sirf Test bina DRS.','b',''),
('end','अब बोर्ड ख़ुद ख़र्चा दे रहा. और पहले ही दिन, रिव्यू ने नॉट आउट को आउट किया.','Ab board khud kharcha de raha. Aur pehle hi din, review ne NOT OUT ko OUT kiya.','b',''),
('end','तो हर मैच में डी आर एस, ज़रूरी या ख़र्चा?','Toh har match mein DRS: ZAROORI ya KHARCHA?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='points at the TV, hands on head',rule='hook by 1.5s, payoff visual (TV with DRS crossed out) on frame 0',
      keys=[(None,'c','point','shocked',1),(None,'b','idle','neutral',0),('test','c','count','shocked',1),('drs','c','shrug','confused',1)],caps=[('baba','*TEST* match'),('aur','Aur *DRS* hi nahi?')]),
 dict(emotion='stern',action='raises a finger, nods',rule='format 3: belief broken by a real case; hit-stop on BINA',hit='bina',
      keys=[(None,'b','up','smug',1),(None,'c','blown','shocked',1),('2024','b','explain','explaining',1),('bina','b','stop','sideeye',1)],caps=[('hua','*2024*: SA vs ENG'),('bina','*BINA* DRS')]),
 dict(emotion='explaining',action='points at the TV turning on',rule='claim lands by 6-10s: first DRS women Test in SA; hit-stop on PEHLI',hit='pehli',
      keys=[(None,'b','point','explaining',1),(None,'c','leanin','confused',0),('kal','b','up','explaining',1),('india','b','count','explaining',1),('pehli','c','blown','shocked',1)],caps=[('aur','*INDIA* ke khilaaf'),('pehli','*PEHLI BAAR* DRS')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('bolta','b','shrug','smug',1),('test','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('jo','"Test hai toh *DRS*"')]),
 dict(emotion='curious',action='leans in, shrugs',rule='plants the why at the share ask: why was there none?',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0),('drs','c','count','confused',1),('kyun','c','shrug','confused',1)],caps=[('par','DRS *kyun* nahi tha?')]),
 dict(emotion='explaining',action='rubs fingers (money), then counts',rule='one visual: who got DRS in 2024: ODI/T20 yes, Test no',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('mutabik','c','leanin','confused',1),('paisa','b','count','smug',1),('odi','b','point','explaining',1),('diya','c','blown','shocked',1)],caps=[('report','Report: *PAISA*'),('drs','Pehle *ODI, T20*')]),
 dict(emotion='calm',action='points at a grid of 21 tiles',rule='visual change: 20 ticks, 1 cross',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('21','b','count','explaining',1),('sirf','b','up','sideeye',1),('bina','c','shrug','shocked',1)],caps=[('us','*21* international match'),('sirf','Sirf *TEST* bina DRS')]),
 dict(emotion='proud',action='thumbs up, then points at the review card',rule='close the loop in the last 20%: board pays now, review flipped NOT OUT to OUT on day 1',
      keys=[(None,'b','thumb','happy',1),(None,'c','idle','neutral',0),('khud','b','explain','explaining',1),('pehle','c','leanin','confused',1),('review','b','point','explaining',1),('kiya','c','blown','shocked',1)],caps=[('ab','Ab board ka *kharcha*'),('aur','Day 1: review se *OUT*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('zaroori','c','count','happy',1),('kharcha','b','wave','happy',1)],caps=[('toh','Har match mein *DRS*'),('zaroori','*ZAROORI ya KHARCHA?*')]),
]

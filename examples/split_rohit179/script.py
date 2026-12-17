# Plain split layout (old look, 17 Dec 2026 5 PM): "179 run. Har gend pe chauka-chakka? Nahi." IND v SL 2nd ODI, Bengaluru, 16 Dec 2026.  c = Chotu, b = Techni Baba.
# Script format 3 (common belief -> contradict): belief 'Rohit ke 179 = har gend pe chauka-chakka' -> '95 gend pe sirf 49 run'. Question at 6 s: 'toh 179 bane kaise?' answered last (27 boundary balls = 130 runs; the 150+ record).
# Facts (16-17 Dec 2026): myKhel, NewsX, Outlook India: Rohit 179 off 122 balls, 16 fours, 11 sixes; India 397/8, won by 96, series 1-1; ninth ODI 150+ (most ever): Warner 7, Tendulkar/Gayle/Kohli 5 (myKhel, NewsX).
# Arithmetic (ours): 16x4=64 + 11x6=66 = 130 runs off 27 balls; 179-130 = 49 runs off 122-27 = 95 balls. 1st ODI Rohit 116 (Yahoo/Express Tribune, 13 Dec). 3rd ODI Sat 19 Dec, Ahmedabad, 2 PM (CricketAddictor).
LINES=[
('q','बाबा! रोहित के एक सौ उन्यासी! मतलब हर गेंद पे चौका छक्का!','Baba! Rohit ke 179! Matlab har gend pe chauka-chakka!','c',''),
('notab','नहीं. पंचानवे गेंदों पे, सिर्फ़ उनचास रन.','Nahi. 95 gend pe sirf 49 run.','b',''),
('notab','तो फिर एक सौ उन्यासी बने कैसे?','Toh phir 179 bane kaise?','c',''),
('share','उस दोस्त को भेजो, जो बोले, रोहित बस छक्के मारता है!','Us dost ko bhejo, jo bole, Rohit bas chhakke maarta hai!','c',''),
('how','रिपोर्ट्स के मुताबिक, एक सौ बाईस गेंद. सोलह चौके, ग्यारह छक्के.','Reports ke mutabik: 122 gend, 16 chauke, 11 chhakke.','b',''),
('how','चौकों से चौंसठ, छक्कों से छियासठ. कुल एक सौ तीस.','Chaukon se 64, chhakkon se 66. Kul 130.','b',''),
('end','यानी सिर्फ़ सत्ताईस गेंदों पे, एक सौ तीस! बाकी पे, स्ट्राइक घुमाई.','Yaani sirf 27 gend pe 130! Baaki pe strike ghumai.','b',''),
('end','इसी से, नौ बार एक सौ पचास प्लस. वनडे में सबसे ज़्यादा.','Isi se 9 baar 150 plus. ODI mein sabse zyada.','b',''),
('end','शनिवार अहमदाबाद में, सेंचुरी की हैट्रिक? होगी या नहीं?','Saturday Ahmedabad mein century ki hat-trick? HOGI ya NAHI?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='excited',action='arms up, celebrates the 179',rule='hook by 1.5s, payoff visual (27 gend / 95 gend / 49 ?) on frame 0',
      keys=[(None,'c','blown','shocked',1),(None,'b','idle','neutral',0),('matlab','c','up','happy',1)],caps=[('baba','Rohit ke *179*!'),('matlab','Har gend pe *chauka-chakka*?')]),
 dict(emotion='smug',action='stop hand, then counts',rule='format 3: contradict the belief; hit-stop on 49',hit='49',
      keys=[(None,'b','stop','smug',1),(None,'c','leanin','confused',0),('95','b','count','explaining',1),('49','c','blown','shocked',1)],caps=[('nahi','*Nahi.*'),('95','95 gend: sirf *49 run*')]),
 dict(emotion='confused',action='shrugs, leans in',rule='plant the question: how 179 then?',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('bane','c','leanin','confused',1)],caps=[('toh','Toh *179*'),('bane','bane *kaise*?')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('rohit','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('rohit','"Rohit bas *chhakke*"')]),
 dict(emotion='explaining',action='explains along the scoreboard',rule='one visual: innings card 122 / 16 / 11',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('122','b','point','explaining',1),('16','b','count','explaining',1),('11','c','blown','shocked',1)],caps=[('reports','*122* gend'),('16','16 chauke, *11 chhakke*')]),
 dict(emotion='explaining',action='counts on fingers, adds up',rule='one visual: 64 + 66 = 130',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('chhakkon','b','palm','explaining',1),('kul','b','point','smug',1)],caps=[('chaukon','4 x 16 = *64*'),('chhakkon','6 x 11 = *66*'),('kul','Kul *130*')]),
 dict(emotion='calm',action='points to the ball bar; hit-stop on 130',rule='close the loop: 27 balls = 130, 95 balls = 49',hit='130',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('sirf','b','point','explaining',1),('27','b','count','explaining',1),('130','c','blown','shocked',1),('baaki','b','palm','explaining',1),('strike','c','thumb','happy',1)],caps=[('yaani','*27 gend* = 130 run'),('baaki','Baaki: *strike ghumai*')]),
 dict(emotion='proud',action='thumbs up, record board',rule='the payoff record, last 20%',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','happy',0),('9','b','count','smug',1),('odi','b','point','explaining',1),('sabse','c','up','happy',1)],caps=[('isi','*9 baar* 150+'),('odi','ODI mein *sabse zyada*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('hogi','b','wave','happy',1)],caps=[('saturday','Saturday: *hat-trick*?'),('hogi','*HOGI ya NAHI?*')]),
]

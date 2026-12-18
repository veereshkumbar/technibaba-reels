# Plain split layout (old look, 18 Dec 2026 5 PM): "Catch pakda, phir bhi NOT OUT?" AUS v NZ Tests, Perth (10 Dec) vs Adelaide (18 Dec 2026). c = Chotu, b = Techni Baba.
# Script format 2 (not A, not B, actually C): not the umpire's eyes, not Smith cheating -> the camera could not prove it. Question at 6 s: 'camera kaise chooka?' answered last (long lens + slope illusion; no soft signal since 1 Jun 2023, doubt -> batter).
# Facts: Wisden, IANS, CricketWinner (10 Dec 2026): Perth 1st Test day 2, Conway edge off debutant Rocchiccioli, Smith low catch at slip, TV umpire Adrian Holdstock NOT OUT; Smith: "I wasn't sure", slowed-down replay "a little iffy" (IANS).
# Soft signal scrapped from 1 Jun 2023 (ESPNcricinfo, Wisden, Tribune). Replay illusion: long lens + ground slope (The Roar). Today: Smith one-handed catch, Mitchell c Smith b Starc, Adelaide day 2 (ABC, Stuff, CricketTimes, 18 Dec 2026).
LINES=[
('q','बाबा! स्मिथ ने कैच पकड़ा, फिर भी नॉट आउट!','Baba! Smith ne catch pakda, phir bhi NOT OUT!','c',''),
('notab','अंपायर अंधा नहीं. स्मिथ ने चीटिंग भी नहीं की.','Umpire andha nahi. Smith ne cheating bhi nahi ki.','b',''),
('notab','असली वजह? कैमरा साबित नहीं कर पाया.','Asli wajah? Camera saabit nahi kar paaya.','b',''),
('notab','कैमरा? वो कैसे चूका?','Camera? Woh kaise chooka?','c',''),
('share','उस दोस्त को भेजो, जो हर लो कैच पे बोले, क्लीन था!','Us dost ko bhejo, jo har low catch pe bole, clean tha!','c',''),
('how','रिपोर्ट्स के मुताबिक, पर्थ टेस्ट. कॉनवे का एज, स्मिथ ने घास के पास पकड़ा.','Reports ke mutabik, Perth Test. Conway ka edge, Smith ne ghaas ke paas pakda.','b',''),
('why','एक्सपर्ट्स कहते हैं, लंबा लेंस और ढलान वाली ज़मीन, गेंद को घास पे दिखा देते हैं.','Experts kehte hain: lamba lens aur dhalaan wali zameen, gend ko ghaas pe dikha dete hain.','b',''),
('rule','और दो हज़ार तेईस से सॉफ्ट सिग्नल खत्म. साबित नहीं, तो फ़ायदा बैट्समैन को.','Aur 2023 se soft signal khatam. Saabit nahi, toh fayda batsman ko.','b',''),
('end','आज एडिलेड में स्मिथ का कैच, सीधा आउट. और पर्थ वाला? आउट या नॉट आउट?','Aaj Adelaide mein Smith ka catch seedha OUT. Aur Perth wala? OUT ya NOT OUT?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='arms out, outraged',rule='hook by 1.5s, payoff visual (CATCH vs NOT OUT) on frame 0',
      keys=[(None,'c','blown','shocked',1),(None,'b','idle','neutral',0),('phir','c','up','angry',1)],caps=[('baba','Smith ka *catch*'),('phir','Phir bhi *NOT OUT*?')]),
 dict(emotion='calm',action='stop hand, shakes head',rule='format 2: not A, not B',
      keys=[(None,'b','stop','smug',1),(None,'c','leanin','confused',0),('smith','b','palm','explaining',1)],caps=[('umpire','Umpire *andha*? Nahi'),('smith','Smith *cheating*? Nahi')]),
 dict(emotion='smug',action='points up: the claim C; hit-stop on camera',rule='claim by 6-10s; hit-stop',hit='camera',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','confused',0),('camera','c','blown','shocked',1)],caps=[('asli','*Asli* wajah?'),('camera','*CAMERA* saabit nahi kar paaya')]),
 dict(emotion='confused',action='shrugs',rule='plant the question: how did the camera miss?',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kaise','c','leanin','confused',1)],caps=[('camera','Camera *kaise* chooka?')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('clean','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('clean','"*Clean* tha!"')]),
 dict(emotion='explaining',action='explains the Perth catch',rule='one visual: slip catch near the grass',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('conway','b','point','explaining',1),('ghaas','c','leanin','confused',1)],caps=[('reports','*Perth* Test'),('conway','Ghaas ke *paas* catch')]),
 dict(emotion='explaining',action='draws the camera line',rule='answer the why: lens + slope illusion',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('lamba','b','point','explaining',1),('dhalaan','c','leanin','confused',1),('ghaas','c','blown','shocked',1)],caps=[('experts','*Lamba lens* + dhalaan'),('gend','Gend ghaas pe *dikhti*')]),
 dict(emotion='calm',action='rule board; hit-stop on fayda',rule='close the loop: no soft signal, doubt = not out',hit='fayda',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('saabit','b','palm','explaining',1),('fayda','c','thumb','happy',1)],caps=[('aur','2023: *soft signal* khatam'),('saabit','Doubt = *NOT OUT*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','up','happy',1),(None,'b','idle','happy',0),('aur','c','point','happy',1),('out','b','wave','happy',1),('perth','c','shrug','confused',1),('ya','b','thumb','happy',1)],caps=[('aaj','Adelaide: *OUT*'),('aur','*Perth* wala?'),('ya','*OUT ya NOT OUT?*')]),
]

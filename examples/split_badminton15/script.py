# Plain split layout (old look, 9 Dec 2026 5 PM): "Badminton mein 21 point khatam?" BWF 3x15 scoring from 4 Jan 2027; World Tour Finals Hangzhou (9-13 Dec) is the last big 21-point event; Lakshya beat World No. 1 Kunlavut 21-10, 21-12 today.  c = Chotu, b = Techni Baba.
LINES=[
('q','बाबा! बैडमिंटन में इक्कीस पॉइंट ख़त्म?','Baba! Badminton mein 21 point khatam?','c',''),
('claim','हाँ. चार जनवरी से, न इक्कीस, न ग्यारह.','Haan. 4 January se, na 21, na 11.','b',''),
('claim','अब गेम पंद्रह पॉइंट का. तीन में से दो गेम जीतो.','Ab game 15 point ka. Teen mein se do game jeeto.','b',''),
('share','उस दोस्त को भेजो, जो संडे को इक्कीस वाला गेम खेलता है!','Us dost ko bhejo, jo Sunday ko 21 wala game khelta hai!','c',''),
('how','आज लक्ष्य ने नंबर वन को इक्कीस दस, इक्कीस बारह से हराया. आख़िरी इक्कीस वाला टूर्नामेंट.','Aaj Lakshya ne No. 1 ko 21-10, 21-12 se haraya. Aakhri 21 wala tournament.','b',''),
('how','पर पंद्रह क्यों? इक्कीस में दिक्कत क्या?','Par 15 kyun? 21 mein dikkat kya?','c',''),
('end','लंबे मैच, प्लेयर्स के मुताबिक़ अस्सी नब्बे मिनट. पंद्रह में प्रेशर जल्दी.','Lambe match, players ke mutabik 80-90 minute. 15 mein pressure jaldi.','b',''),
('end','चौदह चौदह पे, दो पॉइंट की लीड चाहिए. बीस बीस पे, अगला पॉइंट जीता.','14-14 pe, do point ki lead chahiye. 20-20 pe, agla point jeeta.','b',''),
('end','तो अगले साल पंद्रह! आपको क्या पसंद, पंद्रह या इक्कीस?','Toh agle saal 15! Aapko kya pasand: 15 ya 21?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='points at the scoreboard, hands on head',rule='hook by 1.5s, payoff visual (21 struck, 15 on the board) on frame 0',
      keys=[(None,'c','point','shocked',1),(None,'b','idle','neutral',0),('badminton','c','count','shocked',1),('khatam','c','shrug','confused',1)],caps=[('baba','Badminton mein *21*'),('point','Point *KHATAM*?')]),
 dict(emotion='stern',action='stop hand, counts off 21 and 11',rule='format 2: not 21, not 11; hit-stop on 21',hit='21',
      keys=[(None,'b','stop','smug',1),(None,'c','blown','shocked',1),('january','b','explain','explaining',1),('11','b','up','sideeye',1)],caps=[('haan','*4 JANUARY* se'),('na','Na 21, na *11*')]),
 dict(emotion='explaining',action='shows 15 on fingers, then 2 of 3',rule='claim lands by 6-10s: game to 15, best of 3; hit-stop on 15',hit='15',
      keys=[(None,'b','count','explaining',1),(None,'c','leanin','confused',0),('15','b','point','explaining',1),('teen','c','blown','shocked',1)],caps=[('ab','Ab game *15* ka'),('teen','*Best of 3*')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('sunday','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('jo','"Sunday ko *21*"')]),
 dict(emotion='proud',action='thumbs up, then points at the board',rule='one visual: result card Hangzhou, Lakshya 21-10 21-12',
      keys=[(None,'b','explain','happy',1),(None,'c','idle','neutral',0),('lakshya','b','up','happy',1),('no','b','count','explaining',1),('2110','c','thumb','happy',1),('2112','b','point','happy',1),('aakhri','b','point','explaining',1)],caps=[('aaj','*LAKSHYA* ne No. 1 ko haraya'),('aakhri','Aakhri *21* wala')]),
 dict(emotion='curious',action='leans in, shrugs',rule='plants the why: what is wrong with 21?',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0),('21','c','shrug','confused',1)],caps=[('par','*15* kyun?'),('21','21 mein *dikkat*?')]),
 dict(emotion='explaining',action='taps the wrist, stopwatch',rule='visual change: stopwatch 80-90 min vs pressure earlier',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('80','b','count','explaining',1),('pressure','b','point','smug',1),('jaldi','c','blown','shocked',1)],caps=[('lambe','*80-90 min* tak'),('15','Pressure *jaldi*')]),
 dict(emotion='calm',action='counts two fingers, then one',rule='close the loop in the last 20%: 14-14 needs +2, 20-20 next point wins',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('lead','b','up','explaining',1),('2020','b','cross','smug',1),('agla','c','shrug','shocked',1)],caps=[('1414','14-14: *+2 lead*'),('2020','20-20: *agla point*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('aapko','c','count','happy',1),('15','b','wave','happy',1),('ya','c','palm','happy',1)],caps=[('toh','Agle saal *15*'),('aapko','*15 ya 21?*')]),
]

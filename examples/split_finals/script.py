# Plain split layout (old look, 6 Dec 2026 5 PM): "6 final, trophy sirf 2?" SMAT 2026 final, Baroda vs Andhra, Jamtha (Nagpur).  c = Chotu, b = Techni Baba.
LINES=[
('q','बाबा! बड़ौदा आज छठा फ़ाइनल खेल रहा है. ट्रॉफ़ी पक्की?','Baba! Baroda aaj chhatha final khel raha hai. Trophy pakki?','c',''),
('claim','दोस्त बोलता है, ज़्यादा फ़ाइनल मतलब ट्रॉफ़ी पक्की. गलत!','Dost bolta hai, zyada final matlab trophy pakki. Galat!','b',''),
('claim','बड़ौदा ने पाँच फ़ाइनल खेले. ट्रॉफ़ी सिर्फ़ दो.','Baroda ne paanch final khele. Trophy sirf do.','b',''),
('share','उस दोस्त को भेजो, जो बोलता है फ़ाइनल का एक्सपीरियंस ही ट्रॉफ़ी है!','Us dost ko bhejo, jo bolta hai final ka experience hi trophy hai!','c',''),
('how','पहले दो फ़ाइनल जीते. फिर लगातार तीन हारे.','Pehle do final jeete. Phir lagaatar teen haare.','b',''),
('how','और आंध्रा का ये पहला फ़ाइनल है. पर सुपर लीग में तीन में तीन जीत.','Aur Andhra ka ye pehla final hai. Par Super League mein teen mein teen jeet.','b',''),
('how','और बड़ौदा का फ़ॉर्म?','Aur Baroda ka form?','c',''),
('end','वो भी तीन में तीन. फ़ाइनल एक ही मैच है, पुराने फ़ाइनल रन नहीं बनाते.','Woh bhi teen mein teen. Final ek hi match hai, purane final run nahi banate.','b',''),
('end','तो आज कौन जीतेगा? एक्सपीरियंस या फ़ॉर्म?','Toh aaj kaun jeetega? Experience ya form?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='points at the finals board, counts six fingers',rule='hook by 1.5s, payoff visual (6 finals, 2 trophies) on frame 0',
      keys=[(None,'c','point','shocked',1),(None,'b','idle','neutral',0),('chhatha','c','count','shocked',1),('trophy','c','shrug','confused',1)],caps=[('baba','Baroda: *6th final*'),('trophy','Trophy *pakki*?')]),
 dict(emotion='stern',action='mimics the friend, then stop hand on GALAT',rule='format 3: common belief then contradict; hit-stop on GALAT',hit='galat',
      keys=[(None,'b','explain','smug',1),(None,'c','idle','neutral',0),('matlab','b','shrug','sideeye',1),('galat','b','stop','angry',1),('galat','c','blown','shocked',1)],caps=[('dost','"Zyada final = *trophy*"'),('galat','*GALAT!*')]),
 dict(emotion='explaining',action='counts five, then two fingers',rule='claim lands by 6-10s: 5 finals, only 2 trophies; hit-stop on DO',hit='do',
      keys=[(None,'b','count','explaining',1),(None,'c','leanin','confused',0),('trophy','b','point','explaining',1),('do','c','blown','shocked',1)],caps=[('baroda','*5* final khele'),('trophy','Trophy sirf *2*')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('experience','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('experience','"Experience = *trophy*"')]),
 dict(emotion='explaining',action='ticks two, crosses three on the timeline',rule='one visual: the 5-final timeline fills in',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('jeete','b','thumb','happy',1),('teen','b','count','confused',1),('haare','c','shrug','shocked',1)],caps=[('pehle','Pehle *2 jeet*'),('phir','Phir *3 haar*')]),
 dict(emotion='explaining',action='points to the other side of the board',rule='visual change: Andhra card, 0 finals but 3/3',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','neutral',0),('pehla','b','up','explaining',1),('teen','b','count','happy',1)],caps=[('aur','Andhra: *pehla* final'),('par','Super League *3/3*')]),
 dict(emotion='curious',action='leans in',rule='short reaction beat',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0)],caps=[('aur','Aur Baroda ka *form*?')]),
 dict(emotion='calm',action='nods, one finger up',rule='close the loop in the last 20%',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','neutral',0),('final','b','up','explaining',1),('purane','b','explain','explaining',1),('run','c','thumb','happy',1)],caps=[('woh','Baroda bhi *3/3*'),('final','Final = *ek match*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('kaun','c','count','happy',1),('ya','b','wave','happy',1)],caps=[('toh','Aaj kaun *jeetega*?'),('experience','*EXPERIENCE ya FORM?*')]),
]

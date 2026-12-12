# Plain split layout (old look, 12 Dec 2026 5 PM): "Kohli ka Vizag average 108. Har match mein 108?"  c = Chotu, b = Techni Baba.
# Script format 2 (not A, not B, actually C): not "108 every match" (only 652 runs in 8 innings), not "century every time" (only 3), actually: out only 6 times.
# Facts: Kohli at Visakhapatnam ODIs: 8 innings, 652 runs, average 108.66, 3 hundreds (News24, 6 Dec 2026).
# Before Dec 2025: 7 innings, 587 runs, avg 97.83, 3 hundreds (NewsBytes, Navbharat Live, 5 Dec 2025) -> 6 dismissals; incl. 157* vs WI 2018 (Navbharat).
# 6 Dec 2025 vs SA at Vizag: Kohli 65 off 45, India 271/1, won by 9 wickets, Rohit the only wicket (Al Jazeera, ESPNcricinfo) -> 65*.
# 587+65 = 652; 652/6 = 108.67; 652/8 = 81.5. 1st ODI IND v SL: 13 Dec 2026, ACA-VDCA Stadium, Visakhapatnam, 2 PM IST (IANS, 12 Dec 2026).
LINES=[
('q','बाबा! कोहली का विज़ाग एवरेज, एक सौ आठ! मतलब हर मैच में सौ?','Baba! Kohli ka Vizag average, ek sau aath! Matlab har match mein sau?','c',''),
('notab','नहीं. आठ इनिंग्स, कुल छह सौ बावन रन. हर बार सौ नहीं.','Nahi. Aath innings, kul chhah sau baavan run. Har baar sau nahi.','b',''),
('notab','सेंचुरी भी सिर्फ़ तीन. असली राज़: सिर्फ़ छह बार आउट!','Century bhi sirf teen. Asli raaz: sirf chhah baar out!','b',''),
('share','रुको! उस दोस्त को भेजो, जो बोले, एवरेज मतलब हर मैच का स्कोर!','Ruko! Us dost ko bhejo, jo bole, average matlab har match ka score!','c',''),
('how','एवरेज में रन को, इनिंग्स से नहीं, आउट से भाग देते हैं.','Average mein run ko, innings se nahi, out se bhaag dete hain.','b',''),
('how','आठ इनिंग्स, पर दो बार नॉट आउट. एक सौ सत्तावन, और पिछले साल पैंसठ.','Aath innings, par do baar not out. Ek sau sattaavan, aur pichhle saal painsath.','b',''),
('how','तो असली हिसाब?','Toh asli hisaab?','c',''),
('end','छह सौ बावन भाग छह, एक सौ आठ. हर इनिंग का औसत, करीब इक्यासी.','Chhah sau baavan bhaag chhah, ek sau aath. Har inning ka ausat, kareeb ikyaasi.','b',''),
('end','कल विज़ाग में पहला वनडे. कोहली के, फिफ्टी या हंड्रेड?','Kal Vizag mein pehla ODI. Kohli ke, fifty ya hundred?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='hands on head, then shrug',rule='hook by 1.5s, payoff visual (average 108 scoreboard) on frame 0',
      keys=[(None,'c','blown','shocked',1),(None,'b','idle','neutral',0),('average','c','point','shocked',1),('matlab','c','shrug','confused',1)],caps=[('baba','Vizag average *108*'),('matlab','Har match *108*?')]),
 dict(emotion='smug',action='stop hand, then counts on fingers',rule='format 2 not A: only 652 runs in 8 innings',
      keys=[(None,'b','stop','smug',1),(None,'c','leanin','confused',0),('aath','b','count','explaining',1),('har','b','palm','explaining',1)],caps=[('nahi','*NAHI*. 8 innings'),('kul','Kul *652* run')]),
 dict(emotion='explaining',action='one finger up, then points down hard',rule='not B then C by 10s; hit-stop on OUT',hit='out',
      keys=[(None,'b','up','explaining',1),(None,'c','leanin','shocked',1),('asli','b','point','smug',1),('out','c','blown','shocked',1)],caps=[('century','Century sirf *3*'),('asli','Sirf *6 baar OUT*')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('average','c','palm','happy',1)],caps=[('ruko','Us *dost* ko bhejo...'),('average','"Average = *har match*"')]),
 dict(emotion='explaining',action='explains with a dividing gesture',rule='one visual: the formula card',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('innings','b','stop','explaining',1),('out','b','point','explaining',1)],caps=[('average','Run / *OUT*'),('innings','Innings se *nahi*')]),
 dict(emotion='calm',action='counts two, then thumbs up',rule='visual change: two NOT OUT chips; hit-stop on NOT',hit='not',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('not','c','blown','shocked',1),('ek','b','up','explaining',1),('pichhle','b','thumb','explaining',1)],caps=[('aath','2 baar *NOT OUT*'),('ek','157 aur 65, *not out*')]),
 dict(emotion='curious',action='palms up',rule='short reaction beat, plants the last why',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0)],caps=[('toh','Toh *asli* hisaab?')]),
 dict(emotion='calm',action='writes the division in the air',rule='close the loop in the last 20%: 652/6 = 108, 652/8 = 81',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('bhaag','b','up','explaining',1),('har','b','thumb','happy',1)],caps=[('chhah','652 / 6 = *108*'),('har','Per innings *~81*')]),
 dict(emotion='proud',action='points at the comment box',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','count','happy',1),(None,'b','idle','happy',0),('kohli','c','point','happy',1),('fifty','b','wave','happy',1)],caps=[('kal','Kal *Vizag* ODI'),('kohli','*FIFTY ya HUNDRED?*')]),
]

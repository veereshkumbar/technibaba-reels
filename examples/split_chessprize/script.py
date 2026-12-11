# Plain split layout (old look, 11 Dec 2026 5 PM): "Gukesh title haar gaya. Toh khaali haath?" World Chess Championship 2026 prize split.  c = Chotu, b = Techni Baba.
# Facts: Sindarov beat Gukesh 7.5-5.5, title clinched with a draw in Game 13 (10 Dec, Geneva); wins Sindarov 3 (G5, G6, G12), Gukesh 1 (G11), 9 draws; prize Sindarov $1,450,000, Gukesh $1,050,000 (Chess.com, 10 Dec 2026). Prize fund $2.5M; $200,000 per game won, remainder split equally (Wikipedia, WCC 2026 regulations). Result: Tribune, myKhel, ESPN (10-11 Dec 2026).
LINES=[
('q','बाबा! गुकेश टाइटल हार गया. तो खाली हाथ घर?','Baba! Gukesh title haar gaya. Toh khaali haath ghar?','c',''),
('claim','खाली हाथ? रिपोर्ट के मुताबिक, गुकेश को मिले, दस लाख पचास हज़ार डॉलर!','Khaali haath? Report ke mutabik, Gukesh ko mile, das lakh pachaas hazaar dollar!','b',''),
('claim','और चैंपियन सिंदारोव को, चौदह लाख पचास हज़ार. फ़र्क सिर्फ़ चार लाख.','Aur champion Sindarov ko, chaudah lakh pachaas hazaar. Farak sirf chaar lakh.','b',''),
('share','उस दोस्त को भेजो, जो बोले, हारने वाले को कुछ नहीं!','Us dost ko bhejo, jo bole, haarne wale ko kuch nahi!','c',''),
('how','नियम: हर जीती गेम के, दो लाख डॉलर.','Niyam: har jeeti game ke, do lakh dollar.','b',''),
('how','सिंदारोव की तीन जीत, छह लाख. गुकेश की एक, दो लाख.','Sindarov ki teen jeet, chhah lakh. Gukesh ki ek, do lakh.','b',''),
('how','और बाकी पैसा?','Aur baaki paisa?','c',''),
('end','बचे सत्रह लाख, आधा-आधा. साढ़े आठ लाख.','Bache satrah lakh, aadha-aadha. Saadhe aath lakh.','b',''),
('end','दो और साढ़े आठ, साढ़े दस लाख. ये नियम, सही या ज़्यादा?','Do aur saadhe aath, saadhe das lakh. Ye niyam, sahi ya zyada?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='hands on head, then shrug',rule='hook by 1.5s, payoff visual (7.5-5.5 + prize card) on frame 0',
      keys=[(None,'c','blown','shocked',1),(None,'b','idle','neutral',0),('title','c','point','shocked',1),('khaali','c','shrug','confused',1)],caps=[('baba','Gukesh *title* haara'),('khaali','*Khaali haath*?')]),
 dict(emotion='smug',action='stop hand, then counts on fingers',rule='format 3: contradict the belief; hit-stop on DAS',hit='das',
      keys=[(None,'b','stop','smug',1),(None,'c','leanin','confused',0),('report','b','explain','explaining',1),('das','b','up','smug',1),('das','c','blown','shocked',1)],caps=[('khaali','Khaali haath? *NAHI*'),('das','*$1.05 MILLION*')]),
 dict(emotion='explaining',action='points at the gap between two cards',rule='claim lands by 10s: only $400k gap; hit-stop on CHAAR',hit='chaar',
      keys=[(None,'b','point','explaining',1),(None,'c','leanin','shocked',1),('farak','b','explain','explaining',1),('chaar','c','blown','shocked',1)],caps=[('sindarov','Sindarov *$1.45M*'),('farak','Farak sirf *$400K*')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('kuch','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('haarne','"Haarne wale ko *kuch nahi*"')]),
 dict(emotion='explaining',action='one finger up, then explains',rule='one visual: rule card $200K per win',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('har','b','up','explaining',1),('do','b','count','explaining',1)],caps=[('niyam','Har *jeet* = $200K')]),
 dict(emotion='calm',action='counts three, then one',rule='visual change: win chips 3 vs 1',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('gukesh','b','point','explaining',1),('ek','c','shrug','confused',1)],caps=[('sindarov','3 jeet = *$600K*'),('gukesh','1 jeet = *$200K*')]),
 dict(emotion='curious',action='palms up',rule='short reaction beat, plants the last why',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0)],caps=[('aur','Aur *baaki* paisa?')]),
 dict(emotion='calm',action='splits the pile in two with both hands',rule='close the loop in the last 20%: $1.7M split half-half',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('satrah','b','up','explaining',1),('aadhaaadha','b','thumb','explaining',1)],caps=[('bache','Bache *$1.7M*'),('aadhaaadha','Aadha-aadha *$850K*')]),
 dict(emotion='proud',action='points at the sum, then at the comment box',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','count','happy',1),(None,'b','idle','happy',0),('saadhe','c','thumb','happy',1),('niyam','c','point','happy',1),('sahi','b','wave','happy',1)],caps=[('do','200K + 850K = *$1.05M*'),('ye','*SAHI ya ZYADA?*')]),
]

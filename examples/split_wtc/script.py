# Plain split layout (old look, 1 Dec 2026 5 PM): "Draw hua, phir bhi neeche?" WTC points maths.  c = Chotu, b = Techni Baba.
LINES=[
('q','बाबा! इंडिया हारी नहीं, ड्रॉ हुआ. फिर टेबल में नीचे कैसे?','Baba! India haari nahi, draw hua. Phir table mein neeche kaise?','c',''),
('claim','क्योंकि ड्रॉ ज़ीरो नुकसान नहीं. और आधे पॉइंट भी नहीं.','Kyunki draw zero nuksaan nahi. Aur aadhe point bhi nahi.','b',''),
('claim','ड्रॉ मतलब, सिर्फ़ तैंतीस परसेंट.','Draw matlab, sirf 33 percent.','b',''),
('share','उस दोस्त को भेजो, जो बोलता है ड्रॉ तो जीत जैसा है!','Us dost ko bhejo, jo bolta hai draw toh jeet jaisa hai!','c',''),
('math','टेस्ट चैंपियनशिप में हर टेस्ट के बारह पॉइंट. जीत पे बारह, ड्रॉ पे सिर्फ़ चार.','Test Championship mein har Test ke 12 point. Jeet pe 12, draw pe sirf 4.','b',''),
('math','चार बटा बारह, यानी तैंतीस परसेंट. और इंडिया का औसत था पचास.','4 bata 12, yaani 33%. Aur India ka average tha 50.','b',''),
('math','मतलब पचास के औसत में तैंतीस जुड़ गया?','Matlab 50 ke average mein 33 jud gaya?','c',''),
('end','बिल्कुल. औसत नीचे. पचास से अड़तालीस दशमलव सात दो. इंडिया अब चौथे नंबर पे.','Bilkul. Average NEECHE. 50 se 48.72. India ab 4th number pe.','b',''),
('end','आप बताओ, इंडिया फ़ाइनल पहुँचेगी? हाँ या ना?','Aap batao, India final pahunchegi? HAAN ya NA?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='confused',action='points at the table, then shrugs',rule='hook by 1.5s, full-screen payoff before the split',
      keys=[(None,'c','point','confused',1),(None,'b','idle','neutral',0),('draw','c','count','confused',1),('neeche','c','shrug','shocked',1)],caps=[('baba','India *haari nahi*'),('draw','*Draw* hua...'),('phir','Phir bhi *neeche*?')]),
 dict(emotion='stern',action='stop hand, crosses out two guesses',rule='format 2: not A, not B',
      keys=[(None,'b','stop','smug',1),(None,'c','idle','neutral',0),('zero','b','explain','explaining',1),('aadhe','b','point','explaining',1)],caps=[('kyunki','Draw = *zero* nuksaan? Nahi'),('aur','*Aadhe* point? Nahi')]),
 dict(emotion='stern',action='points at the answer card',rule='claim C by 6-10s, hit-stop on 33',hit='33',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('33','b','point','explaining',1),('33','c','blown','shocked',1)],caps=[('draw','*Draw* matlab...'),('33','Sirf *33%*')]),
 dict(emotion='sheepish',action='laughs, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('jeet','c','up','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('draw','Draw = *jeet jaisa*?')]),
 dict(emotion='explaining',action='counts on fingers at the bars',rule='one visual: points bars',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('har','b','count','explaining',1),('jeet','b','point','explaining',1),('draw','b','count','explaining',1)],caps=[('test','Har Test = *12 point*'),('jeet','Jeet *12*'),('draw','Draw sirf *4*')]),
 dict(emotion='explaining',action='points at the 50 line',rule='visual change: average line drops in',
      keys=[(None,'b','explain','explaining',0),(None,'c','leanin','confused',0),('yaani','b','point','explaining',1),('india','b','count','explaining',1)],caps=[('4','4/12 = *33%*'),('aur','India avg *50*')]),
 dict(emotion='realising',action='leans in, hand to head',rule='short reaction beat',
      keys=[(None,'c','leanin','shocked',1),(None,'b','idle','smug',0),('jud','c','blown','shocked',1)],caps=[('matlab','50 mein *33* jud gaya?')]),
 dict(emotion='calm',action='thumb, then points at the board',rule='answer the question in the last 20%, hit on NEECHE',hit='neeche',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','neutral',0),('neeche','b','point','explaining',1),('4th','b','count','explaining',1)],caps=[('bilkul','Average *NEECHE*'),('50','50 se *48.72*'),('india','India ab *4th*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('haan','b','wave','happy',1)],caps=[('aap','India *final* mein?'),('haan','*HAAN ya NA?*')]),
]

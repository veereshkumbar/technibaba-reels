# Plain split layout (old look, 3 Dec 2026 5 PM): "Subah 9 baje ka match hataya: os (dew)". SMAT Super League, Nagpur.  c = Chotu, b = Techni Baba.
LINES=[
('q','बाबा! बीसीसीआई ने सुबह नौ बजे के मैच हटा दिए. रोशनी कम थी?','Baba! BCCI ne subah 9 baje ke match hata diye. Roshni kam thi?','c',''),
('claim','रोशनी नहीं. ठंड भी नहीं. ओस!','Roshni nahi. Thand bhi nahi. OS!','b',''),
('claim','सुबह घास गीली, और टॉस जीतने वाली टीम फ़ायदे में.','Subah ghaas geeli, aur toss jeetne wali team fayde mein.','b',''),
('share','उस दोस्त को भेजो, जो बोलता है ओस सिर्फ़ रात को गिरती है!','Us dost ko bhejo, jo bolta hai os sirf raat ko girti hai!','c',''),
('how','साफ़ रात में घास ठंडी होती है, और हवा की नमी उस पे पानी बन जाती है.','Saaf raat mein ghaas thandi hoti hai, aur hawa ki nami us pe paani ban jaati hai.','b',''),
('how','सुबह नौ बजे तक पिच गीली. गेंद सीम करती है, बैटिंग मुश्किल.','Subah 9 baje tak pitch geeli. Ball seam karti hai, batting mushkil.','b',''),
('how','तो पंजाब एक सौ चार पे इसीलिए आउट?','Toh Punjab 104 pe isiliye out?','c',''),
('end','रिपोर्ट के हिसाब से, राजस्थान ने पहले बॉलिंग ली और जीता. अब मैच ग्यारह और साढ़े चार बजे.','Report ke hisaab se, Rajasthan ne pehle bowling li aur jeeta. Ab match 11 aur 4:30 baje.','b',''),
('end','आप बताओ, सुबह के मैच में जीत किसकी? टॉस या टैलेंट?','Aap batao, subah ke match mein jeet kiski? TOSS ya TALENT?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='points at the cancelled 9 AM card, then shrugs',rule='hook by 1.5s, payoff visual (9 AM crossed out) on frame 0',
      keys=[(None,'c','point','shocked',1),(None,'b','idle','neutral',0),('9','c','count','shocked',1),('roshni','c','shrug','confused',1)],caps=[('baba','*9 baje* ke match hataye'),('roshni','Roshni *kam*?')]),
 dict(emotion='stern',action='stop hand twice, then points up at the dew drop',rule='format 2: not A, not B, actually C; hit-stop on OS',hit='os',
      keys=[(None,'b','stop','smug',1),(None,'c','idle','neutral',0),('thand','b','palm','explaining',1),('os','b','point','explaining',1),('os','c','blown','shocked',1)],caps=[('roshni','Roshni *nahi*'),('thand','Thand *nahi*'),('os','*OS* (dew)')]),
 dict(emotion='explaining',action='flips an imaginary coin',rule='claim lands by 6-10s: toss winner gains',
      keys=[(None,'b','explain','explaining',1),(None,'c','leanin','confused',0),('toss','b','up','explaining',1)],caps=[('subah','Subah ghaas *geeli*'),('toss','Toss jeeto = *fayda*')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('raat','c','up','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('os','Os sirf *raat* ko?')]),
 dict(emotion='explaining',action='hands rise like heat, then point down at the grass',rule='one visual: heat goes up, drops form',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('thandi','b','up','explaining',1),('nami','b','point','explaining',1),('paani','c','blown','shocked',1)],caps=[('saaf','Raat: ghaas *thandi*'),('hawa','Nami = *paani*')]),
 dict(emotion='explaining',action='counts, mimics a seaming ball',rule='visual change: wet pitch, ball deviates',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('ball','b','point','explaining',1),('batting','c','palm','confused',1)],caps=[('subah','9 baje tak *geeli*'),('ball','Ball *seam*, batting mushkil')]),
 dict(emotion='curious',action='leans in, hand up',rule='short reaction beat',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0),('104','c','up','shocked',1)],caps=[('toh','Punjab *104* out?')]),
 dict(emotion='calm',action='thumb, then points at the new timings',rule='close the loop in the last 20%, hit on 11',hit='11',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','neutral',0),('pehle','b','count','explaining',1),('11','b','point','explaining',1)],caps=[('report','Rajasthan: *pehle bowling*'),('ab','Ab *11* aur 4:30')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('jeet','c','count','happy',1),('ya','b','wave','happy',1)],caps=[('aap','Subah ka match: *jeet kiski*?'),('ya','*TOSS ya TALENT?*')]),
]

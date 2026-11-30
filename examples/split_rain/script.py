# Plain split layout (old look, 30 Nov 2026 5 PM): "95% baarish = match gaya?"  c = Chotu, b = Techni Baba.
LINES=[
('q','बाबा! कल पंचानवे परसेंट बारिश. मतलब मैच गया ना?','Baba! Kal 95% baarish. Matlab match gaya na?','c',''),
('claim','नहीं. ये दिन का पंचानवे परसेंट हिस्सा नहीं, ना पंचानवे परसेंट मैदान.','Nahi. Ye din ka 95% hissa nahi, na 95% maidan.','b',''),
('claim','मतलब, दिन में कभी ना कभी, थोड़ी बारिश पक्की.','Matlab: din mein kabhi na kabhi, thodi baarish PAKKI.','b',''),
('share','उस दोस्त को भेजो, जो पंचानवे परसेंट देख के टीवी बंद कर देता है!','Us dost ko bhejo, jo 95% dekh ke TV band kar deta hai!','c',''),
('hour','अब घंटे वाला फोरकास्ट देखो. ग्यारह बजे, मैच शुरू होते वक्त, सिर्फ बीस परसेंट.','Ab ghante wala forecast dekho. 11 baje, match shuru hote waqt, sirf 20%.','b',''),
('hour','खतरा दोपहर दो से छह, लगभग साठ परसेंट.','Khatra dopahar 2 se 6, lagbhag 60%.','b',''),
('hour','तो सुबह का खेल हो सकता है?','Toh subah ka khel ho sakta hai?','c',''),
('end','हाँ. पंचानवे परसेंट पूरे दिन का चांस है. फैसला घंटों में होगा.','Haan. 95% poore din ka chance hai. Faisla GHANTON mein hoga.','b',''),
('end','आप बताओ, कल मैच या बारिश?','Aap batao, kal: MATCH ya BAARISH?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='worried',action='points up at the rain cloud, then shrugs',rule='hook by 1.5s, full-screen payoff before the split',
      keys=[(None,'c','point','confused',1),(None,'b','idle','neutral',0),('baarish','c','count','confused',1),('match','c','shrug','confused',1)],caps=[('baba','Kal *95%* baarish'),('matlab','Match *gaya*?')]),
 dict(emotion='stern',action='stop hand, crosses out two guesses',rule='format 2: not A, not B',
      keys=[(None,'b','stop','smug',1),(None,'c','idle','neutral',0),('din','b','explain','explaining',1),('maidan','b','point','explaining',1)],caps=[('nahi','*Nahi*'),('din','Din ka *95%*? Nahi'),('maidan','95% *maidan*? Nahi')]),
 dict(emotion='stern',action='points at the answer card',rule='claim C by 6-10s, hit-stop on PAKKI',hit='pakki',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('kabhi','b','count','explaining',0),('pakki','b','point','explaining',1),('pakki','c','blown','shocked',1)],caps=[('matlab','Din mein *kabhi na kabhi*'),('thodi','Thodi baarish *PAKKI*')]),
 dict(emotion='sheepish',action='laughs, points sideways at the phone',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('tv','c','up','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('95','95% dekh ke *TV band*')]),
 dict(emotion='explaining',action='points at the hourly bars',rule='one visual: hourly chart',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('11','b','point','explaining',1),('sirf','b','count','explaining',1)],caps=[('ab','*Ghante* wala forecast'),('11','*11 baje* start'),('sirf','Sirf *20%*')]),
 dict(emotion='explaining',action='sweeps hand across the afternoon bars',rule='visual change: afternoon bars light up',
      keys=[(None,'b','explain','explaining',0),(None,'c','leanin','confused',0),('dopahar','b','point','explaining',1),('60','b','count','explaining',1)],caps=[('khatra','*Khatra*: 2 se 6 baje'),('lagbhag','Lagbhag *60%*')]),
 dict(emotion='hopeful',action='leans in, hands up',rule='short reaction beat',
      keys=[(None,'c','leanin','happy',1),(None,'b','idle','smug',0),('khel','c','up','happy',1)],caps=[('toh','*Subah* ka khel?')]),
 dict(emotion='calm',action='thumb, then points at the stamp',rule='answer the question in the last 20%, hit on GHANTON',hit='ghanton',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','neutral',0),('poore','b','count','explaining',0),('ghanton','b','point','explaining',1)],caps=[('haan','*Haan*'),('95','95% = *poora din*'),('faisla','Faisla *GHANTON* mein')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('match','b','wave','happy',1)],caps=[('aap','*Kal*...'),('match','*MATCH ya BAARISH?*')]),
]

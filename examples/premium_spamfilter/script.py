# 9 AM tutorial, 7 Dec 2026 (Mon): "Papa ne 20 number block kiye, phir bhi roz naya KYC call" -> phone's built-in spam filter. Premium look, Hindi.
# Format 3 (common belief: block = call band -> contradict: scammer roz naya number; fix = spam filter). Question at 6 s: "Ye filter kahan hai?"
# Skip-rate rule not active (median last 10 = 40.3% < 45%); hook page one idea anyway.
# Facts: TRAI via Business Standard (24 Nov 2025): blocking only hides a number on that device, scammers use new numbers; Google Phone app help 3459196:
#  Phone app > More options > Settings > Caller ID and spam > 'See caller ID & spam' (on by default) + 'Filter spam calls' (no missed-call/voicemail notification, still in call history; Call Screen phones have spam autoblock instead);
#  Samsung support ANS10003438: Phone > More options > Settings > Caller ID and spam protection > switch on > Agree > 'Block spam and scam calls' (all / only high-risk).
# Gate 3: no named person/company accused; numbers on screen are labelled EXAMPLE.
LINES=[
('hook','बाबा! पापा ने बीस नंबर ब्लॉक किए. फिर भी रोज़ नया केवाईसी कॉल!','Baba! Papa ne 20 number block kiye. Phir bhi roz naya KYC call!','c',''),
('hook','ब्लॉक से काम नहीं चलेगा. स्कैमर रोज़ नया नंबर लेता है. फ़ोन का स्पैम फ़िल्टर ऑन करो.','Block se kaam nahi chalega. Scammer roz naya number leta hai. Phone ka spam filter on karo.','b',''),
('share','पापा को भेजो, जो हर अनजान कॉल उठा लेते हैं.','Papa ko bhejo, jo har anjaan call utha lete hain.','b',''),
('share','ये फ़िल्टर कहाँ है?','Ye filter kahan hai?','c',''),
('s1','पहला: फ़ोन ऐप खोलो, तीन डॉट, सेटिंग्स.','Pehla: Phone app kholo, teen dot, Settings.','b',''),
('s2','दूसरा: कॉलर आईडी एंड स्पैम. सैमसंग में, स्पैम प्रोटेक्शन ऑन.','Doosra: Caller ID and spam. Samsung mein, spam protection on.','b',''),
('s3','तीसरा: फ़िल्टर स्पैम कॉल्स ऑन. सैमसंग में, ब्लॉक स्पैम एंड स्कैम कॉल्स.','Teesra: Filter spam calls on. Samsung mein, Block spam and scam calls.','b',''),
('end','अब जो नंबर पहले से स्पैम मार्क है, वो पापा का फ़ोन बजाएगा ही नहीं. कमेंट करो गाइड.','Ab jo number pehle se spam mark hai, wo Papa ka phone bajayega hi nahi. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panicked',action='full-screen, holds up the phone',rule='format 3 hook: the symptom first, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('phir','c','blown','shocked',1)],
      caps=[('papa','*20 number* block'),('phir','Phir bhi *naya call*')]),
 dict(emotion='calm-firm',action='stop palm, then points',rule='claim by ~6 s: block fails, spam filter works; hit on FILTER',hit='filter',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('scammer','b','explain','explaining',1),('filter','b','point','smug',1),('filter','c','leanin','shocked',1)],
      caps=[('block','Block se *kaam nahi*'),('scammer','Roz *naya number*'),('phone','*Spam filter* on')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('har','b','explain','explaining',1),('utha','c','blown','shocked',1)],
      caps=[('papa','*Papa* ko bhejo'),('har','Har *anjaan call*'),('utha','*Utha* lete hain')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kahan','c','phone','confused',1)],
      caps=[('ye','Filter *kahan* hai?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: exact path',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('teen','b','count','explaining',1),('settings','c','leanin','neutral',0)],
      caps=[('pehla','*Phone* app'),('teen','*3 dot*'),('settings','*Settings*')]),
 dict(emotion='explaining',action='explain then count',rule='step 2: Caller ID and spam / Samsung spam protection',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('samsung','b','count','explaining',1),('protection','c','thumb','happy',0)],
      caps=[('doosra','*Caller ID* and spam'),('samsung','Samsung: *protection on*')]),
 dict(emotion='explaining',action='point then thumb',rule='step 3: Filter spam calls / Block spam and scam calls',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','neutral',0),('samsung','b','explain','explaining',1),('scam','c','thumb','happy',1)],
      caps=[('teesra','*Filter spam* calls'),('samsung','Samsung: *Block* spam')]),
 dict(emotion='decisive',action='stop, then waves',rule='answer: flagged numbers never ring; hit on NAHI; one ask GUIDE; loops to "naya call"',hit='nahi',
      keys=[(None,'b','stop','smug',1),(None,'c','idle','shocked',0),('nahi','b','thumb','smug',1),('nahi','c','thumb','happy',1),('comment','b','wave','happy',1)],
      caps=[('ab','Pehle se *spam*'),('papa','Phone *bajega nahi*'),('comment','Comment karo *GUIDE*')]),
]

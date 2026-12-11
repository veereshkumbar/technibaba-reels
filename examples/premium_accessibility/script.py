# 9 AM tutorial, 11 Dec 2026 (Fri): fake 'sarkari yojana' APKs take over phones through the Accessibility permission -> Settings > Accessibility > Downloaded apps (Samsung: Installed apps) -> unknown app ON -> OFF + uninstall + 1930. Premium look, Hindi.
# Format 2 (not virus, not hacker, actually Accessibility). Question at 6 s: "Ek permission se itna?"
# Facts: India TV / ETV Bharat / NewsDive 10 Dec 2026 (I4C, 49 arrested, 8 states, fake govt-scheme + messaging APKs; 26,268 complaints, ~Rs 133 crore in 2026);
#  The Pioneer 1 Sep 2026 (I4C/NCTAU advisory: Accessibility lets the app read screen, click, enter OTP/PIN, confirm payments; turn off, uninstall, 1930);
#  Google Accessibility help 13174855 + Beebom (Settings > Accessibility > Downloaded apps); Samsung Community (Settings > Accessibility > Installed apps).
# Gate 3: no named company accused; the app name on screen is labelled EXAMPLE.
LINES=[
('hook','बाबा! पापा ने योजना वाला ऐप डाला, अब फ़ोन ख़ुद चल रहा है!','Baba! Papa ne yojana wala app daala, ab phone khud chal raha hai!','c',''),
('hook','वायरस नहीं, हैकर नहीं. ऐप को ऐक्सेसिबिलिटी परमिशन मिल गई.','Virus nahi, Hacker nahi. App ko Accessibility permission mil gayi.','b',''),
('share','उन पापा को भेजो, जो हर ऐप डाल लेते हैं.','Un Papa ko bhejo, jo har app daal lete hain.','b',''),
('share','एक परमिशन से इतना?','Ek permission se itna?','c',''),
('s1','पहला: सेटिंग्स खोलो, फिर ऐक्सेसिबिलिटी.','Pehla: Settings kholo, phir Accessibility.','b',''),
('s2','दूसरा: डाउनलोडेड ऐप्स. सैमसंग में इंस्टॉल्ड ऐप्स. किसके आगे ऑन है?','Doosra: Downloaded apps. Samsung mein Installed apps. Kiske aage ON hai?','b',''),
('why','ये ऐप स्क्रीन पढ़ता है, ओटीपी भरता है, पे भी ख़ुद दबाता है.','Ye app screen padhta hai, OTP bharta hai, Pay bhi khud dabata hai.','b',''),
('end','तीसरा: अनजान ऐप ऑफ़, फिर अनइंस्टॉल. पैसे गए, तो उन्नीस तीस. कमेंट करो गाइड.','Teesra: anjaan app OFF, phir uninstall. Paise gaye, toh 1930. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panic',action='full-screen, holds up the phone',rule='format 2 hook: the symptom, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('khud','c','blown','shocked',1)],
      caps=[('baba','*Yojana* wala app'),('ab','Phone *khud* chal raha')]),
 dict(emotion='calm-firm',action='stop palm, counts off, points',rule='not A, not B, actually C by ~6 s; hit on ACCESSIBILITY',hit='accessibility',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('hacker','b','count','explaining',1),('accessibility','b','point','smug',1),('accessibility','c','leanin','shocked',1)],
      caps=[('virus','*Virus* nahi'),('hacker','*Hacker* bhi nahi'),('app','*Accessibility* permission')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('har','b','explain','explaining',1),('daal','c','blown','shocked',1)],
      caps=[('un','*Papa* ko bhejo'),('jo','Har *app* daalne wale')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('itna','c','phone','confused',1)],
      caps=[('ek','Ek *permission* se?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: Settings > Accessibility',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('phir','b','count','explaining',1),('accessibility','c','leanin','neutral',0)],
      caps=[('pehla','*Settings*'),('phir','*Accessibility*')]),
 dict(emotion='explaining',action='explain then point',rule='step 2: Downloaded apps (Samsung Installed apps), look for ON',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('samsung','c','thumb','happy',1),('kiske','b','point','explaining',1),('on','c','leanin','shocked',1)],
      caps=[('doosra','*Downloaded* apps'),('samsung','Samsung: *Installed* apps'),('kiske','Kiske aage *ON*?')]),
 dict(emotion='serious',action='stop palm',rule='the answer to the 6 s question; hit on PAY',hit='pay',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','confused',0),('otp','b','count','explaining',1),('pay','b','stop','smug',1),('pay','c','blown','shocked',1)],
      caps=[('ye','*Screen* padhta hai'),('otp','*OTP* bharta hai'),('pay','*Pay* khud dabata')]),
 dict(emotion='decisive',action='point, then waves',rule='step 3 + 1930; one ask GUIDE',
      keys=[(None,'b','point','smug',1),(None,'c','idle','neutral',0),('paise','b','explain','explaining',1),('paise','c','leanin','neutral',1),('comment','b','wave','happy',1),('comment','c','thumb','happy',1)],
      caps=[('teesra','*OFF* phir uninstall'),('paise','Paise gaye? *1930*'),('comment','Comment karo *GUIDE*')]),
]

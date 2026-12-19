# 9 AM tutorial, 19 Dec 2026 (Sat): "Papa: life certificate de diya tha, pension pakki" -> a submitted DLC can still be rejected (wrong PPO/bank details, Aadhaar mismatch, poor biometric); no valid certificate = pension may be put on hold -> check: Pramaan ID SMS > jeevanpramaan.gov.in download with Pramaan ID + OTP, message at the bottom says approved or rejected > rejected / missing: fresh DLC today (Face app or bank/post office), held pension comes back as arrears > a "life certificate update" link or APK = fraud, 1930.
# Format 5 (won't work, unless: 'de diya = pension pakki' -> 'pakki nahi, jab tak accept check na karo'). Question at 6 s: "Toh pata kaise chale ki pass hua?"
# Facts: Business Standard 28 Nov (status check via Pramaan ID download, approved/rejection message at the bottom) and 17 Nov (rejection reasons, fresh DLC fixes most, contact PDA); IndiaDailyNews 30 Nov 2026 (Pramaan ID by SMS, Download Certificate with Pramaan ID + OTP, December pension may be stopped, arrears released); Outlook Money 27 Nov 2026 (pension may be put on hold, pending instalments as arrears after valid certificate); Business Today 30 Nov 2026 (temporary suspension, not a permanent loss); Kerala Police via ThePrint/PTI 15 Oct 2026 (fake life-certificate links and APKs, 1930).
LINES=[
('hook','बाबा! पापा बोले, लाइफ सर्टिफिकेट दे दिया था. पेंशन पक्की.','Baba! Papa bole, life certificate de diya tha. Pension pakki.','c',''),
('hook','पक्की नहीं. रिजेक्ट हुआ, तो पेंशन रुक सकती है.','Pakki nahi. Reject hua, toh pension ruk sakti hai.','b',''),
('share','उन पापा को भेजो, जिनकी पेंशन आती है.','Un Papa ko bhejo, jinki pension aati hai.','b',''),
('share','तो पता कैसे चले कि पास हुआ?','Toh pata kaise chale ki pass hua?','c',''),
('s1','पहला: एस एम एस में प्रमाण आई डी ढूंढो.','Pehla: SMS mein Pramaan ID dhoondho.','b',''),
('s2','दूसरा: जीवन प्रमाण साइट पे, आई डी और ओ टी पी से डाउनलोड. नीचे लिखा होगा, अप्रूव्ड या रिजेक्टेड.','Doosra: jeevanpramaan.gov.in pe ID aur OTP se download. Neeche likha: approved ya rejected.','b',''),
('s3','तीसरा: रिजेक्ट? आज ही नया दो, फेस ऐप या बैंक से. रुकी पेंशन बाद में मिलती है.','Teesra: reject? Aaj hi naya do, Face app ya bank se. Ruki pension baad mein milti hai.','b',''),
('end','और लिंक आए, सर्टिफिकेट अपडेट करो, तो फ्रॉड है. गाइड चाहिए, कमेंट करो गाइड.','Aur link aaye, certificate update karo? Toh fraud hai. Guide chahiye, comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='relieved',action='full-screen, thumbs up with the phone',rule='format 5 hook: the family belief, frame 0',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','neutral',0),('pension','c','thumb','smug',1)],
      caps=[('baba','Papa ka *daava*'),('life','*Certificate* de diya'),('pension','Pension *pakki*')]),
 dict(emotion='calm-firm',action='stop palm, then points; hit on REJECT',rule='the unless-claim by ~6 s',hit='reject',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('reject','b','point','smug',1),('reject','c','blown','shocked',1),('ruk','b','count','explaining',1)],
      caps=[('pakki','Pakki *nahi*'),('reject','*Reject* hua?'),('pension','Pension *ruk* sakti'),]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('pension','b','explain','explaining',1),('aati','c','leanin','neutral',1)],
      caps=[('un','*Papa* ko bhejo'),('pension','Jinki *pension* aati hai')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('pass','c','phone','confused',1)],
      caps=[('toh','*Pass* hua ya nahi?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: the Pramaan ID SMS',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('pramaan','b','count','explaining',1),('id','c','leanin','neutral',1)],
      caps=[('pehla','*SMS* check karo'),('pramaan','*Pramaan ID*')]),
 dict(emotion='explaining',action='explain then lean in',rule='step 2: official site, Pramaan ID + OTP, approved or rejected',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('otp','b','count','explaining',1),('neeche','c','leanin','neutral',1),('approved','c','thumb','happy',1)],
      caps=[('doosra','jeevanpramaan.*gov.in*'),('id','ID + *OTP*'),('neeche','*Approved* ya rejected')]),
 dict(emotion='serious',action='palm, then count; hit on NAYA',rule='step 3: fresh certificate today, arrears come back',hit='naya',
      keys=[(None,'b','palm','explaining',1),(None,'c','idle','confused',0),('naya','b','stop','smug',1),('naya','c','thumb','happy',1),('ruki','b','count','explaining',1)],
      caps=[('teesra','*Reject* hua?'),('naya','Aaj hi *naya*'),('face','*Face app* ya bank'),('ruki','Pension *wapas*')]),
 dict(emotion='decisive',action='stop, then waves',rule='scam warning; one ask GUIDE',
      keys=[(None,'b','stop','explaining',1),(None,'c','leanin','shocked',1),('comment','b','wave','happy',1),('comment','c','thumb','happy',1)],
      caps=[('aur','*Link* aaya?'),('toh','Toh *fraud* hai'),('comment','Comment karo *GUIDE*')]),
]

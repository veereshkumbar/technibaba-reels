# 9 AM tutorial, 4 Dec 2026: "Papa ke Aadhaar ki poori list" - Aadhaar Authentication History check (where your Aadhaar was used, last 6 months). Premium look, Hindi.
# Format 1 (results first: the usage list with one unknown entry -> how to get it). Question at 6 s: "Ye list nikaalte kaise hain? Mere Papa ki bhi?"
# Skip-rate rule not active (median last 10 = 39.4% < 45%); hook page still one idea.
# Facts: UIDAI FAQ 10770: Authentication History via resident portal / mAadhaar; Aadhaar or VID + security code; registered mobile mandatory.
#  India TV (31 May 2026): myAadhaar portal > login with Aadhaar + OTP > Authentication History > date range up to 6 months > filter biometric/OTP > report shows method, date/time, requesting organisation; unknown entry: call 1947, complain, lock biometrics.
#  Paytm blog (20 Jan 2026): Aadhaar Services > Aadhaar Authentication History; entries: date/time, type (biometric/OTP/demographic), agency, transaction id; unknown: 1947, complaint, lock biometrics.
# Entries on screen are labelled EXAMPLE. Gate 3: no named person/company accused.
LINES=[
('hook','बाबा! पापा के आधार की पूरी लिस्ट मिल गई. कब, कहाँ, किसने इस्तेमाल किया!','Baba! Papa ke Aadhaar ki poori list mil gayi. Kab, kahan, kisne use kiya!','c',''),
('hook','और ये एक एंट्री पापा की है ही नहीं. ये हिस्ट्री, यू आई डी ए आई ख़ुद दिखाता है.','Aur ye ek entry Papa ki hai hi nahi. Ye history, UIDAI khud dikhata hai.','b',''),
('share','पापा को भेजो, जिनका आधार हर दुकान पे फ़ोटोकॉपी होता है.','Papa ko bhejo, jinka Aadhaar har dukaan pe photocopy hota hai.','b',''),
('share','ये लिस्ट निकालते कैसे हैं?','Ye list nikaalte kaise hain?','c',''),
('s1','पहला: माय आधार खोलो. आधार नंबर, कैप्चा, ओ टी पी.','Pehla: myAadhaar kholo. Aadhaar number, captcha, OTP.','b',''),
('s2','दूसरा: ऑथेंटिकेशन हिस्ट्री. छह महीने तक चुनो. हर एंट्री में तरीका और एजेंसी.','Doosra: Authentication History. Chhe mahine tak chuno. Har entry mein tareeka aur agency.','b',''),
('s3','तीसरा: अनजान एंट्री? उन्नीस सौ सैंतालीस पे कॉल करो, और बायोमेट्रिक लॉक कर दो.','Teesra: Anjaan entry? 1947 pe call karo, aur biometric lock kar do.','b',''),
('end','पूरी लिस्ट, दो मिनट में. कमेंट करो गाइड.','Poori list, do minute mein. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='surprised',action='full-screen, holds up the phone',rule='format 1: result first (the list), frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('kisne','c','point','shocked',1)],
      caps=[('baba','Papa ka *Aadhaar*'),('kab','Kab, kahan, *kisne*')]),
 dict(emotion='calm-firm',action='stop palm, then points',rule='claim by ~6 s: one entry is not Papa, hit on NAHI',hit='nahi',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('nahi','b','point','angry',1),('history','b','explain','explaining',1),('nahi','c','blown','shocked',1)],
      caps=[('aur','Ye entry *Papa ki*'),('nahi','*Nahi* hai'),('history','*UIDAI* khud dikhata')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('har','b','explain','explaining',1)],
      caps=[('papa','*Papa* ko bhejo'),('har','Har dukaan *photocopy*')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kaise','c','phone','confused',1)],
      caps=[('ye','List *kaise* nikle?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: exact site + login',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('aadhaar','b','count','explaining',1)],
      caps=[('pehla','*myAadhaar* kholo'),('aadhaar','Number, captcha, *OTP*')]),
 dict(emotion='explaining',action='explain then point',rule='step 2: Authentication History, 6 months',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('chhe','b','count','explaining',1),('har','b','point','explaining',1),('har','c','leanin','confused',0)],
      caps=[('doosra','*Authentication History*'),('chhe','*6 mahine* tak'),('har','Tareeka aur *agency*')]),
 dict(emotion='decisive',action='stop, then thumbs up',rule='step 3: unknown -> 1947 + lock, hit on LOCK',hit='lock',
      keys=[(None,'b','stop','angry',1),(None,'c','idle','shocked',0),('1947','b','phone','explaining',1),('lock','b','thumb','smug',1),('lock','c','thumb','happy',1)],
      caps=[('teesra','*Anjaan* entry?'),('1947','Call *1947*'),('biometric','Biometric *lock*')]),
 dict(emotion='happy',action='waves',rule='payoff + one ask: GUIDE; loops to "list mil gayi"',
      keys=[(None,'b','thumb','happy',1),(None,'c','thumb','happy',0),('comment','b','wave','happy',1),('guide','c','thumb','happy',1)],
      caps=[('poori','Poori *list*, 2 min'),('comment','Comment karo *GUIDE*')]),
]

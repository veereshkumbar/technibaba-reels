# 9 AM tutorial, 2 Dec 2026: "Papa ne OTP kisi ko nahi bataya, phir bhi paise gaye?" Check which apps can read SMS (OTP). Premium look, Hindi.
# Format 2 (not the hacker, not the caller, actually an app on Papa's phone reading every SMS).
# Question at 6 s: "Kaun sa app? Kaise pata karun?"
# Skip-rate rule active (median last 10 = 45.7% > 45%): payoff claim in the first line, scene 1 = one idea.
# Facts: Google Android Help 9431959: Settings > Security & privacy > Privacy > Permission manager > pick a permission (SMS) > apps allowed/denied; tap app > Don't allow.
#  SamMobile (13 Feb 2026): Samsung/Android: Settings > Privacy (or Security and privacy) > Permission manager.
#  Free Press Journal (31 Mar 2026): CERT-In alert: fake e-challan / bill APKs ask for SMS and call access, read SMS, OTPs sent to attacker server; advice: no APKs from WhatsApp, uninstall, change UPI PIN, 1930.
#  Moneylife (Apr 2026): APK malware intercepts incoming SMS incl. bank OTPs; never install APKs from WhatsApp/Telegram/SMS; remove unfamiliar apps; 1930.
# Gate 3: no named person/company accused; a phone setting only.
LINES=[
('hook','बाबा! पापा ने ओटीपी किसी को नहीं बताया. फिर भी पैसे गए!','Baba! Papa ne OTP kisi ko nahi bataya. Phir bhi paise gaye!','c',''),
('hook','हैकर ने नहीं पढ़ा, कॉल वाले ने भी नहीं. पापा के फ़ोन का एक ऐप, हर एसएमएस पढ़ रहा था.','Hacker ne nahi padha, call wale ne bhi nahi. Papa ke phone ka ek app, har SMS padh raha tha.','b',''),
('share','पापा को भेजो, जो व्हाट्सऐप पे आया हर ऐप डाल लेते हैं.','Papa ko bhejo, jo WhatsApp pe aaya har app daal lete hain.','b',''),
('share','कौन सा ऐप? पता कैसे करूँ?','Kaun sa app? Pata kaise karun?','c',''),
('s1','पहला: सेटिंग्स में सर्च करो, परमिशन मैनेजर.','Pehla: Settings mein search karo, Permission manager.','b',''),
('s2','दूसरा: एसएमएस खोलो. मैसेज ऐप ठीक. पर टॉर्च, गेम, शादी का कार्ड? ख़तरा.','Doosra: SMS kholo. Messages app theek. Par torch, game, shaadi ka card? Khatra.','b',''),
('s3','तीसरा: अनजान ऐप पे, डोंट अलाउ. फिर उसे अनइंस्टॉल. अब ओटीपी सिर्फ़ आपका.','Teesra: anjaan app pe, Don\'t allow. Phir use uninstall. Ab OTP sirf aapka.','b',''),
('end','ओटीपी छुपाना काफ़ी नहीं, ऐप भी चेक करो. कमेंट करो गाइड.','OTP chhupana kaafi nahi, app bhi check karo. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panic',action='full-screen, holds up the phone',rule='hook: OTP never shared, money still gone, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('paise','c','blown','shocked',1)],
      caps=[('otp','*OTP* nahi bataya'),('paise','Phir bhi *paise* gaye')]),
 dict(emotion='calm-firm',action='counts off A and B, then points',rule='format 2: not A, not B, actually C by ~6 s, hit on APP',hit='app',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','confused',0),('call','b','palm','explaining',1),('app','b','point','smug',1),('sms','b','explain','explaining',1)],
      caps=[('hacker','*Hacker*? Nahi'),('call','*Call* wala? Nahi'),('app','Ek *app*'),('sms','Har *SMS* padh raha')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('whatsapp','b','explain','explaining',1)],
      caps=[('papa','*Papa* ko bhejo'),('whatsapp','*WhatsApp* wala app')]),
 dict(emotion='confused',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('pata','c','phone','confused',1)],
      caps=[('kaun','Kaun sa *app*?')]),
 dict(emotion='explaining',action='phone gesture, points at the menu',rule='step 1: exact menu (search works on every Android)',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('permission','b','point','explaining',1)],
      caps=[('pehla','Settings: *search*'),('permission','*Permission manager*')]),
 dict(emotion='explaining',action='palm then stop',rule='step 2: open SMS, spot the odd ones',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('torch','b','stop','angry',1),('khatra','c','blown','shocked',1)],
      caps=[('doosra','*SMS* kholo'),('messages','Messages: *theek*'),('torch','Torch? *Khatra*')]),
 dict(emotion='decisive',action='counts, then thumbs up',rule='step 3: Don\'t allow + uninstall, hit on UNINSTALL',hit='uninstall',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('allow','b','stop','explaining',1),('uninstall','b','thumb','smug',1),('uninstall','c','thumb','happy',1)],
      caps=[('teesra','*Don\'t allow*'),('uninstall','Phir *uninstall*'),('ab','OTP sirf *aapka*')]),
 dict(emotion='happy',action='waves',rule='payoff + one ask: GUIDE',
      keys=[(None,'b','thumb','happy',1),(None,'c','thumb','happy',0),('comment','b','wave','happy',1),('guide','c','thumb','happy',1)],
      caps=[('otp','App bhi *check*'),('comment','Comment karo *GUIDE*')]),
]

# 9 AM tutorial, 14 Dec 2026 (Mon): remote-access / screen-share app check. 'Bank wale bole, ye app daal lo, KYC ho jayega.'
# Settings > Apps > (See) all apps -> search desk / support / remote -> app you did not install -> Uninstall. Rule: bank never asks you to install an app; call the bank yourself; fraud -> 1930.
# Format 3 (common belief 'OTP nahi bataya, toh safe' -> 'app se woh screen hi dekh leta hai'). Question at 6 s: "Toh check kaise karein?"
# Facts: Maharashtra Cyber advisory (Free Press Journal, 13 Dec 2026); RBI alert 1/2019 + NPCI (Outlook Business 19 Feb 2019); SBI Card (Zee News);
#  Samsung India support + Google Pixel help 2521768 (paths).
# Gate 3: the call is labelled EXAMPLE; no company accused (remote apps are legal tools, misused by fraudsters, per RBI/NPCI).
LINES=[
('hook','बाबा! बैंक वाले बोले, ये ऐप डाल लो, केवाईसी हो जाएगा!','Baba! Bank wale bole, ye app daal lo, KYC ho jayega!','c',''),
('hook','ओटीपी नहीं बताया, तो सेफ़? नहीं. उस ऐप से वो आपकी पूरी स्क्रीन देखता है.','OTP nahi bataya, toh safe? Nahi. Us app se woh aapki poori screen dekhta hai.','b',''),
('share','उन पापा को भेजो, जो कॉल पे बोला हर ऐप डाल लेते हैं.','Un Papa ko bhejo, jo call pe bola har app daal lete hain.','b',''),
('share','तो चेक कैसे करें?','Toh check kaise karein?','c',''),
('s1','पहला: सेटिंग्स, ऐप्स, फिर सारे ऐप्स देखो.','Pehla: Settings, Apps, phir saare apps dekho.','b',''),
('s2','दूसरा: डेस्क, सपोर्ट या रिमोट वाला ऐप, जो आपने नहीं डाला? अनइंस्टॉल.','Doosra: Desk, Support ya Remote wala app, jo aapne nahi daala? Uninstall.','b',''),
('why','और तीसरा: बैंक कभी ऐप नहीं डलवाता. कॉल काटो, बैंक को ख़ुद कॉल करो.','Aur teesra: bank kabhi app nahi dalwata. Call kaato, bank ko khud call karo.','b',''),
('end','पैसे गए, तो उन्नीस तीस. कमेंट करो गाइड.','Paise gaye, toh 1930. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panic',action='full-screen, holds up the phone',rule='format 3 hook: the quoted call, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('kyc','c','blown','shocked',1)],
      caps=[('baba','*Bank* wale bole'),('ye','Ye *app* daal lo'),('kyc','*KYC* ho jayega')]),
 dict(emotion='calm-firm',action='stop palm, then points; hit on SCREEN',rule='belief broken by ~6 s',hit='screen',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('nahi','b','count','explaining',1),('screen','b','point','smug',1),('screen','c','leanin','shocked',1)],
      caps=[('otp','OTP nahi bataya = *safe*?'),('nahi','*Nahi*'),('us','Woh poori *screen* dekhta')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('jo','b','explain','explaining',1),('har','c','blown','shocked',1)],
      caps=[('un','*Papa* ko bhejo'),('jo','Jo *har app* daal lete')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('check','c','phone','confused',1)],
      caps=[('toh','*Check* kaise karein?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: Settings > Apps > all apps',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('apps','b','count','explaining',1),('saare','c','leanin','neutral',0)],
      caps=[('pehla','*Settings*'),('apps','*Apps*'),('phir','*Saare apps* dekho')]),
 dict(emotion='explaining',action='explain then thumbs up',rule='step 2: desk / support / remote app you did not install -> Uninstall',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('jo','b','count','explaining',1),('uninstall','b','thumb','happy',1),('uninstall','c','thumb','happy',1)],
      caps=[('doosra','*Desk*, Support, Remote'),('jo','Aapne *nahi* daala?'),('uninstall','*Uninstall*')]),
 dict(emotion='serious',action='palm, then stop; hit on KABHI',rule='the rule: bank never asks for an app; call the bank yourself',hit='kabhi',
      keys=[(None,'b','palm','explaining',1),(None,'c','idle','confused',0),('kabhi','b','stop','smug',1),('kabhi','c','blown','shocked',1),('call','b','count','explaining',1)],
      caps=[('aur','Bank *kabhi* app'),('nahi','nahi *dalwata*'),('call','Bank ko *khud* call')]),
 dict(emotion='decisive',action='point, then waves',rule='1930; one ask GUIDE',
      keys=[(None,'b','point','smug',1),(None,'c','idle','neutral',0),('paise','c','leanin','neutral',1),('comment','b','wave','happy',1),('comment','c','thumb','happy',1)],
      caps=[('paise','Paise gaye? *1930*'),('comment','Comment karo *GUIDE*')]),
]

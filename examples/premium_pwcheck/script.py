# 9 AM tutorial, 3 Dec 2026: "Password strong tha, phir bhi account khula?" Check if your saved passwords are in a leak (Google Password Manager Checkup). Premium look, Hindi.
# Format 3 (common belief 'strong password = safe' -> 'strong password bhi leak hota hai; leak list mein hai toh koi bhi khol lega').
# Question at 6 s: "Mera password leak hua ya nahi? Kaise pata karun?"
# Skip-rate rule not active (median last 10 = 42.0% < 45%), but scene 1 still keeps one idea.
# Facts: Google Account Help 9457609: Password Checkup; Chrome > More > Passwords and autofill > Google Password Manager > Checkup; categories exposed/compromised (published online, change it), reused, weak; passwords.google.com > Go to Password Checkup.
#  Fox News / CyberGuy (2 Oct 2026): Android: Chrome > three-dot menu > Settings > Google Password Manager > Checkup > review compromised/reused/weak > select account, change password. iPhone: Passwords app > Security.
#  The Hans India (25 Nov 2026, via Wired): two exposed databases, about 2 billion login records (emails, usernames, passwords, session tokens), much from infostealer malware; advice: don't reuse passwords, turn on 2FA.
# Gate 3: no named person/company accused; a phone check only.
LINES=[
('hook','बाबा! मेरा पासवर्ड इतना स्ट्रॉन्ग था. फिर भी अकाउंट किसी और ने खोला!','Baba! Mera password itna strong tha. Phir bhi account kisi aur ne khola!','c',''),
('hook','स्ट्रॉन्ग पासवर्ड भी लीक होता है. रिपोर्ट के हिसाब से, हाल ही में दो अरब लॉगिन खुले मिले.','Strong password bhi leak hota hai. Report ke hisaab se, haal hi mein do arab login khule mile.','b',''),
('share','उस दोस्त को भेजो, जो हर ऐप में एक ही पासवर्ड रखता है.','Us dost ko bhejo, jo har app mein ek hi password rakhta hai.','b',''),
('share','मेरा लीक हुआ या नहीं? कैसे पता करूँ?','Mera leak hua ya nahi? Kaise pata karun?','c',''),
('s1','पहला: क्रोम खोलो. तीन डॉट, सेटिंग्स, गूगल पासवर्ड मैनेजर.','Pehla: Chrome kholo. Teen dot, Settings, Google Password Manager.','b',''),
('s2','दूसरा: चेकअप दबाओ. लाल में कॉम्प्रोमाइज़्ड? वो पासवर्ड लीक हो चुका है.','Doosra: Checkup dabao. Laal mein Compromised? Woh password leak ho chuka hai.','b',''),
('s3','तीसरा: चेंज पासवर्ड, और हर ऐप का अलग. अब लीक वाला बेकार.','Teesra: Change password, aur har app ka alag. Ab leak wala bekaar.','b',''),
('end','स्ट्रॉन्ग काफ़ी नहीं, लीक भी चेक करो. कमेंट करो गाइड.','Strong kaafi nahi, leak bhi check karo. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panic',action='full-screen, holds up the phone',rule='hook: strong password, account still opened, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('account','c','blown','shocked',1)],
      caps=[('baba','Password *strong* tha'),('account','Phir bhi *account* khula')]),
 dict(emotion='calm-firm',action='palm, then points',rule='format 3: belief contradicted by ~6 s, hit on LEAK',hit='leak',
      keys=[(None,'b','palm','explaining',1),(None,'c','idle','confused',0),('leak','b','point','smug',1),('report','b','explain','explaining',1)],
      caps=[('strong','Strong bhi *leak*'),('report','Report: *2 arab* login'),('khule','*Khule* mile')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('har','b','explain','explaining',1)],
      caps=[('dost','Us *dost* ko bhejo'),('har','Har app, *ek* password')]),
 dict(emotion='confused',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kaise','c','phone','confused',1)],
      caps=[('mera','Mera *leak* hua?')]),
 dict(emotion='explaining',action='phone gesture, points at the menu',rule='step 1: exact menu (Chrome on Android)',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('google','b','point','explaining',1)],
      caps=[('pehla','*Chrome* kholo'),('teen','Teen dot, *Settings*'),('google','*Password Manager*')]),
 dict(emotion='explaining',action='palm then stop',rule='step 2: Checkup, spot Compromised',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('compromised','b','stop','angry',1),('leak','c','blown','shocked',1)],
      caps=[('doosra','*Checkup* dabao'),('compromised','Laal: *Compromised*'),('woh','Matlab *leak*')]),
 dict(emotion='decisive',action='counts, then thumbs up',rule='step 3: change + unique, hit on BEKAAR',hit='bekaar',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('change','b','stop','explaining',1),('bekaar','b','thumb','smug',1),('bekaar','c','thumb','happy',1)],
      caps=[('teesra','*Change password*'),('har','Har app ka *alag*'),('ab','Leak wala *bekaar*')]),
 dict(emotion='happy',action='waves',rule='payoff + one ask: GUIDE',
      keys=[(None,'b','thumb','happy',1),(None,'c','thumb','happy',0),('comment','b','wave','happy',1),('guide','c','thumb','happy',1)],
      caps=[('leak','Leak bhi *check*'),('comment','Comment karo *GUIDE*')]),
]

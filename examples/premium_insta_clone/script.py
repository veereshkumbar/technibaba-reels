# 9 AM tutorial, 17 Dec 2026 (Thu): fake Instagram copy account of Didi/Papa asking friends for money -> search your own name in Instagram, report the copy (profile > three dots > Report > pretending to be someone else > Me / Someone I know), tell your followers, and before paying anyone call the old number; fraud -> 1930.
# Format 2 (not A: hack, not B: password leak, actually C: a second account made with copied public photos). Question at 6 s: "Toh pata kaise chale?"
# Facts: Instagram Help 1291391774792379 (report imposter: profile > ... > Report > They're pretending to be someone else > type, anonymous); guptadeepak.com (verified 15 Dec 2026: Report > Report profile > It's pretending to be someone else); Daily Jagran (Aug 2025: three dots > Report > pretending to be someone else > Me / Someone I know);
#  Cyberabad Police advisory (NewsMeter, Jan 2026: fake profiles with names and photos, urgent money asks, confirm by calling directly, lock profiles, report fake accounts, 1930); Himachal Police advisory on Instagram identity-theft fraud targeting friends and relatives (The420); Tribune (HP: 545 fake-account complaints in 2025 H1).
# Gate 3: no named person or company accused; the family message and handles are labelled EXAMPLE.
LINES=[
('hook','बाबा! दीदी के इंस्टा से मैसेज आया. अर्जेंट पाँच हज़ार भेजो!','Baba! Didi ke Insta se message aaya. Urgent 5,000 bhejo!','c',''),
('hook','हैक नहीं हुआ. पासवर्ड भी सेफ़ है. ये दूसरा अकाउंट है, दीदी की फ़ोटो कॉपी करके.','Hack nahi hua. Password bhi safe hai. Ye doosra account hai, Didi ki photo copy karke.','b',''),
('share','उस दोस्त को भेजो, जिसकी फ़ोटो सबको दिखती है.','Us dost ko bhejo, jiski photo sabko dikhti hai.','b',''),
('share','तो पता कैसे चले?','Toh pata kaise chale?','c',''),
('s1','पहला: इंस्टा सर्च में अपना नाम डालो. आपकी फ़ोटो वाला दूसरा अकाउंट दिखा?','Pehla: Insta search mein apna naam daalo. Aapki photo wala doosra account dikha?','b',''),
('s2','दूसरा: उसकी प्रोफ़ाइल पे तीन डॉट्स, रिपोर्ट, फिर प्रिटेंडिंग टू बी समवन एल्स.','Doosra: uski profile pe teen dots, Report, phir pretending to be someone else.','b',''),
('why','तीसरा: स्टोरी डालो, ये मैं नहीं हूँ. और कोई पैसे माँगे, तो पुराने नंबर पे कॉल करो.','Teesra: story daalo, ye main nahi hoon. Aur koi paise maange, toh purane number pe call karo.','b',''),
('end','धोखा हुआ, तो उन्नीस तीस. पूरी गाइड चाहिए, कमेंट करो गाइड.','Dhokha hua, toh 1930. Poori guide chahiye, comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panic',action='full-screen, holds up the phone',rule='format 2 hook: the family message, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('urgent','c','blown','shocked',1)],
      caps=[('baba','Didi ka *Insta*'),('message','Didi ka *message*'),('urgent','*Urgent* 5,000 bhejo')]),
 dict(emotion='calm-firm',action='stop palm, counts, points; hit on DOOSRA',rule='not A, not B, actually C by ~6 s',hit='doosra',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('password','b','count','explaining',1),('doosra','b','point','smug',1),('doosra','c','leanin','shocked',1)],
      caps=[('hack','Hack? *Nahi*'),('password','Password? *Safe*'),('doosra','*Doosra* account'),('photo','Photo *copy* karke')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('jiski','b','explain','explaining',1),('sabko','c','blown','shocked',1)],
      caps=[('us','*Dost* ko bhejo'),('jiski','Photo *sabko* dikhti')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('chale','c','phone','confused',1)],
      caps=[('toh','*Pata* kaise chale?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: search your own name',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('naam','b','count','explaining',1),('doosra','c','leanin','shocked',1)],
      caps=[('pehla','Insta *Search*'),('apna','Apna *naam* daalo'),('aapki','*Doosra* account?')]),
 dict(emotion='explaining',action='explain then thumbs up',rule='step 2: profile > three dots > Report > pretending to be someone else',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('report','b','count','explaining',1),('pretending','c','thumb','happy',1)],
      caps=[('doosra','*Teen dots*'),('report','*Report*'),('pretending','*Pretending* to be...')]),
 dict(emotion='serious',action='palm, then stop; hit on CALL',rule='the real fix: tell followers, verify on the old number',hit='call',
      keys=[(None,'b','palm','explaining',1),(None,'c','idle','confused',0),('aur','b','count','explaining',1),('call','b','stop','smug',1),('call','c','blown','shocked',1)],
      caps=[('teesra','*Story* daalo'),('aur','*Paise* maange?'),('purane','*Purane* number pe'),('call','*Call* karo')]),
 dict(emotion='decisive',action='point, then waves',rule='1930; one ask GUIDE',
      keys=[(None,'b','explain','explaining',1),(None,'c','leanin','neutral',1),('comment','b','wave','happy',1),('comment','c','thumb','happy',1)],
      caps=[('dhokha','Dhokha? *1930*'),('poori','Poori *guide*'),('comment','Comment karo *GUIDE*')]),
]

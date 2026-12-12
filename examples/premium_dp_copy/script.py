# 9 AM tutorial, 12 Dec 2026 (Sat): 'naya number, Papa ki DP' / Boss scam -> WhatsApp > Settings > Privacy > Profile photo: Everyone -> My contacts; then the real test: call the old saved number; fraud -> 1930.
# Format 3 (common belief 'DP Papa ki hai, toh Papa hi hain' -> 'DP koi bhi copy kar sakta hai'). Question at 6 s: "Toh DP kaise bachayein? Asli kaise pehchanein?"
# Facts: DT Next + ETV Bharat 11 Dec 2026 (Chennai Police: Boss scam, 16 cases in 2026, ~Rs 17.57 crore lost, fake WhatsApp accounts with the official's name and photos, urgent transfer, 'in a meeting');
#  UCO Bank advisory (do not trust a message just by matching the WhatsApp profile picture; unknown number with the boss's photo; verify from known trusted sources; 1930 / cybercrime.gov.in, Chakshu);
#  Business Standard 23 Jun 2026 (I4C advisory: verify through a direct phone call) + Digit 3 Jul 2026 (confirm by phone call);
#  WhatsApp Help 23225461 + MakeTechEasier 19 Oct 2026 + Beebom (Settings > Privacy > Profile photo: Everyone / My contacts / My contacts except / Nobody).
# Gate 3: no named person or company accused; the family message is labelled EXAMPLE.
LINES=[
('hook','बाबा! नया नंबर, पर डीपी पापा की. बोले, अर्जेंट पैसे भेजो!','Baba! Naya number, par DP Papa ki. Bole, urgent paise bhejo!','c',''),
('hook','डीपी पापा की है, तो पापा हैं? नहीं. डीपी कोई भी कॉपी कर लेता है.','DP Papa ki hai, toh Papa hain? Nahi. DP koi bhi copy kar leta hai.','b',''),
('share','उन पापा को भेजो, जिनकी डीपी सबको दिखती है.','Un Papa ko bhejo, jinki DP sabko dikhti hai.','b',''),
('share','तो डीपी कैसे बचाएँ?','Toh DP kaise bachayein?','c',''),
('s1','पहला: व्हाट्सऐप में सेटिंग्स, प्राइवेसी, फिर प्रोफ़ाइल फ़ोटो.','Pehla: WhatsApp mein Settings, Privacy, phir Profile photo.','b',''),
('s2','दूसरा: एवरीवन लिखा है? माई कॉन्टैक्ट्स करो. अनजान नंबर को डीपी दिखेगी ही नहीं.','Doosra: Everyone likha hai? My contacts karo. Anjaan number ko DP dikhegi hi nahi.','b',''),
('why','पर फ़ोटो कहीं और से भी उठ सकती है. इसलिए तीसरा: पुराने नंबर पे कॉल करो.','Par photo kahin aur se bhi uth sakti hai. Isliye teesra: purane number pe call karo.','b',''),
('end','पापा ख़ुद हाँ बोलें, तभी पैसे. धोखा हुआ, तो उन्नीस तीस. कमेंट करो गाइड.','Papa khud haan bolein, tabhi paise. Dhokha hua, toh 1930. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panic',action='full-screen, holds up the phone',rule='format 3 hook: the belief, said as a panic, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('urgent','c','blown','shocked',1)],
      caps=[('baba','*Naya* number'),('par','DP *Papa* ki'),('bole','*Urgent* paise bhejo')]),
 dict(emotion='calm-firm',action='stop palm, then points; hit on COPY',rule='belief broken by ~6 s',hit='copy',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('nahi','b','count','explaining',1),('copy','b','point','smug',1),('copy','c','leanin','shocked',1)],
      caps=[('dp','Papa ki DP = *Papa*?'),('nahi','*Nahi*'),('dp','DP koi bhi *copy* kare')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('jinki','b','explain','explaining',1),('sabko','c','blown','shocked',1)],
      caps=[('un','*Papa* ko bhejo'),('jinki','DP *sabko* dikhti hai')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('bachayein','c','phone','confused',1)],
      caps=[('toh','DP kaise *bachayein*?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: WhatsApp > Settings > Privacy > Profile photo',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('privacy','b','count','explaining',1),('profile','c','leanin','neutral',0)],
      caps=[('pehla','WhatsApp *Settings*'),('privacy','*Privacy*'),('phir','*Profile photo*')]),
 dict(emotion='explaining',action='explain then thumbs up',rule='step 2: Everyone -> My contacts',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('my','b','thumb','happy',1),('anjaan','c','thumb','happy',1)],
      caps=[('doosra','*Everyone* likha?'),('my','*My contacts* karo'),('anjaan','Anjaan ko *DP nahi*')]),
 dict(emotion='serious',action='palm, then stop; hit on CALL',rule='the real answer to the 6 s question: verify on the old number',hit='call',
      keys=[(None,'b','palm','explaining',1),(None,'c','idle','confused',0),('isliye','b','count','explaining',1),('call','b','stop','smug',1),('call','c','blown','shocked',1)],
      caps=[('par','Photo *kahin aur* se bhi'),('isliye','*Purane* number pe'),('call','*Call* karo')]),
 dict(emotion='decisive',action='point, then waves',rule='rule + 1930; one ask GUIDE',
      keys=[(None,'b','point','smug',1),(None,'c','idle','neutral',0),('dhokha','b','explain','explaining',1),('dhokha','c','leanin','neutral',1),('comment','b','wave','happy',1),('comment','c','thumb','happy',1)],
      caps=[('papa','*Haan* bolein, tabhi paise'),('dhokha','Dhokha? *1930*'),('comment','Comment karo *GUIDE*')]),
]

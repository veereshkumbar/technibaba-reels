# 9 AM tutorial, 5 Dec 2026 (Sat): "Mummy ne bas 6 digit ka code bheja, aur poora WhatsApp chor ke paas" -> WhatsApp Two-step verification PIN. Premium look, Hindi.
# Format 5 (won't work, unless): "Sirf 'code mat batao' se kaam nahi chalega" -> "...jab tak two-step PIN on nahi". Question at 6 s: "Ye PIN on kaise karun, aur ye code ke baad bhi kaise bachata hai?"
# Skip-rate rule not active (median last 10 = 42.4% < 45%); hook page one idea anyway.
# Facts: WhatsApp Help Center 'About registration and two-step verification' (manage under Settings > Account > Two-step verification; PIN different from the 6-digit SMS registration code; 7-day wait if PIN unknown);
#  WhatsApp FAQ 'About two-step verification' (optional email for PIN reset link); The Quint WebQoof (20 Mar 2025): 'accidentally sent you a code' scam, Settings > Account > Two-step verification > turn on > PIN > confirm > email;
#  Tribune (28 Mar 2025): same OTP trick, hijacker uses your contacts; Bitdefender (26 Aug 2026) + Malwarebytes (28 Aug 2026): same path, newer versions offer an alphanumeric password instead of the 6-digit PIN, gradual rollout.
# Gate 3: no named person/company accused; chat on screen labelled EXAMPLE.
LINES=[
('hook','मम्मी ने बस छह अंकों का कोड भेजा, और पूरा व्हाट्सऐप चोर के पास!','Mummy ne bas 6 digit ka code bheja, aur poora WhatsApp chor ke paas!','c',''),
('hook','सिर्फ़ कोड मत बताओ, इससे काम नहीं चलेगा. व्हाट्सऐप तभी बचेगा, जब टू स्टेप पिन ऑन हो.','Sirf code mat batao, isse kaam nahi chalega. WhatsApp tabhi bachega, jab two-step PIN on ho.','b',''),
('share','मम्मी को भेजो, जो गलती से कोड आया वाले मैसेज पे कोड भेज देती हैं.','Mummy ko bhejo, jo galti se code aaya wale message pe code bhej deti hain.','b',''),
('share','ये पिन ऑन कैसे करूँ?','Ye PIN on kaise karun?','c',''),
('s1','पहला: व्हाट्सऐप सेटिंग्स, अकाउंट, टू स्टेप वेरिफ़िकेशन.','Pehla: WhatsApp Settings, Account, Two-step verification.','b',''),
('s2','दूसरा: टर्न ऑन. अपना पिन बनाओ, जन्मदिन नहीं.','Doosra: Turn on. Apna PIN banao, birthday nahi.','b',''),
('s3','तीसरा: ईमेल जोड़ो, ताकि पिन भूलो तो रीसेट हो सके.','Teesra: Email jodo, taaki PIN bhoolo toh reset ho sake.','b',''),
('end','अब कोड चला भी गया, पिन के बिना चोर सीधा अंदर नहीं आएगा. कमेंट करो गाइड.','Ab code chala bhi gaya, PIN ke bina chor seedha andar nahi aayega. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panicked',action='full-screen, holds up the phone',rule='format 5 hook: the loss first, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('poora','c','blown','shocked',1)],
      caps=[('mummy','Bas *6 digit* code'),('poora','WhatsApp *chor* ke paas')]),
 dict(emotion='calm-firm',action='stop palm, then points',rule='claim by ~6 s: won\'t work unless two-step PIN; hit on PIN',hit='pin',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('tabhi','b','explain','explaining',1),('pin','b','point','smug',1),('pin','c','leanin','shocked',1)],
      caps=[('sirf','Sirf *code mat batao*'),('kaam','Kaafi *nahi*'),('tabhi','*Two-step PIN* on')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('galti','b','explain','explaining',1),('deti','c','blown','shocked',1)],
      caps=[('mummy','*Mummy* ko bhejo'),('galti','"Galti se *code* aaya"'),('deti','Code *bhej* deti')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kaise','c','phone','confused',1)],
      caps=[('ye','PIN on *kaise*?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: exact path',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('account','b','count','explaining',1),('twostep','c','leanin','neutral',0)],
      caps=[('pehla','*Settings* kholo'),('account','*Account*'),('twostep','*Two-step verification*')]),
 dict(emotion='explaining',action='explain then wag finger',rule='step 2: turn on + own PIN, not birthday',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('apna','b','count','explaining',1),('birthday','b','stop','sideeye',1),('birthday','c','shrug','confused',0)],
      caps=[('doosra','*Turn on*'),('apna','Apna *PIN*'),('birthday','Birthday *nahi*')]),
 dict(emotion='explaining',action='point then thumb',rule='step 3: email for PIN reset',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','neutral',0),('taaki','b','explain','explaining',1),('reset','c','thumb','happy',1)],
      caps=[('teesra','*Email* jodo'),('taaki','PIN bhoole? *Reset*')]),
 dict(emotion='decisive',action='stop, then waves',rule='answer (code without PIN = locked out), hit on ANDAR; one ask GUIDE; loops to "code bheja"',hit='andar',
      keys=[(None,'b','stop','smug',1),(None,'c','idle','shocked',0),('andar','b','thumb','smug',1),('andar','c','thumb','happy',1),('comment','b','wave','happy',1)],
      caps=[('ab','Code gaya *bhi*'),('pin','PIN bina *andar nahi*'),('comment','Comment karo *GUIDE*')]),
]

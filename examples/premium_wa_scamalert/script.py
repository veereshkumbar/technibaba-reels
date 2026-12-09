# 9 AM tutorial, 9 Dec 2026 (Wed): WhatsApp Scam Alert (launched in India 8 Dec with SEBI) is OFF by default -> Settings > Account > Scam Alert. Premium look, Hindi.
# Format 3 (common belief -> contradiction). Question at 6 s: "On kahan se karun?"
# Facts: MacRumors 8 Dec 2026 (optional, Settings > Account > Scam Alert, unknown senders, pauses chat, shows where sent from + shared groups, block/report or trust, on-device);
#  themodems (off by default, 'This may be a scam', Block / Chat for now); Beebom 8 Dec (India with SEBI, phased, update app, English only, more languages 2027, not calls);
#  FPJ 8 Dec (SEBI partnership, Settings > Account > Scam Alert, Chat for now / Trust chat / details incl. SIM country); Hans India 8 Dec (launched Tuesday at SEBI office Mumbai, off by default).
# Gate 3: no accusation of a named person/company; sample message labelled EXAMPLE.
LINES=[
('hook','बाबा! व्हाट्सऐप अब ख़ुद स्कैम पकड़ेगा. अब पापा सेफ़!','Baba! WhatsApp ab khud scam pakdega. Ab Papa safe!','c',''),
('hook','नहीं. ये नया स्कैम अलर्ट ऑफ़ आता है. ख़ुद ऑन करना पड़ता है.','Nahi. Ye naya Scam Alert OFF aata hai. Khud on karna padta hai.','b',''),
('share','उन पापा को भेजो, जिन्हें व्हाट्सऐप पे स्टॉक टिप्स आती हैं.','Un Papa ko bhejo, jinhe WhatsApp pe stock tips aati hain.','b',''),
('share','ऑन कहाँ से करूँ?','On kahan se karun?','c',''),
('s1','पहला: व्हाट्सऐप अपडेट करो. फिर सेटिंग्स, अकाउंट.','Pehla: WhatsApp update karo. Phir Settings, Account.','b',''),
('s2','दूसरा: स्कैम अलर्ट, टॉगल ऑन. ऑप्शन नहीं दिखा, तो कुछ दिन बाद फिर देखो.','Doosra: Scam Alert, toggle on. Option nahi dikha, toh kuch din baad phir dekho.','b',''),
('alert','अब अनजान नंबर से शक वाला मैसेज आया, तो चैट रुक जाएगी.','Ab anjaan number se shak wala message aaya, toh chat ruk jayegi.','b',''),
('end','तीसरा: ब्लॉक दबाओ. बस, अभी ये सिर्फ़ इंग्लिश मैसेज पकड़ता है. कमेंट करो गाइड.','Teesra: Block dabao. Bas, abhi ye sirf English message pakadta hai. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='relieved-excited',action='full-screen, holds up the phone',rule='format 3 hook: the common belief, frame 0',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','neutral',0),('papa','c','thumb','happy',1)],
      caps=[('baba','WhatsApp khud *scam* pakdega'),('ab','Ab Papa *safe*')]),
 dict(emotion='calm-firm',action='stop palm, then points',rule='contradiction by ~5 s: OFF by default; hit on OFF',hit='off',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('off','b','point','smug',1),('off','c','leanin','shocked',1),('khud','b','explain','explaining',1)],
      caps=[('nahi','Naya *Scam Alert*'),('off','*OFF* aata hai'),('khud','Khud *on* karo')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('jinhe','b','explain','explaining',1),('stock','c','blown','shocked',1)],
      caps=[('un','*Papa* ko bhejo'),('jinhe','*Stock tips* wale')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kahan','c','phone','confused',1)],
      caps=[('on','On *kahan* se?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: update, Settings > Account',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('phir','b','count','explaining',1),('account','c','leanin','neutral',0)],
      caps=[('pehla','WhatsApp *update*'),('phir','*Settings*'),('account','*Account*')]),
 dict(emotion='explaining',action='explain then shrug',rule='step 2: Scam Alert toggle on; phased rollout honesty',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('toggle','c','thumb','happy',1),('option','b','shrug','explaining',1),('baad','c','leanin','neutral',1)],
      caps=[('doosra','*Scam Alert*'),('toggle','Toggle *ON*'),('option','Nahi dikha? *Baad* mein')]),
 dict(emotion='serious',action='stop palm',rule='the answer: what it does; hit on RUK',hit='ruk',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('ruk','b','point','smug',1),('ruk','c','blown','shocked',1),('jayegi','b','stop','smug',0)],
      caps=[('ab','*Anjaan* number'),('toh','Chat *ruk* jayegi')]),
 dict(emotion='decisive',action='point, then waves',rule='step 3 + honest limit; one ask GUIDE',
      keys=[(None,'b','point','smug',1),(None,'c','idle','neutral',0),('bas','b','explain','explaining',1),('english','c','shrug','confused',1),('comment','b','wave','happy',1),('comment','c','thumb','happy',1)],
      caps=[('teesra','*Block* dabao'),('bas','Abhi sirf *English*'),('comment','Comment karo *GUIDE*')]),
]

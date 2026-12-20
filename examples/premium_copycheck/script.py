# 9 AM slot, 20 Dec 2026 (Sun, Creator Guide): Edits "Check copyright" before posting. Format 5: post ke baad = der, unless check pehle.
# Facts: Metricool Instagram news 18 Dec 2026 (path); Jonah Manzano Threads Dec 2026 (path); SocialBee Dec 2026 (iOS); Edits App Store (free, Instagram).
# Gate 3: platform feature only, no allegation.
LINES=[
('hook','बाबा! रील डाली, और लिखा आया: ऑडियो अनअवेलेबल!','Baba! Reel daali, aur likha aaya: Audio unavailable!','c',''),
('hook','पोस्ट के बाद पता चला, तो देर हो गई. अब एडिट्स ऐप, पोस्ट से पहले ही गाना चेक करता है.','Post ke baad pata chala, toh der ho gayi. Ab Edits app, post se pehle hi gaana check karta hai.','b',''),
('share','उस दोस्त को भेजो, जिसकी रील म्यूट हो गई थी.','Us dost ko bhejo, jiski reel mute ho gayi thi.','b',''),
('share','पहले चेक कैसे करूँ?','Pehle check kaise karun?','c',''),
('s1','पहला: एडिट्स में वीडियो बनाओ. प्रोजेक्ट के नाम के पास, एरो दबाओ.','Pehla: Edits mein video banao. Project ke naam ke paas, arrow dabao.','b',''),
('s2','दूसरा: चेक कॉपीराइट, फिर चेक माय वीडियो.','Doosra: Check copyright, phir Check my video.','b',''),
('why','तीसरा: वही मेन्यू फिर खोलो, रिज़ल्ट देखो. दिक्कत? गाना बदलो, फिर से चेक.','Teesra: wahi menu phir kholo, result dekho. Dikkat? Gaana badlo, phir se check.','b',''),
('end','अभी सिर्फ़ आईफ़ोन वाले एडिट्स ऐप में. चेक क्लियर, तब पोस्ट करो. कमेंट करो गाइड.','Abhi sirf iPhone wale Edits app mein. Check clear, tab post karo. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panicked',action='full-screen, holds up the phone',rule='format 5 hook: the symptom in quotes, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('unavailable','c','blown','shocked',1)],
      caps=[('baba','Reel *daali*'),('likha','*Audio unavailable*')]),
 dict(emotion='calm-firm',action='stop palm, then points; hit on PEHLE',rule='"won\'t work unless" by ~6 s',hit='pehle',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('der','b','palm','explaining',1),('edits','b','point','smug',1),('pehle','c','leanin','shocked',1)],
      caps=[('post','Post ke baad = *der*'),('edits','*Edits* app'),('pehle','Post se *pehle* check')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('mute','b','explain','explaining',1)],
      caps=[('us','Us *dost* ko bhejo'),('jiski','Jiski reel *mute* hui')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('karun','c','phone','confused',1)],
      caps=[('pehle','Pehle *kaise* check?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: project arrow',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('project','b','count','explaining',1),('arrow','c','thumb','happy',1)],
      caps=[('pehla','*Edits* mein video'),('project','Project ka *naam*'),('arrow','*Arrow* dabao')]),
 dict(emotion='explaining',action='explain then point',rule='step 2: Check copyright > Check my video',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('phir','b','point','happy',1),('phir','c','leanin','neutral',0)],
      caps=[('doosra','*Check copyright*'),('phir','*Check my video*')]),
 dict(emotion='serious',action='palm, counts',rule='step 3: results, change music, re-check',
      keys=[(None,'b','palm','explaining',1),(None,'c','idle','confused',0),('dikkat','b','count','explaining',1),('badlo','c','leanin','neutral',1)],
      caps=[('teesra','*Result* dekho'),('dikkat','Dikkat? *Gaana badlo*'),('se','Phir se *check*')]),
 dict(emotion='decisive',action='point, stop on CLEAR, then waves',rule='the answer to the 6 s question; honest limit (iPhone only); one ask GUIDE',hit='clear',
      keys=[(None,'b','point','smug',1),(None,'c','idle','neutral',0),('check','b','stop','explaining',1),('clear','c','thumb','happy',1),('comment','b','wave','happy',1)],
      caps=[('abhi','Abhi sirf *iPhone*'),('check','Check *clear*, tab post'),('comment','Comment karo *GUIDE*')]),
]

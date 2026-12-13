# 9 AM slot, 13 Dec 2026 (Sun, Creator Guide): Instagram AI label rule (from 2 Dec 2026). Format 3: belief 'label = reach giregi' -> 'ulta'.
# Facts: TechCrunch 2 Dec 2026; Gizmodo; Digital Trends 2 Dec 2026; Wallmag; Geekman 8 Dec 2026; Instagram Help 761121959519495.
# Gate 3: verified platform policy only, no allegation.
LINES=[
('hook','बाबा! एआई वाली रील पे लेबल लगाऊँ? रीच गिर जाएगी!','Baba! AI wali reel pe label lagaun? Reach gir jayegi!','c',''),
('hook','उल्टा. दो दिसंबर से, बिना लेबल वाली असली जैसी एआई रील, नए लोगों को रिकमेंड नहीं होगी.','Ulta. 2 December se, bina label wali asli jaisi AI reel, naye logon ko recommend nahi hogi.','b',''),
('share','उस दोस्त को भेजो, जो एआई से रील्स बनाता है.','Us dost ko bhejo, jo AI se reels banata hai.','b',''),
('share','तो लेबल कैसे लगाऊँ?','Toh label kaise lagaun?','c',''),
('s1','पहला: रील बनाओ, नेक्स्ट. आख़िरी स्क्रीन पे, एआई लेबल ऑन.','Pehla: reel banao, Next. Aakhri screen pe, AI label ON.','b',''),
('s2','दूसरा: कार्टून? लेबल ज़रूरी नहीं. असली जैसी फ़ोटो, वीडियो, आवाज़? ज़रूरी.','Doosra: cartoon? Label zaroori nahi. Asli jaisi photo, video, awaaz? Zaroori.','b',''),
('why','तीसरा: नोटिस आया? लेबल जोड़ो. ग़लत फ़्लैग हुआ, तो रिव्यू माँगो.','Teesra: notice aaya? Label jodo. Galat flag hua, toh review maango.','b',''),
('end','इंस्टाग्राम कहता है, लेबल से रीच नहीं गिरती. बिना लेबल बार बार? पूरी प्रोफ़ाइल. कमेंट करो गाइड.','Instagram kehta hai, label se reach nahi girti. Bina label baar baar? Poori profile. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='worried',action='full-screen, holds up the phone',rule='format 3 hook: the belief in the viewer words, frame 0',
      keys=[(None,'c','phone','confused',1),(None,'b','idle','neutral',0),('reach','c','blown','shocked',1)],
      caps=[('baba','*AI* wali reel'),('label','*Label* lagaun?'),('reach','Reach *giregi*')]),
 dict(emotion='calm-firm',action='stop palm, then points; hit on RECOMMEND',rule='belief broken by ~6 s',hit='recommend',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('bina','b','count','explaining',1),('recommend','b','point','smug',1),('recommend','c','leanin','shocked',1)],
      caps=[('ulta','*Ulta*'),('bina','*Bina label* AI reel'),('naye','Naye logon ko *recommend nahi*')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('ai','b','explain','explaining',1)],
      caps=[('us','Us *dost* ko bhejo'),('ai','Jo *AI* se reels banata')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('lagaun','c','phone','confused',1)],
      caps=[('toh','Label *kaise* lagaun?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: share screen toggle',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('aakhri','b','count','explaining',1),('on','c','thumb','happy',1)],
      caps=[('pehla','Reel banao, *Next*'),('aakhri','*Aakhri* screen'),('ai','*AI label* ON')]),
 dict(emotion='explaining',action='explain then palm',rule='step 2: what needs a label',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('label','b','thumb','happy',1),('asli','b','palm','explaining',1),('asli','c','leanin','neutral',0)],
      caps=[('doosra','*Cartoon*?'),('label','Label *zaroori nahi*'),('asli','*Asli jaisi*? Zaroori')]),
 dict(emotion='serious',action='palm, counts',rule='step 3: notice -> add label or request a review',
      keys=[(None,'b','palm','explaining',1),(None,'c','idle','confused',0),('label','b','count','explaining',1),('galat','c','leanin','neutral',1)],
      caps=[('teesra','*Notice* aaya?'),('label','Label *jodo*'),('galat','Galat? *Review* maango')]),
 dict(emotion='decisive',action='point, stop on PROFILE, then waves',rule='the answer to the 6 s question + profile risk; one ask GUIDE',hit='profile',
      keys=[(None,'b','point','smug',1),(None,'c','idle','neutral',0),('bina','b','stop','explaining',1),('profile','c','blown','shocked',1),('comment','b','wave','happy',1),('comment','c','thumb','happy',1)],
      caps=[('instagram','Label se reach *nahi girti*'),('bina','Bina label *baar baar*?'),('poori','*Poori profile*'),('comment','Comment karo *GUIDE*')]),
]

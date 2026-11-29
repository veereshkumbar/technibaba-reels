# Plain split layout (TEST old-look day 3, 29 Nov 2026 5 PM): "243 ki lead, chase aaram se?"  c = Chotu, b = Techni Baba.
LINES=[
('q','बाबा! दो सौ तैंतालीस की लीड, दो दिन बाकी. इंडिया चेज़ कर लेगा ना?','Baba! 243 ki lead, do din baaki. India chase kar lega na?','c',''),
('claim','डेटा कहता है, इस मैदान पे ये चेज़, रिकॉर्ड होगा.','Data kehta hai, is maidan pe ye chase, RECORD hoga.','b',''),
('share','उस दोस्त को भेजो, जो बोले कुछ भी हो सकता है!','Us dost ko bhejo, jo bole kuch bhi ho sakta hai!','c',''),
('rec','हैगली पे सबसे बड़ा चेज़, दो सौ पचासी. और न्यूज़ीलैंड के सात विकेट अभी बाकी.','Hagley pe sabse bada chase: 285. Aur NZ ke saat wicket abhi baaki.','b',''),
('big','पिछले साल वेस्ट इंडीज़ ने यहाँ चार सौ सत्तावन बनाए. फिर भी, ड्रॉ.','Pichhle saal West Indies ne yahan 457 banaye. Phir bhi, DRAW.','b',''),
('big','तो चेज़ मतलब, रिकॉर्ड तोड़ना?','Toh chase matlab, record todna?','c',''),
('end','हाँ. यहाँ दो सौ पचासी से बड़ा चेज़, आज तक नहीं हुआ.','Haan. Yahan 285 se bada chase, aaj tak nahi hua.','b',''),
('end','आप बताओ, इंडिया, चेज़ या ड्रॉ?','Aap batao, India: CHASE ya DRAW?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='excited',action='points at the scoreboard, then shrugs',rule='hook by 1.5s, full-screen payoff before the split',
      keys=[(None,'c','point','happy',1),(None,'b','idle','neutral',0),('baaki','c','count','happy',1),('chase','c','shrug','confused',1)],caps=[('baba','*243* ki lead'),('do','*2 din* baaki'),('india','*Chase* ho jayega?')]),
 dict(emotion='stern',action='stop hand, points at RECORD',rule='claim by 6s: it would be a ground record',hit='record',
      keys=[(None,'b','stop','smug',1),(None,'c','idle','neutral',0),('maidan','b','explain','explaining',1),('record','b','point','explaining',1),('record','c','blown','shocked',1)],caps=[('data','*Data* kehta hai'),('maidan','Is *maidan* pe'),('record','= *RECORD*')]),
 dict(emotion='sheepish',action='laughs, points sideways at the phone',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('kuch','c','up','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('kuch','*Kuch bhi* ho sakta')]),
 dict(emotion='explaining',action='points up at 285, then counts wickets',rule='one visual: the ground record card + wickets left',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('285','b','point','explaining',1),('saat','b','count','explaining',1),('baaki','c','leanin','confused',1)],caps=[('hagley','*Hagley* record'),('285','*285* chase'),('saat','NZ: *7 wicket* baaki')]),
 dict(emotion='stern',action='palm on 457, stop hand on DRAW',rule='hit-stop on DRAW (the twist)',hit='draw',
      keys=[(None,'b','explain','explaining',0),(None,'c','idle','neutral',0),('457','b','point','explaining',1),('draw','b','stop','smug',1),('draw','c','blown','shocked',1)],caps=[('pichhle','WI, *2025*'),('457','*457* banaye'),('draw','Phir bhi *DRAW*')]),
 dict(emotion='worried',action='leans in, hands on head',rule='short reaction beat',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0),('todna','c','blown','shocked',1)],caps=[('toh','Record *todna*?')]),
 dict(emotion='calm',action='thumb, then points up at the stamp',rule='answer the question in the last 20%',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','neutral',0),('285','b','count','explaining',0),('aaj','b','point','explaining',1)],caps=[('haan','*Haan*'),('285','285 se *bada*?'),('aaj','*Aaj tak nahi*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('chase','b','wave','happy',1)],caps=[('aap','*India*...'),('chase','*CHASE ya DRAW?*')]),
]

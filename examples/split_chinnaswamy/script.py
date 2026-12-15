# Plain split layout (old look, 15 Dec 2026 5 PM): "Bengaluru mein chakke aasaan kyun? Chhota ground + patli hawa". IND v SL 2nd ODI, Chinnaswamy, Wed 16 Dec 2026, 2 PM.  c = Chotu, b = Techni Baba.
# Script format 2 (not A, not B, actually C): not 'sirf batsman ki taakat', not 'sirf pitch', actually ground size + altitude (thin air).
# Facts: Wisden CWC23 venue guide: Bengaluru straight 65 m (avg), squares 55-60 m; Ahmedabad straight 75 m; "short boundaries and high altitude have made Bengaluru a high-scoring ground".
# The Cricket Lounge (Apr 2023): stadium ~900 m above sea level, thin air = less resistance for the ball. Wikipedia: small boundaries, Harshal Patel 'small ground and the ball generally flies'.
# IANS via Telangana Today (15 Dec 2026) + Esquire India: 2nd ODI Wed 16 Dec, 2 PM, Chinnaswamy (short boundaries, batting-friendly); India lost 1st ODI by 6 wkts; 3rd ODI 19 Dec Ahmedabad.
LINES=[
('q','बाबा! बेंगलुरु में छक्के इतने आसान क्यों?','Baba! Bengaluru mein chakke itne aasaan kyun?','c',''),
('notab','सिर्फ़ बैट्समैन की ताकत? नहीं. सिर्फ़ पिच? वो भी नहीं.','Sirf batsman ki taakat? Nahi. Sirf pitch? Woh bhi nahi.','b',''),
('notab','असली वजह दो. छोटा ग्राउंड, और पतली हवा!','Asli wajah do: chhota ground, aur patli hawa!','b',''),
('share','रुको! उस दोस्त को भेजो, जो बोले, चिन्नास्वामी पे छक्का, मतलब बड़ा प्लेयर!','Ruko! Us dost ko bhejo, jo bole, Chinnaswamy pe chakka matlab bada player!','c',''),
('how','विज़डन के हिसाब से, यहाँ सीधी बाउंड्री, एवरेज पैंसठ मीटर.','Wisden ke hisaab se, yahan seedhi boundary average 65 meter.','b',''),
('how','और अहमदाबाद में?','Aur Ahmedabad mein?','c',''),
('how','पचहत्तर मीटर. पूरे दस मीटर का फ़र्क!','75 meter. Poore 10 meter ka farak!','b',''),
('end','और बेंगलुरु, समुद्र से लगभग नौ सौ मीटर ऊपर. हवा पतली, गेंद पे रुकावट कम.','Aur Bengaluru samundar se lagbhag 900 meter upar. Hawa patli, gend pe rukawat kam.','b',''),
('end','तो वही शॉट, यहाँ ज़्यादा दूर जाता है.','Toh wahi shot, yahan zyada door jaata hai.','b',''),
('end','कल दो बजे बेंगलुरु में, स्कोर कितना? तीन सौ, या साढ़े तीन सौ?','Kal 2 baje Bengaluru: score kitna? 300 ya 350?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='mimes a big six, looks up',rule='hook by 1.5s, payoff visual (65 m vs 75 m + 900 m) on frame 0',
      keys=[(None,'c','blown','shocked',1),(None,'b','idle','neutral',0),('chakke','c','up','shocked',1),('kyun','c','shrug','confused',1)],caps=[('baba','Bengaluru mein *chakke*'),('aasaan','Itne *aasaan* kyun?')]),
 dict(emotion='smug',action='stop hand twice',rule='format 2: not A (power), not B (only pitch)',
      keys=[(None,'b','stop','smug',1),(None,'c','leanin','confused',0),('nahi','b','count','explaining',1),('pitch','b','palm','explaining',1),('woh','b','stop','smug',1)],caps=[('sirf','Sirf *taakat*?'),('pitch','Sirf *pitch*?')]),
 dict(emotion='explaining',action='counts two fingers, points',rule='actually C by 10s',
      keys=[(None,'b','count','explaining',1),(None,'c','leanin','confused',0),('chhota','b','point','smug',1),('hawa','c','blown','shocked',1)],caps=[('asli','Asli wajah *do*'),('chhota','*Chhota* ground'),('hawa','*Patli* hawa')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('chinnaswamy','c','palm','happy',1)],caps=[('ruko','Us *dost* ko bhejo...'),('chinnaswamy','"Chakka = *bada player*"')]),
 dict(emotion='explaining',action='explains along the ground map',rule='one visual: straight boundary 65 m',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('boundary','b','point','explaining',1),('65','b','count','explaining',1)],caps=[('wisden','Seedhi *boundary*'),('65','Average *65 m*')]),
 dict(emotion='confused',action='leans in, asks',rule='set up comparison',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0)],caps=[('aur','Aur *Ahmedabad*?')]),
 dict(emotion='explaining',action='points, hit-stop on 10',rule='hit-stop on 10',hit='10',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','neutral',0),('10','c','blown','shocked',1)],caps=[('75','Ahmedabad *75 m*'),('10','*10 m* ka farak')]),
 dict(emotion='calm',action='points up, explains air',rule='close the loop part 1: altitude; hit-stop on 900',hit='900',
      keys=[(None,'b','up','explaining',1),(None,'c','idle','neutral',0),('900','c','blown','shocked',1),('hawa','b','explain','explaining',1)],caps=[('aur','Samundar se *900 m* upar'),('hawa','Hawa patli, *rukawat kam*')]),
 dict(emotion='proud',action='thumbs up, mimes ball carrying',rule='close the loop: same shot goes further',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','happy',0),('zyada','b','point','smug',1)],caps=[('toh','Wahi shot, *zyada door*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('score','c','count','happy',1),('300','b','wave','happy',1)],caps=[('kal','Kal *2 baje*, Bengaluru'),('300','*300 ya 350?*')]),
]

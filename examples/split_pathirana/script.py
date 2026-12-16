# Plain split layout (old look, 16 Dec 2026 5 PM): "28 crore ki boli, milenge 18". IPL 2027 auction, Goa, 16 Dec 2026.  c = Chotu, b = Techni Baba.
# Script format 3 (common belief -> contradict): belief 'boli jitni, kamai utni' -> 'milenge sirf 18'. Question at 6 s: 'baaki 10 crore kahan gaye?' answered last (BCCI player welfare fund).
# Facts (16 Dec 2026): ESPN India: MI bought Matheesha Pathirana for INR 28 crore, most expensive in IPL auction history (Pant 27 crore, LSG, 2025 mega auction); maximum fee rule from 2025 caps an overseas player at a mini-auction: he receives 18 crore.
# The Daily Star: full 28 crore deducted from MI purse; 10 crore to BCCI player welfare fund. Sunday Guardian: cap = lower of highest retention price (18) and highest mega-auction bid (27); aim: stop overseas players skipping the mega auction to earn more at mini auctions; Indian players not capped.
# iplt20.com auction page: MI purse left Rs 2.25 crore.
LINES=[
('q','बाबा! पथिराना को अट्ठाईस करोड़ मिल गए!','Baba! Pathirana ko 28 crore mil gaye!','c',''),
('notab','बोली अट्ठाईस की. पर मिलेंगे, सिर्फ़ अठारह करोड़.','Boli 28 ki. Par milenge sirf 18 crore.','b',''),
('notab','तो बाकी दस करोड़? मुंबई बचा लेगी?','Toh baaki 10 crore? Mumbai bacha legi?','c',''),
('share','उस दोस्त को भेजो, जो बोले, बोली जितनी, कमाई उतनी!','Us dost ko bhejo, jo bole, boli jitni, kamai utni!','c',''),
('how','ई एस पी एन के मुताबिक, आज मुंबई ने अट्ठाईस करोड़ लगाए. नया रिकॉर्ड.','ESPN ke mutabik, aaj Mumbai ne 28 crore lagaye. Naya record.','b',''),
('how','पर मिनी ऑक्शन में, विदेशी खिलाड़ी की फ़ीस की लिमिट है. अठारह करोड़.','Par mini auction mein videshi khiladi ki fees ki limit hai: 18 crore.','b',''),
('end','पर्स से पूरे अट्ठाईस कटेंगे. बाकी दस, बीसीसीआई के वेलफ़ेयर फ़ंड में.','Purse se poore 28 katenge. Baaki 10, BCCI ke welfare fund mein.','b',''),
('end','ताकि विदेशी खिलाड़ी, बड़ा ऑक्शन छोड़ के, छोटे में ज़्यादा न कमाएँ.','Taaki videshi khiladi bada auction chhod ke, chhote mein zyada na kamayein.','b',''),
('end','ये नियम, सही या ग़लत? एक शब्द में बताओ!','Ye niyam SAHI ya GALAT? Ek word mein batao!','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='arms up, celebrates the number',rule='hook by 1.5s, payoff visual (28 boli / 18 milenge / 10 ?) on frame 0',
      keys=[(None,'c','blown','shocked',1),(None,'b','idle','neutral',0),('28','c','up','happy',1)],caps=[('baba','Pathirana ko *28 crore*?')]),
 dict(emotion='smug',action='stop hand, then counts',rule='format 3: contradict the belief; hit-stop on 18',hit='18',
      keys=[(None,'b','stop','smug',1),(None,'c','leanin','confused',0),('par','b','count','explaining',1),('18','c','blown','shocked',1)],caps=[('boli','Boli *28 crore*'),('par','Milenge sirf *18*')]),
 dict(emotion='confused',action='shrugs, leans in',rule='plant the question: where is 10 crore?',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('mumbai','c','leanin','confused',1)],caps=[('toh','Baaki *10 crore*?'),('mumbai','Mumbai *bacha legi*?')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('boli','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('boli','"Boli jitni, *kamai utni*"')]),
 dict(emotion='explaining',action='explains along the auction board',rule='one visual: record board 28 vs 27',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('28','b','point','explaining',1),('aaj','b','palm','explaining',1),('naya','c','blown','shocked',1)],caps=[('espn','Goa auction: *28 crore*'),('naya','IPL ka *naya record*')]),
 dict(emotion='explaining',action='palm flat, draws the limit line',rule='one visual: cap line at 18',
      keys=[(None,'b','palm','explaining',1),(None,'c','idle','neutral',0),('limit','b','stop','smug',1),('18','b','point','explaining',1)],caps=[('par','Videshi khiladi: *limit*'),('limit','Max fees *18 crore*')]),
 dict(emotion='calm',action='points to the split bar; hit-stop on welfare',rule='close the loop: 28 = 18 + 10 to the BCCI fund',hit='welfare',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('baaki','b','point','explaining',1),('welfare','c','blown','shocked',1)],caps=[('purse','Purse se *poore 28*'),('baaki','10 crore: *BCCI welfare fund*')]),
 dict(emotion='proud',action='thumbs up, explains why',rule='the why, last 20%',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','happy',0),('bada','b','palm','explaining',1),('chhote','b','count','smug',1)],caps=[('taaki','Bada auction *chhod ke*?'),('chhote','Chhote mein *zyada nahi*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('sahi','b','wave','happy',1)],caps=[('ye','*SAHI ya GALAT?*'),('ek','Ek *word* mein batao')]),
]

# Plain split layout (old look, 21 Dec 2026 5 PM): "163 chahiye the. Phir bhi haare?" AUS v NZ 2nd Test, Adelaide, day 5 (21 Dec 2026): NZ won by 77 runs.
# Script format 2 (not A, not B, actually C): not Head (151 + 55), not a big target (163 in the last session) -> actually ONE over after tea (Green run out by Phillips, Smith out in the same over).
# Question at 6 s: 'Toh haare kyun?' -> 'Ek over mein kya hota hai?' answered last (two set batters gone in one over, then 273 all out).
# Facts: NZ 384 & 329/8d, AUS 363 & 273, NZ won by 77; first Test win in Australia since 2011 (IANS, IOL, Telangana Today, ANI headline, 21 Dec 2026); needed 163 at tea (IANS, IOL); Head 151 & 55 (IANS, Telangana Today, IOL); Green run out by Phillips, Smith (61) out in the same over (IOL, Telangana Today; IANS: two wickets in one over); Green 40 (Telangana Today).
LINES=[
('q','बाबा! एक सौ तिरसठ रन चाहिए थे. फिर भी ऑस्ट्रेलिया हारा?','Baba! 163 run chahiye the. Phir bhi Australia haara?','c',''),
('claim','न्यूज़ीलैंड सतहत्तर रन से जीता, पंद्रह साल बाद! हेड फेल? नहीं, एक सौ इक्यावन और पचपन.','NZ 77 run se jeeta, 15 saal baad! Head fail? Nahi, 151 aur 55.','b',''),
('nota','टारगेट बड़ा? नहीं. असली वजह, चाय के बाद का एक ओवर!','Target bada? Nahi. Asli wajah, chai ke baad ka EK over!','b',''),
('share','उस दोस्त को भेजो, जो बोले स्मिथ खड़ा है तो मैच पक्का!','Us dost ko bhejo, jo bole Smith khada hai toh match pakka!','c',''),
('over','एक ओवर में क्या ही होता है?','Ek over mein kya hi hota hai?','c',''),
('over','ग्रीन एक रन के लिए भागा. फिलिप्स का थ्रो, रन आउट!','Green ek run ke liye bhaaga. Phillips ka throw, RUN OUT!','b',''),
('over','उसी ओवर में स्मिथ भी आउट. दो सेट बल्लेबाज़ गए, इकसठ और चालीस!','Usi over mein Smith bhi out. Do set batsman gaye, 61 aur 40!','b',''),
('end','फिर दो सौ तिहत्तर पे ऑल आउट. ये रन आउट, लक या स्किल?','Phir 273 pe all out. Ye run out, LUCK ya SKILL?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='arms up, cannot believe it',rule='hook by 1.5s, payoff visual (163 needed) on frame 0',
      keys=[(None,'c','blown','shocked',1),(None,'b','idle','neutral',0),('phir','c','shrug','confused',1)],caps=[('baba','*163* chahiye the'),('phir','Phir bhi *haare*?')]),
 dict(emotion='explaining',action='palm out, result then not A',rule='news in one line; format 2 not A',
      keys=[(None,'b','palm','explaining',1),(None,'c','idle','confused',0),('15','c','leanin','shocked',1),('head','b','stop','smug',1)],caps=[('nz','NZ *77 run* se jeeta'),('15','*15 saal* baad'),('head','Head: *151 + 55*')]),
 dict(emotion='smug',action='counts; hit-stop on EK',rule='not B, actually C by ~10s; hit-stop',hit='ek',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','confused',0),('ek','c','blown','shocked',1)],caps=[('target','Target *bada*? Nahi'),('ek','*EK OVER*')]),
 dict(emotion='cheeky',action='points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','point','happy',1),(None,'b','idle','smug',0),('smith','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('smith','"Smith khada, *pakka*"')]),
 dict(emotion='confused',action='shrugs, re-asks',rule='re-hook with the open question',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0)],caps=[('ek','Ek over mein *kya*?')]),
 dict(emotion='explaining',action='points at the board',rule='one visual: the run out',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','neutral',0),('phillips','b','explain','explaining',1),('run','c','leanin','shocked',1)],caps=[('green','Green: *ek run*'),('phillips','Phillips ka *throw*'),('run','*RUN OUT*')]),
 dict(emotion='smug',action='counts two fingers; hit-stop on gaye',rule='the answer last: two set batters in one over',hit='gaye',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('do','b','palm','smug',1),('gaye','c','blown','shocked',1)],caps=[('usi','*Smith* bhi out'),('do','*2 set* batsman'),('61','*61 + 40*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','up','happy',1),(None,'b','idle','happy',0),('ye','c','point','happy',1),('luck','b','wave','happy',1)],caps=[('phir','*273* all out'),('ye','*LUCK ya SKILL?*')]),
]

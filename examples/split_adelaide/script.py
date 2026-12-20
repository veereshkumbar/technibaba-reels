# Plain split layout (old look, 20 Dec 2026 5 PM): "351 chase. Aaram se?" AUS v NZ 2nd Test, Adelaide, day 4 ended 20 Dec 2026: NZ 329/8 dec, Australia need 351, 9/0 at stumps.
# Script format 3 (common belief -> contradict): belief '351 toh aaram se ho jayega (kal India ne 312 chase kiya)' -> 'Adelaide mein 124 saal se 315 se bada chase nahi hua'. Question at 6 s: 'ODI mein ho gaya, Test mein kyun nahi?' answered last (bowler limit + field restrictions only in ODIs).
# Facts: target 351, AUS 9/0 (SEN, AP via Medicine Hat News, Sky Sports, 20 Dec 2026); Adelaide record chase Aus 6-315 v Eng 1902 (cricket.com.au; Wisden: 804 balls); NZ first Test win over Australia since 2011 (Sky Sports; SEN '15 years'); IND 312 target chased in 47.2 overs, 19 Dec (Yahoo/ANI, Deccan Herald, India.com); ODI: bowler max 10 overs, fielding restrictions (ICC ODI playing conditions, Wikipedia ODI / Fielding restrictions).
LINES=[
('q','बाबा! ऑस्ट्रेलिया को तीन सौ इक्यावन चाहिए. आराम से?','Baba! Australia ko 351 chahiye. Aaram se?','c',''),
('claim','एडिलेड में? एक सौ चौबीस साल से नहीं हुआ! रिकॉर्ड सिर्फ तीन सौ पंद्रह.','Adelaide mein? 124 saal se nahi hua! Record sirf 315.','b',''),
('claim','पर कल इंडिया ने तीन सौ बारह, सैंतालीस ओवर में किए!','Par kal India ne 312, 47 over mein kiye!','c',''),
('share','उस दोस्त को भेजो, जो बोले टेस्ट बोरिंग है!','Us dost ko bhejo, jo bole Test boring hai!','c',''),
('record','उन्नीस सौ दो का वो चेज़? आठ सौ चार गेंद, यानी एक सौ चौंतीस ओवर!','1902 ka woh chase? 804 gend, yaani 134 over!','b',''),
('math','कल सिर्फ एक दिन, नब्बे ओवर, तीन सौ बयालीस रन.','Kal sirf ek din, 90 over, 342 run.','b',''),
('why','तो वनडे में आसान क्यों?','Toh ODI mein aasaan kyun?','c',''),
('why','वनडे में बॉलर सिर्फ दस ओवर, फील्ड पे पाबंदी. टेस्ट में कोई लिमिट नहीं!','ODI mein bowler sirf 10 over, field pe paabandi. Test mein koi limit nahi!','b',''),
('end','न्यूज़ीलैंड पंद्रह साल से ऑस्ट्रेलिया से टेस्ट नहीं जीता. कल कौन? ऑस्ट्रेलिया या न्यूज़ीलैंड?','NZ 15 saal se Australia se Test nahi jeeta. Kal kaun? AUS ya NZ?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='excited',action='arms up, sure of the chase',rule='hook by 1.5s, payoff visual (target 351) on frame 0',
      keys=[(None,'c','up','happy',1),(None,'b','idle','neutral',0),('aaram','c','thumb','happy',1)],caps=[('australia','Target *351*'),('aaram','*Aaram* se?')]),
 dict(emotion='smug',action='stop hand; hit-stop on 124',rule='format 3: contradict the belief by 6s; hit-stop',hit='124',
      keys=[(None,'b','stop','smug',1),(None,'c','idle','confused',0),('124','c','blown','shocked',1),('record','b','palm','explaining',1)],caps=[('adelaide','*Adelaide* mein?'),('124','*124 saal* se nahi'),('record','Record: *315*')]),
 dict(emotion='confused',action='holds up phone, protests',rule='plant the question: ODI mein hua, Test mein kyun nahi?',
      keys=[(None,'c','phone','confused',1),(None,'b','idle','smug',0),('47','c','shrug','confused',1)],caps=[('india','India: *312*'),('47','*47 over* mein!')]),
 dict(emotion='cheeky',action='points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','point','happy',1),(None,'b','idle','smug',0),('boring','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('boring','"Test *boring* hai"')]),
 dict(emotion='explaining',action='counts on fingers',rule='one visual: the 1902 record card',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('804','b','count','explaining',1),('134','c','leanin','shocked',1)],caps=[('1902','*1902*: 315'),('804','*804* gend'),('134','*134 over*!')]),
 dict(emotion='explaining',action='points at the board',rule='one visual: tomorrow maths',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','neutral',0),('342','b','palm','explaining',1),('run','c','leanin','confused',1)],caps=[('ek','Ek din, *90 over*'),('342','*342* run')]),
 dict(emotion='confused',action='shrugs',rule='re-hook with the open question',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0)],caps=[('odi','ODI mein *aasaan* kyun?')]),
 dict(emotion='smug',action='counts then points; hit-stop on slip',rule='the answer last: ODI limits vs Test freedom',hit='limit',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('test','b','point','smug',1),('limit','c','blown','shocked',1)],caps=[('odi','Bowler *10 over*'),('field','Field pe *paabandi*'),('test','Test: *koi LIMIT nahi*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','up','happy',1),(None,'b','idle','happy',0),('kal','c','point','happy',1),('aus','b','wave','happy',1)],caps=[('nz','NZ: *15 saal* se?'),('kal','Kal *kaun*?'),('aus','*AUS ya NZ?*')]),
]

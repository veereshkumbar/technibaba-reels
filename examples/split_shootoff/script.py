# Plain split layout (old look, 8 Dec 2026 5 PM): "10 pe lagi, phir bhi MISS?" ISSF World Cup Final, Rome: women's 25m pistol final scores hits (10.2+) on electronic targets; Simranpreet Kaur Brar silver, 35 hits.  c = Chotu, b = Techni Baba.
LINES=[
('q','बाबा! गोली दस के घेरे में लगी, फिर भी मिस?','Baba! Goli 10 ke ghere mein lagi, phir bhi MISS?','c',''),
('claim','हाँ, मिस. शूटिंग फ़ाइनल में दस काफ़ी नहीं.','Haan, MISS. Shooting final mein 10 kaafi nahi.','b',''),
('claim','पच्चीस मीटर पिस्टल फ़ाइनल में हिट चाहिए, दस दशमलव दो, या ऊपर!','25 meter pistol final mein hit chahiye, 10.2, ya upar!','b',''),
('share','उस दोस्त को भेजो, जो बोलता है, दस लगा तो परफ़ेक्ट!','Us dost ko bhejo, jo bolta hai, 10 laga toh perfect!','c',''),
('how','कल रोम में सिमरनप्रीत ने इसी नियम पर सिल्वर जीता. पैंतीस हिट.','Kal Rome mein Simranpreet ne isi niyam par silver jeeta. 35 hit.','b',''),
('how','पर दस और दस दशमलव दो, आँख से कैसे दिखेगा?','Par 10 aur 10.2, aankh se kaise dikhega?','c',''),
('end','आँख नहीं, इलेक्ट्रॉनिक टारगेट. माइक या लेज़र, गोली की जगह नापते हैं.','Aankh nahi, electronic target. Mic ya laser, goli ki jagah naapte hain.','b',''),
('end','दस के घेरे के भी दस हिस्से. दस दशमलव एक, अब भी मिस.','Das ke ghere ke bhi das hisse. 10.1, ab bhi MISS.','b',''),
('end','तो दस दशमलव एक भी मिस! ये नियम, सही या सख़्त?','Toh 10.1 bhi MISS! Ye niyam: SAHI ya SAKHT?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='points at the target, hands on head',rule='hook by 1.5s, payoff visual (shot in the 10 ring marked MISS) on frame 0',
      keys=[(None,'c','point','shocked',1),(None,'b','idle','neutral',0),('ghere','c','count','shocked',1),('miss','c','shrug','confused',1)],caps=[('baba','Goli *10* mein lagi'),('phir','Phir bhi *MISS*?')]),
 dict(emotion='stern',action='stop hand on MISS, then wags a finger',rule='format 3: belief (10 = perfect) contradicted; hit-stop on MISS',hit='miss',
      keys=[(None,'b','stop','angry',1),(None,'c','blown','shocked',1),('shooting','b','explain','smug',1),('kaafi','b','up','sideeye',1),('nahi','c','shrug','confused',1)],caps=[('haan','Haan, *MISS*'),('shooting','Final mein *10* kaafi nahi')]),
 dict(emotion='explaining',action='points up: 10.2 line',rule='claim lands by 6-10s: hit = 10.2 or more; hit-stop on 10.2',hit='102',
      keys=[(None,'b','count','explaining',1),(None,'c','leanin','confused',0),('hit','b','point','explaining',1),('102','c','blown','shocked',1)],caps=[('25','*25m* pistol final'),('hit','HIT = *10.2+*')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('10','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('jo','"10 laga toh *perfect*"')]),
 dict(emotion='proud',action='shows 35 on fingers',rule='one visual: result card Rome, silver, 35 hits',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('simranpreet','b','up','happy',1),('35','c','thumb','happy',1)],caps=[('kal','Kal *Rome* mein'),('silver','*SILVER*, 35 hit')]),
 dict(emotion='curious',action='leans in, squints at the target',rule='plants the how: who can see 10.1 vs 10.2?',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0),('aankh','c','shrug','confused',1)],caps=[('par','10 vs *10.2*'),('aankh','Aankh se *kaise*?')]),
 dict(emotion='explaining',action='draws sound waves to the corners',rule='visual change: target with sensors triangulating the hole',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('electronic','b','point','explaining',1),('mic','b','count','explaining',1),('goli','c','blown','shocked',1)],caps=[('aankh','*Electronic* target'),('mic','Mic ya *laser* naapte')]),
 dict(emotion='calm',action='zooms in with fingers, then crosses arms',rule='close the loop in the last 20%: 10 ring split into 10.0-10.9; 10.1 = miss',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('hisse','b','up','explaining',1),('101','b','cross','smug',1),('miss','c','shrug','shocked',1)],caps=[('das','10.0 se *10.9*'),('101','10.1 = *MISS*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('ye','c','count','happy',1),('sahi','b','wave','happy',1)],caps=[('toh','*10.1* bhi MISS'),('ye','*SAHI ya SAKHT?*')]),
]

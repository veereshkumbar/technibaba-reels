# Plain split layout (old look, 7 Dec 2026 5 PM): "Gukesh 6-4 se peeche. Championship gayi?" World Chess Championship 2026, Geneva, maths of the last 4 games.  c = Chotu, b = Techni Baba.
LINES=[
('q','बाबा! गुकेश छह-चार से पीछे. चैंपियनशिप गई?','Baba! Gukesh 6-4 se peeche. Championship gayi?','c',''),
('claim','नहीं गई. पर बस एक जीत से भी नहीं बचेगी.','Nahi gayi. Par bas ek jeet se bhi nahi bachegi.','b',''),
('claim','चार गेम बाकी. गुकेश को चाहिए, कम से कम दो जीत!','Chaar game baaki. Gukesh ko chahiye, kam se kam do jeet!','b',''),
('share','उस दोस्त को भेजो, जो बोलता है, गुकेश गया!','Us dost ko bhejo, jo bolta hai, Gukesh gaya!','c',''),
('how','नियम: साढ़े सात पॉइंट वाला चैंपियन. सिंदारोव को चाहिए सिर्फ़ डेढ़.','Niyam: saadhe saat point wala champion. Sindarov ko chahiye sirf dedh.','b',''),
('how','और ड्रॉ से काम नहीं चलेगा?','Aur draw se kaam nahi chalega?','c',''),
('how','ड्रॉ में आधा पॉइंट. एक जीत और तीन ड्रॉ, सिर्फ़ ढाई.','Draw mein aadha point. Ek jeet aur teen draw, sirf dhaai.','b',''),
('end','दो जीत, दो ड्रॉ, तो सात-सात. फिर रैपिड टाईब्रेक.','Do jeet, do draw, toh saat-saat. Phir rapid tiebreak.','b',''),
('end','आज गेम ग्यारह, शाम साढ़े सात बजे. टाइटल या टाईब्रेक?','Aaj Game 11, shaam saadhe saat baje. Title ya tiebreak?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='shocked',action='points at the scoreboard, hands on head',rule='hook by 1.5s, payoff visual (6-4, 4 games left) on frame 0',
      keys=[(None,'c','point','shocked',1),(None,'b','idle','neutral',0),('peeche','c','count','shocked',1),('championship','c','shrug','confused',1)],caps=[('baba','Gukesh *6-4* se peeche'),('championship','Championship *gayi*?')]),
 dict(emotion='stern',action='stop hand on NAHI, then wags a finger',rule='format 2: not A (gaya), not B (ek jeet kaafi); hit-stop on NAHI',hit='nahi',
      keys=[(None,'b','stop','angry',1),(None,'c','blown','shocked',1),('par','b','explain','smug',1),('ek','b','up','sideeye',1),('bachegi','c','shrug','confused',1)],caps=[('nahi','*NAHI* gayi'),('par','Par *1 jeet* kaafi nahi')]),
 dict(emotion='explaining',action='counts four, then two fingers',rule='claim C lands by 6-10s: at least 2 wins; hit-stop on DO',hit='do',
      keys=[(None,'b','count','explaining',1),(None,'c','leanin','confused',0),('gukesh','b','point','explaining',1),('do','c','blown','shocked',1)],caps=[('chaar','*4* game baaki'),('gukesh','Kam se kam *2 JEET*')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('gukesh','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('jo','"Gukesh *gaya*"')]),
 dict(emotion='explaining',action='draws the 7.5 line in the air',rule='one visual: race bars to 7.5',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('saadhe','b','up','explaining',1),('sindarov','b','point','explaining',1),('dedh','c','shrug','shocked',1)],caps=[('niyam','*7.5* = champion'),('sindarov','Sindarov ko sirf *1.5*')]),
 dict(emotion='curious',action='leans in, hopeful',rule='short reaction beat, plants the why',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0)],caps=[('aur','Aur *draw* se?')]),
 dict(emotion='calm',action='counts one win, three draws on fingers',rule='visual change: the sum 1 + 0.5 x 3 = 2.5, crossed',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('ek','b','up','explaining',1),('dhaai','b','shrug','sideeye',1),('dhaai','c','shrug','confused',1)],caps=[('draw','Draw = *0.5*'),('ek','1 jeet + 3 draw = *2.5*')]),
 dict(emotion='calm',action='nods, two fingers up',rule='close the loop in the last 20%: 2 wins 2 draws = 7-7 -> tiebreak',
      keys=[(None,'b','thumb','explaining',1),(None,'c','idle','neutral',0),('saat','b','up','explaining',1),('rapid','c','thumb','happy',1)],caps=[('do','2 jeet + 2 draw = *7-7*'),('phir','Phir *TIEBREAK*')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','point','happy',1),(None,'b','idle','happy',0),('shaam','c','count','happy',1),('title','b','wave','happy',1)],caps=[('aaj','Aaj *Game 11*, 7:30 PM'),('title','*TITLE ya TIEBREAK?*')]),
]

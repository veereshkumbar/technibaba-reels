# Plain split layout (old look, 19 Dec 2026 5 PM): "Screen pe 145. Batsman tak bhi 145?" IND v SL 3rd ODI decider, Ahmedabad, 19 Dec 2026. c = Chotu, b = Techni Baba.
# Script format 3 (common belief -> contradict): belief 'screen ki speed = batsman tak ki speed' -> 'sirf haath se chhootte waqt ki'. Question at 6 s: 'toh bat tak kitni bachti hai?' answered at the bounce (150 -> ~85), then the correct version last (Bumrah's early release feels ~6 km/h faster).
# Facts: ESPNcricinfo (Ponsonby, 'Looks fast, feels faster'): speed gun = speed at release; Bumrah's closer release worth ~3.7 mph (~6 km/h) vs the gun reading. Prof Rod Cross, Univ. of Sydney physics: air drag ~12% before the bounce, bounce 30-40% more, 150 km/h -> ~85 km/h at the bat; Canberra Times: bounce scrubs 30-40%.
# Today: India won the toss and bowled, Bumrah 2 wickets in the first innings (CricketAddictor live, 19 Dec 2026).
LINES=[
('q','बाबा! स्क्रीन पे एक सौ पैंतालीस. बैट्समैन तक भी?','Baba! Screen pe 145. Batsman tak bhi?','c',''),
('claim','नहीं! वो तो सिर्फ हाथ से छूटते वक्त की स्पीड है.','Nahi! Woh toh sirf haath se chhootte waqt ki speed hai.','b',''),
('claim','तो बैट तक कितनी बचती है?','Toh bat tak kitni bachti hai?','c',''),
('share','उस दोस्त को भेजो, जो बोले, एक सौ पैंतालीस भी खेल लूंगा!','Us dost ko bhejo, jo bole, 145 bhi khel lunga!','c',''),
('air','फिज़िसिस्ट रॉड क्रॉस: हवा से गेंद करीब बारह परसेंट धीमी.','Physicist Rod Cross: hawa se gend kareeb 12 percent dheemi.','b',''),
('bounce','और टप्पे पे तीस से चालीस परसेंट और. डेढ़ सौ की गेंद, बैट तक करीब पचासी!','Aur tappe pe 30 se 40 percent aur. 150 ki gend, bat tak kareeb 85!','b',''),
('bumrah','तो फिर बुमराह इतना तेज़ क्यों लगता है?','Toh phir Bumrah itna tez kyun lagta hai?','c',''),
('bumrah','हाथ आगे से छूटता है. रिपोर्ट: इससे गेंद करीब छह की एम पी एच तेज़ लगती.','Haath aage se chhootta hai. Report: isse gend kareeb 6 km/h tez lagti.','b',''),
('end','आज फिर बुमराह. आपका दोस्त खेलेगा? खेलेगा या नहीं?','Aaj phir Bumrah. Aapka dost khelega? KHELEGA ya NAHI?','c',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.24,1.06)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.95))}
BEATS=[
 dict(emotion='excited',action='arms up, proud of the number',rule='hook by 1.5s, payoff visual (145 on screen vs bat) on frame 0',
      keys=[(None,'c','up','happy',1),(None,'b','idle','neutral',0),('batsman','c','leanin','confused',1)],caps=[('screen','Screen pe *145*'),('batsman','Batsman tak bhi *145*?')]),
 dict(emotion='smug',action='stop hand; hit-stop on haath',rule='format 3: contradict the belief by 6s; hit-stop',hit='haath',
      keys=[(None,'b','stop','smug',1),(None,'c','idle','confused',0),('haath','c','blown','shocked',1),('speed','b','palm','explaining',1)],caps=[('nahi','*Nahi*'),('haath','Sirf *HAATH* se chhootte waqt')]),
 dict(emotion='confused',action='shrugs',rule='plant the question: how much reaches the bat?',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kitni','c','leanin','confused',1)],caps=[('bat','Bat tak *kitni*?')]),
 dict(emotion='cheeky',action='phone out, points sideways',rule='share ask on screen at 8-12s',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','smug',0),('dost','c','point','happy',1),('khel','c','palm','happy',1)],caps=[('us','Us *dost* ko bhejo...'),('khel','"145 bhi *khel lunga*"')]),
 dict(emotion='explaining',action='explains the air drag',rule='one visual: speed meter dropping in the air',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('hawa','b','point','explaining',1),('dheemi','c','leanin','confused',1)],caps=[('physicist','*Hawa*: -12%'),('dheemi','Gend *dheemi*')]),
 dict(emotion='explaining',action='counts down; hit-stop on 85',rule='answer the question: 150 -> 85',hit='85',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('tappe','b','point','explaining',1),('85','c','blown','shocked',1)],caps=[('aur','*Tappa*: -30 se 40%'),('150','150 -> *85*')]),
 dict(emotion='confused',action='leans in, doubtful',rule='re-hook with the open question',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0),('bumrah','c','shrug','confused',1)],caps=[('bumrah','*Bumrah* itna tez kyun?')]),
 dict(emotion='smug',action='points forward: release point',rule='the correct version last: release point closer',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','neutral',0),('aage','b','palm','explaining',1),('tez','c','thumb','happy',1)],caps=[('haath','Haath *aage* se chhootta'),('report','*+6 km/h* jaisa lagta')]),
 dict(emotion='proud',action='points at the comment box, waves',rule='one ask at the end, loops to the hook',
      keys=[(None,'c','up','happy',1),(None,'b','idle','happy',0),('aapka','c','point','happy',1),('khelega','b','wave','happy',1),('ya','b','thumb','happy',1)],caps=[('aaj','Aaj phir *Bumrah*'),('aapka','Aapka dost *khelega*?'),('ya','*KHELEGA ya NAHI?*')]),
]

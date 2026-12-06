# 6 Dec 2026 (Sun) EPFO update reel, premium split look, Hindi. Requested by Veer in chat.
# Format 3 (common belief -> contradict): "PF ab UPI se nikalega" -> "Abhi nahi, asli badlaav kuch aur hain". Question at 6 s: "To asli badlaav kya hain?"
# Facts (all checked 6 Dec 2026):
#  - UPI/ATM PF withdrawal: NOT live. Angel One + Kotak Neo (24 Nov 2026): testing with banks, formal launch expected by Dec end; 75% limit only reported, not official. Labour minister: testing complete (PTI via Oneindia/HDFC Sky).
#  - Wage ceiling Rs 15,000 -> Rs 25,000: Union Cabinet 16 Sep 2026 (Business Today, AIR News, Moneylife); effective 17 Sep 2026 (EPFO post on X via Pioneer, Business Today); 51 lakh+ more employees.
#  - EPF Scheme 2026 effective 29 Jun 2026: withdrawals collapsed to 3 categories, 25% minimum balance retained (Moneylife, Zee Biz, HDFC Bank, Upstox); Aadhaar, PAN, seeded bank needed (Zee Biz); 12% contribution unchanged.
#  - Auto-settlement up to Rs 5 lakh within 3 days for illness, education, marriage, housing (HDFC Sky citing PTI; 5paisa 10 Jun 2026).
# Gate: no person/company accused; no real photos; UPI claim worded "report ke mutabik".
LINES=[
('hook','सब बोल रहे हैं, पीएफ अब यूपीआई से निकलेगा! सच?','Sab bol rahe hain, PF ab UPI se nikalega! Sach?','c',''),
('hook','अभी नहीं. यूपीआई वाला फ़ीचर लाइव नहीं है, और असली बदलाव कुछ और हैं.','Abhi nahi. UPI wala feature live nahi hai, aur asli badlaav kuch aur hain.','b',''),
('share','ये उस दोस्त को भेजो, जिसकी सैलरी से पीएफ कटता है.','Ye us dost ko bhejo, jiski salary se PF katta hai.','b',''),
('share','तो असली बदलाव क्या हैं?','To asli badlaav kya hain?','c',''),
('s1','पहला: पीएफ की सैलरी लिमिट पंद्रह हज़ार से बढ़कर पच्चीस हज़ार.','Pehla: PF ki salary limit 15 hazaar se badhkar 25 hazaar.','b',''),
('s2','दूसरा: निकालते वक़्त पच्चीस प्रतिशत बैलेंस हमेशा रुका रहेगा.','Doosra: nikalte waqt 25 percent balance hamesha rukega.','b',''),
('s3','तीसरा: कुछ क्लेम पाँच लाख तक, तीन दिन में ऑटो सेटल हो सकते हैं.','Teesra: kuch claim 5 lakh tak, 3 din mein auto-settle ho sakte hain.','b',''),
('end','आज यूएएन में आधार, पैन और बैंक चेक करो. यूपीआई लिंक वाले मैसेज मत खोलना. कमेंट करो पीएफ.','Aaj UAN mein Aadhaar, PAN aur bank check karo. UPI link wale message mat kholna. Comment karo PF.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='excited',action='full-screen, holds up the phone',rule='format 3 hook: the common belief, frame 0',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','neutral',0),('sach','c','shrug','confused',1)],
      caps=[('sab','PF *UPI* se nikalega?'),('sach','*Sach*?')]),
 dict(emotion='calm-firm',action='stop palm, then points',rule='contradiction by ~6 s, hit on ASLI',hit='asli',
      keys=[(None,'b','stop','smug',1),(None,'c','idle','confused',0),('live','b','explain','explaining',1),('asli','b','point','smug',1),('asli','c','leanin','shocked',1)],
      caps=[('abhi','Abhi *nahi*'),('live','UPI feature *live nahi*'),('asli','*Asli* badlaav alag')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named audience',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('salary','b','explain','explaining',1)],
      caps=[('dost','*Dost* ko bhejo'),('salary','*Salary* se PF kat-ta hai')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kya','c','phone','confused',1)],
      caps=[('asli','*Asli* badlaav kya?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='change 1: wage ceiling',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('badhkar','b','count','explaining',1),('badhkar','c','leanin','shocked',0)],
      caps=[('pehla','*Salary limit*'),('badhkar','15k se *25k*')]),
 dict(emotion='explaining',action='explain then stop',rule='change 2: 25% always stays',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('percent','b','count','explaining',1),('hamesha','b','stop','smug',1),('hamesha','c','shrug','confused',0)],
      caps=[('doosra','*Withdrawal* rule'),('percent','*25%* balance'),('hamesha','Hamesha *rukega*')]),
 dict(emotion='explaining',action='point then thumb',rule='change 3: 3-day auto settlement',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','neutral',0),('lakh','b','explain','explaining',1),('auto','c','thumb','happy',1)],
      caps=[('teesra','*Claim* speed'),('lakh','*5 lakh* tak'),('din','*3 din* mein')]),
 dict(emotion='decisive',action='stop, then waves',rule='answer = do-now check + link warning; hit on MAT; one ask PF',hit='mat',
      keys=[(None,'b','stop','smug',1),(None,'c','idle','shocked',0),('aadhaar','b','count','explaining',1),('bank','c','thumb','happy',0),('upi','b','point','sideeye',1),('mat','b','stop','smug',1),('mat','c','shrug','shocked',1),('comment','b','wave','happy',1)],
      caps=[('aaj','Aaj *UAN* check'),('aadhaar','*Aadhaar* PAN bank'),('upi','UPI link wale *message*'),('mat','*Mat* kholo'),('comment','Comment karo *PF*')]),
]

# 9 AM tutorial, 18 Dec 2026 (Fri): "Papa: mere naam pe toh ek hi SIM hai" -> official Sanchar Saathi page: 2,40,12,182 connections disconnected after people marked "This is not my number" -> check: sancharsaathi.gov.in > Citizen Centric Services > Know Mobile Connections In Your Name > number + OTP > list > "This is not my number" / "Not required" > Report.
# Format 3 (common belief 'ek hi SIM hai' -> contradicted by 2.4 crore 'not my number' disconnections). Question at 6 s: "Mere naam pe bhi? Check kaise karein?"
# Facts: sancharsaathi.gov.in (fetched 18 Dec 2026: menu names, 9-connection cap, 6 in J&K/Assam/NE, 'This is not my number'/'Not required'/'Report', 2,40,12,182 disconnected under Not My Number); Gizbot 7 Dec 2026 (website + app steps, Not My Number / Not Required, ticket ID); Digit 9 Nov 2026 (steps, complaint number, 1930); Digit 21 Aug 2026 (9 / 6 cap, stricter checks).
LINES=[
('hook','बाबा! पापा बोले, मेरे नाम पे तो एक ही सिम है.','Baba! Papa bole, mere naam pe toh ek hi SIM hai.','c',''),
('hook','पक्का? दो करोड़ चालीस लाख नंबर बंद हुए, जिन पे लोगों ने बोला, ये मेरा नहीं.','Pakka? 2.4 crore number band hue, jin pe logon ne bola: ye mera nahi.','b',''),
('share','उन पापा को भेजो, जिनका आधार हर दुकान पे गया है.','Un Papa ko bhejo, jinka Aadhaar har dukaan pe gaya hai.','b',''),
('share','तो चेक कैसे करें?','Toh check kaise karein?','c',''),
('s1','पहला: संचार साथी डॉट जी ओ वी डॉट इन खोलो. नो मोबाइल कनेक्शन्स इन योर नेम.','Pehla: sancharsaathi.gov.in kholo. Know Mobile Connections in Your Name.','b',''),
('s2','दूसरा: अपना नंबर और ओ टी पी. आपके नाम के सारे नंबर दिखेंगे.','Doosra: apna number aur OTP. Aapke naam ke saare number dikhenge.','b',''),
('why','तीसरा: जो आपका नहीं, उस पे नॉट माय नंबर, फिर रिपोर्ट. पुराना बेकार नंबर, नॉट रिक्वायर्ड.','Teesra: jo aapka nahi, us pe Not my number, phir Report. Purana bekaar number, Not required.','b',''),
('end','पापा का भी करो, उनके फ़ोन पे ओ टी पी. पूरी गाइड चाहिए, कमेंट करो गाइड.','Papa ka bhi karo, unke phone pe OTP. Poori guide chahiye, comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panic',action='full-screen, shrugs with the phone',rule='format 3 hook: the family belief, frame 0',
      keys=[(None,'c','phone','confused',1),(None,'b','idle','neutral',0),('sim','c','shrug','confused',1)],
      caps=[('baba','Papa ka *daava*'),('mere','*Mere* naam pe'),('ek','Ek hi *SIM*')]),
 dict(emotion='calm-firm',action='stop palm, then points; hit on CRORE',rule='contradiction with a real number by ~6 s',hit='crore',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('crore','b','point','smug',1),('crore','c','blown','shocked',1),('bola','b','count','explaining',1)],
      caps=[('pakka','*Pakka?*'),('crore','2.4 *crore* band'),('jin','Logon ne *bola*'),('ye','"Ye *mera* nahi"')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('aadhaar','b','explain','explaining',1),('dukaan','c','leanin','shocked',1)],
      caps=[('un','*Papa* ko bhejo'),('aadhaar','*Aadhaar* har dukaan pe')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('karein','c','phone','confused',1)],
      caps=[('toh','*Check* kaise karein?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: official site, the menu item',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('kholo','c','leanin','neutral',1),('know','b','count','explaining',1),('your','c','thumb','happy',1)],
      caps=[('pehla','*Sanchar Saathi*'),('kholo','sancharsaathi.*gov.in*'),('know','*Know* Mobile Connections')]),
 dict(emotion='explaining',action='explain then lean in',rule='step 2: number + OTP, the list',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('otp','b','count','explaining',1),('number','c','leanin','neutral',1),('saare','c','blown','shocked',1)],
      caps=[('doosra','Number aur *OTP*'),('aapke','*Saare* number')]),
 dict(emotion='serious',action='palm, then stop; hit on REPORT',rule='step 3: Not my number > Report; Not required for old ones',hit='report',
      keys=[(None,'b','palm','explaining',1),(None,'c','idle','confused',0),('report','b','stop','smug',1),('report','c','thumb','happy',1),('purana','b','count','explaining',1)],
      caps=[('teesra','Aapka *nahi*?'),('not','Not my *number*'),('report','*Report*'),('purana','Purana? Not *required*')]),
 dict(emotion='decisive',action='point, then waves',rule='family check; one ask GUIDE',
      keys=[(None,'b','explain','explaining',1),(None,'c','leanin','neutral',1),('comment','b','wave','happy',1),('comment','c','thumb','happy',1)],
      caps=[('papa','*Papa* ka bhi'),('unke','Unke phone pe *OTP*'),('comment','Comment karo *GUIDE*')]),
]

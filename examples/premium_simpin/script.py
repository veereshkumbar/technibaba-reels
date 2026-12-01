# 9 AM tutorial, 1 Dec 2026: "Phone lock tha, phir bhi OTP chor ke paas?" Turn on the SIM PIN lock. Premium look, Hindi.
# Format 3 (common belief "phone lock hai toh safe" -> contradicted: chor SIM nikaal ke doosre phone mein daalta hai, OTP usko).
# Question at 6 s: "SIM ko lock kaise karun, aur PIN kahan se laun?"
# Facts: Android Authority 27 Feb 2026: thief can move the SIM to another phone to get 2FA codes even without unlocking the phone; SIM PIN prevents it.
#  Airtel blog (mod. 22 May 2026): once locked, the SIM needs the PIN in any other phone; Android path Settings > Security > SIM card lock > Lock SIM card;
#  default PIN is on the SIM packaging; 3 wrong tries block the SIM. Apple Support 118228 (19 Nov 2026): Settings > Mobile Data > SIM PIN; don't guess;
#  ask the provider for the PUK. EE device guides (Samsung S25 A15: Security and privacy > More security settings > SIM card security > Lock SIM card;
#  Pixel: Security > Advanced settings > SIM card lock; 3 wrong = PUK). Vi blog: PUK on the SIM holder or via 199. Jio PUK: Techlomedia (Jio selfcare / 1800 889 9999).
#  Trend: Deccan Chronicle 27 Aug 2026, Hyderabad police: gangs steal phones and use OTPs on the still-active SIM to reset UPI PINs.
# Gate 3: no named person/company accused; only a phone setting.
LINES=[
('hook','बाबा! पापा का फ़ोन चोरी हुआ. लॉक था, फिर भी ओटीपी चोर के पास?','Baba! Papa ka phone chori hua. Lock tha, phir bhi OTP chor ke paas?','c',''),
('hook','सब सोचते हैं, फ़ोन लॉक है तो सेफ़. पर चोर सिम निकाल के, दूसरे फ़ोन में डाल देता है.','Sab sochte hain, phone lock hai toh safe. Par chor SIM nikaal ke, doosre phone mein daal deta hai.','b',''),
('share','पापा को भेजो, जिनका बैंक ओटीपी इसी सिम पे आता है.','Papa ko bhejo, jinka bank OTP isi SIM pe aata hai.','b',''),
('share','तो सिम को लॉक कैसे करें?','Toh SIM ko lock kaise karein?','c',''),
('s1','पहला: पिन, सिम के कार्ड होल्डर पे है. अंदाज़ा मत लगाओ, तीन गलत, ब्लॉक.','Pehla: PIN, SIM ke card holder pe hai. Andaaza mat lagao, teen galat, block.','b',''),
('s2','दूसरा: सेटिंग्स में सर्च, सिम कार्ड लॉक. आईफ़ोन: मोबाइल डेटा, सिम पिन.','Doosra: Settings mein search, SIM card lock. iPhone: Mobile Data, SIM PIN.','b',''),
('s3','तीसरा: लॉक ऑन करो, और अपना नया पिन रखो. अब सिम, दूसरे फ़ोन में बेकार.','Teesra: Lock on karo, aur apna naya PIN rakho. Ab SIM, doosre phone mein bekaar.','b',''),
('end','फ़ोन लॉक काफ़ी नहीं, सिम भी लॉक करो. कमेंट करो गाइड.','Phone lock kaafi nahi, SIM bhi lock karo. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panic',action='full-screen, holds up the phone',rule='hook: locked phone stolen, OTP still with the thief, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('otp','c','blown','shocked',1)],
      caps=[('chori','Phone *chori*'),('otp','Phir bhi *OTP*?')]),
 dict(emotion='calm-firm',action='counts, then points',rule='format 3: common belief then contradiction by ~6 s, hit on SIM',hit='sim',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','confused',0),('par','b','explain','explaining',1),('sim','b','point','smug',1),('doosre','b','palm','explaining',1)],
      caps=[('sab','Lock = *safe*?'),('sim','Chor *SIM* nikaale'),('doosre','*Doosre* phone mein')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('otp','b','explain','explaining',1)],
      caps=[('papa','*Papa* ko bhejo'),('otp','Bank *OTP* isi SIM pe')]),
 dict(emotion='confused',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kaise','c','phone','confused',1)],
      caps=[('toh','SIM lock *kaise*?')]),
 dict(emotion='explaining',action='phone gesture, then stop',rule='step 1: where the default PIN is, warning',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('andaaza','b','stop','angry',1),('block','c','blown','shocked',1)],
      caps=[('pehla','*Card holder* pe PIN'),('andaaza','*Andaaza* mat lagao'),('teen','3 galat = *block*')]),
 dict(emotion='explaining',action='points at the menu',rule='step 2: exact menu paths',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('search','b','point','explaining',1),('iphone','b','palm','explaining',1)],
      caps=[('doosra','*SIM card lock*'),('iphone','iPhone: *SIM PIN*')]),
 dict(emotion='decisive',action='counts, then thumbs up',rule='step 3: turn on + new PIN, hit on BEKAAR',hit='bekaar',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('naya','b','explain','explaining',1),('bekaar','b','thumb','smug',1),('bekaar','c','blown','happy',1)],
      caps=[('teesra','Lock *ON*'),('naya','*Naya* PIN'),('bekaar','SIM ab *bekaar*')]),
 dict(emotion='happy',action='waves',rule='payoff + one ask: GUIDE, loops back to the hook',
      keys=[(None,'b','thumb','happy',1),(None,'c','thumb','happy',0),('comment','b','wave','happy',1),('guide','c','thumb','happy',1)],
      caps=[('phone','SIM bhi *lock*'),('comment','Comment karo *GUIDE*')]),
]

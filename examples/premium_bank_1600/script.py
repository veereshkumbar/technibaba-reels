# 9 AM tutorial, 21 Dec 2026 (Mon): "Papa: bank ka hi call tha, screen pe BANK likha tha" -> caller name / ID can be faked; banks' service and transaction calls now come from 1600-series numbers (TRAI: commercial banks from 1 Jan 2026, insurers 15 Feb 2026), promotional calls 140 -> check: call history, a "bank" call from a 10-digit mobile number = do not trust > 1600 shown? still never share OTP/PIN, caller ID can be spoofed (+1 600 overseas look-alike) > hang up, dial the number on the back of the card yourself > money gone: 1930 within the first hour.
# Format 3 (common belief 'screen pe bank likha = bank ka call' -> contradicted). Question at 6 s: "Toh asli call pehchaanun kaise?"
# Facts: Business Standard 19 Nov 2025 (TRAI directs BFSI to 1600 for service/transactional calls, commercial banks 1 Jan 2026); Upstox 8 Jan 2026 (IRDAI: insurers 1600 only after 15 Feb 2026); HDFC Bank blog (1600 service, 140 promotional, other numbers treat as suspicious); RBL Bank 7 Oct 2026 (a 1600 number on screen does not mean genuine, caller ID spoofing, +1 600 VoIP look-alikes, call back on the number on the card, never share OTP/PIN, golden hour, 1930); Exotel (1600 numbers only for regulated entities and government, 10 digits).
LINES=[
('hook','बाबा! पापा बोले, बैंक का कॉल था. स्क्रीन पे बैंक लिखा था.','Baba! Papa bole, bank ka call tha. Screen pe BANK likha tha.','c',''),
('hook','पक्का? नाम कोई भी लिख सकता है. असली बैंक कॉल, सोलह सौ से आता है.','Pakka? Naam koi bhi likh sakta hai. Asli bank call, 1600 se aata hai.','b',''),
('share','पापा को भेजो, जो बैंक के नाम पे सब बता देते.','Papa ko bhejo, jo bank ke naam pe sab bata dete.','b',''),
('share','तो असली कॉल पहचानूं कैसे?','Toh asli call pehchaanun kaise?','c',''),
('s1','पहला: कॉल हिस्ट्री खोलो. बैंक का कॉल, दस अंक के मोबाइल से? भरोसा मत करो.','Pehla: call history kholo. Bank ka call, 10 digit mobile se? Bharosa mat karo.','b',''),
('s2','दूसरा: सोलह सौ दिखा? फिर भी ओ टी पी मत दो. नंबर भी नकली हो सकता.','Doosra: 1600 dikha? Phir bhi OTP mat do. Number bhi nakli ho sakta.','b',''),
('s3','तीसरा: फ़ोन काटो. कार्ड के पीछे वाला नंबर खुद लगाओ. आपका लगाया कॉल नकली नहीं होता.','Teesra: phone kaato. Card ke peeche wala number khud lagao. Aapka lagaya call nakli nahi hota.','b',''),
('end','पैसे गए? पहले घंटे में उन्नीस तीस. गाइड के लिए, कमेंट करो गाइड.','Paise gaye? Pehle ghante mein 1930. Guide ke liye comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='trusting',action='full-screen, holds up the phone',rule='format 3 hook: the family belief in quotes, frame 0',
      keys=[(None,'c','phone','happy',1),(None,'b','idle','neutral',0),('screen','c','thumb','smug',1)],
      caps=[('baba','Papa ka *daava*'),('bank','*Bank* ka call tha'),('screen','Screen pe *BANK*')]),
 dict(emotion='calm-firm',action='stop palm, then points; hit on 1600',rule='belief broken + the claim by ~6 s',hit='1600',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('naam','b','palm','smug',1),('1600','b','point','explaining',1),('1600','c','blown','shocked',1)],
      caps=[('pakka','*Pakka*?'),('naam','Naam *koi bhi*'),('bank','Asli call: *1600*')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('bank','b','explain','explaining',1),('sab','c','leanin','neutral',1)],
      caps=[('papa','*Papa* ko bhejo'),('bank','Jo *sab bata* dete')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('pehchaanun','c','phone','confused',1)],
      caps=[('toh','*Asli* kaise pehchaanein?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: call history, 10-digit mobile = no trust',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('10','b','count','explaining',1),('bharosa','c','leanin','shocked',1)],
      caps=[('pehla','*Call history*'),('10','*10 digit* mobile?'),('bharosa','*Bharosa* mat karo')]),
 dict(emotion='serious',action='palm, then stop',rule='step 2: even 1600, never OTP/PIN; spoofing',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('otp','b','stop','explaining',1),('nakli','c','blown','shocked',1)],
      caps=[('doosra','*1600* dikha?'),('otp','*OTP* mat do'),('nakli','Number bhi *nakli*')]),
 dict(emotion='decisive',action='stop, then points; hit on KHUD',rule='step 3: hang up and call back yourself (answers the 6 s question)',hit='khud',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('khud','b','point','smug',1),('khud','c','thumb','happy',1),('aapka','b','count','explaining',1)],
      caps=[('teesra','Phone *kaato*'),('card','Card ke *peeche* wala'),('khud','*Khud* lagao'),('aapka','Aapka call *asli*')]),
 dict(emotion='decisive',action='count, then waves',rule='1930 + one ask GUIDE',
      keys=[(None,'b','count','explaining',1),(None,'c','leanin','neutral',1),('comment','b','wave','happy',1),('comment','c','thumb','happy',1)],
      caps=[('paise','Paise *gaye*?'),('1930','Pehla ghanta: *1930*'),('comment','Comment karo *GUIDE*')]),
]

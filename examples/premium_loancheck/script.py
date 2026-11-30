# 9 AM tutorial, 30 Nov 2026: "Loan in Papa's name?" Check the free credit report for loans you never took (PAN misuse). Premium look, Hindi.
# Format 3 (common belief "loan nahi liya toh naam pe loan nahi ho sakta" -> contradicted: PAN ki copy se koi aur le sakta hai).
# Question at 6 s: "Mere naam pe koi loan hai ya nahi, pata kaise chalega, aur mila toh kya karun?"
# Facts: RBI (2016): one free full credit report per calendar year from each credit bureau (CIBIL, Experian, Equifax, CRIF)
#  (Business Standard 2 Sep 2016; Bajaj Finserv Markets, updated 27 Nov 2026; Credsir, 17 Sep 2026).
#  CIBIL free report: cibil.com free score & report, sign up with PAN, mobile OTP, identity questions (HonestMoney May 2026; Freed Sep 2026; Credsir).
#  Report "Accounts" section lists all loans and cards; "Enquiries" lists lender checks (Credsir; HonestMoney).
#  Unknown loan: raise a dispute on the bureau site, contact the lender, RBI: resolve within 30 days, Rs 100/day after
#  (RBI directions 26 Oct 2023, in force 26 Apr 2024; Credsir; Bajaj). PAN/Aadhaar misuse for loans: SMFG India Credit, BankBazaar, Outlook Money.
#  Identity-theft complaint: cybercrime.gov.in (national portal).
# Gate 3: no named company/person accused; no investment or legal advice, only a check + where to report.
LINES=[
('hook','बाबा! पापा ने कभी लोन नहीं लिया, फिर ई एम आई का कॉल?','Baba! Papa ne kabhi loan nahi liya, phir EMI ka call?','c',''),
('hook','सब सोचते हैं, लोन नहीं लिया, तो नाम पे नहीं. पर पैन की कॉपी से, कोई और ले सकता है.','Sab sochte hain, loan nahi liya, toh naam pe nahi. Par PAN ki copy se, koi aur le sakta hai.','b',''),
('share','पापा को भेजो, जिन्होंने हर दुकान पे पैन की फ़ोटोकॉपी दी है.','Papa ko bhejo, jinhone har dukaan pe PAN ki photocopy di hai.','b',''),
('share','पर पता कैसे चलेगा?','Par pata kaise chalega?','c',''),
('s1','पहला: सिबिल की साइट पे फ़्री रिपोर्ट. पैन डालो, ओटीपी, बस.','Pehla: CIBIL ki site pe free report. PAN daalo, OTP, bas.','b',''),
('s2','दूसरा: अकाउंट्स में हर लोन और कार्ड देखो. एक भी अनजान? वही ख़तरा.','Doosra: Accounts mein har loan aur card dekho. Ek bhi anjaan? Wahi khatra.','b',''),
('s3','तीसरा: सिबिल पे डिस्प्यूट, बैंक को लिखो, साइबरक्राइम पे रिपोर्ट.','Teesra: CIBIL pe dispute, bank ko likho, cybercrime pe report.','b',''),
('end','लोन नहीं लिया? फिर भी चेक करो. कमेंट करो गाइड.','Loan nahi liya? Phir bhi check karo. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panic',action='full-screen, holds up the phone',rule='hook: EMI call for a loan never taken, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('emi','c','blown','shocked',1)],
      caps=[('baba','*Papa* ne loan nahi liya'),('emi','Phir *EMI* call?')]),
 dict(emotion='calm-firm',action='counts, then points',rule='format 3: common belief then contradiction by ~6 s, hit on COPY',hit='copy',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','confused',0),('par','b','explain','explaining',1),('copy','b','point','smug',1),('koi','b','palm','explaining',1)],
      caps=[('sab','Loan nahi = *safe*?'),('copy','*PAN* ki copy se'),('koi','Loan *kisi aur* ka')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('photocopy','b','explain','explaining',1)],
      caps=[('papa','*Papa* ko bhejo'),('photocopy','Har dukaan pe *photocopy*')]),
 dict(emotion='confused',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kaise','c','phone','confused',1)],
      caps=[('par','Pata *kaise* chalega?')]),
 dict(emotion='explaining',action='phone gesture',rule='step 1: free report path',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('pan','b','point','explaining',1),('bas','b','thumb','smug',1)],
      caps=[('pehla','*Free* report'),('pan','*PAN* + OTP')]),
 dict(emotion='alarmed',action='points at the report',rule='step 2: find the unknown loan, hit on ANJAAN',hit='anjaan',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('har','b','point','explaining',1),('anjaan','b','stop','angry',1),('anjaan','c','blown','shocked',1)],
      caps=[('doosra','*Accounts* dekho'),('anjaan','Ek bhi *anjaan*?')]),
 dict(emotion='decisive',action='counts',rule='step 3: dispute, bank, report',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('bank','b','explain','explaining',1),('cybercrime','b','point','angry',1)],
      caps=[('teesra','*Dispute* karo'),('bank','*Bank* ko likho'),('cybercrime','*Cybercrime* report')]),
 dict(emotion='happy',action='waves',rule='payoff + one ask: GUIDE, loops back to the hook',
      keys=[(None,'b','thumb','happy',1),(None,'c','thumb','happy',0),('comment','b','wave','happy',1),('guide','c','thumb','happy',1)],
      caps=[('loan','Phir bhi *check*'),('comment','Comment karo *GUIDE*')]),
]

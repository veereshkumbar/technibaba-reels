# 9 AM tutorial, 8 Dec 2026 (Tue): "Phone chori ho gaya, par Gmail abhi bhi usi mein logged in" -> Google Account > Your devices > Sign out. Premium look, Hindi.
# Format 5 (won't work, unless): naya phone + naya SIM kaafi nahi -> jab tak purane phone ko Google se sign out nahi karoge. Question at 6 s: "Sign out kahan se karun?"
# Skip-rate rule not active (median last 10 = 35.5% < 45%); hook page one idea anyway.
# Facts: Google Account Help 3067630 'See devices with account access': Google Account > Security (& sign-in) > Your devices > Manage all devices > device > Sign out;
#  sign out of devices lost / no longer yours; same name can be several sessions, sign out of all; a reset device can still appear.
#  PCWorld (23 Jan 2026): Google app > profile > Manage your Google Account > Security tab > Your devices > Manage all devices > device > Sign out.
#  Notebookcheck (7 Sep 2026): a sold phone can stay in the account device list; India TV: log out of Google before selling. Android entry: Settings > Google > Manage your Google Account.
# Gate 3: no named person/company accused; device names on screen are labelled EXAMPLE.
LINES=[
('hook','बाबा! फ़ोन तो चोरी हो गया. पर मेरा जीमेल, फ़ोटोज़, अब भी उसी में लॉग्ड इन!','Baba! Phone toh chori ho gaya. Par mera Gmail, Photos, abhi bhi usi mein logged in!','c',''),
('hook','नया फ़ोन, नया सिम, काफ़ी नहीं. जब तक पुराने फ़ोन को गूगल से साइन आउट नहीं करोगे.','Naya phone, naya SIM, kaafi nahi. Jab tak purane phone ko Google se sign out nahi karoge.','b',''),
('share','उस दोस्त को भेजो, जिसका फ़ोन कभी चोरी हुआ था.','Us dost ko bhejo, jiska phone kabhi chori hua tha.','b',''),
('share','साइन आउट कहाँ से करूँ?','Sign out kahan se karun?','c',''),
('s1','पहला: सेटिंग्स, गूगल, मैनेज योर गूगल अकाउंट.','Pehla: Settings, Google, Manage your Google Account.','b',''),
('s2','दूसरा: सिक्योरिटी टैब, फिर योर डिवाइसेज़, मैनेज ऑल डिवाइसेज़.','Doosra: Security tab, phir Your devices, Manage all devices.','b',''),
('s3','तीसरा: चोरी, खोया या एक्सचेंज वाला फ़ोन चुनो. साइन आउट दबाओ.','Teesra: chori, khoya ya exchange wala phone chuno. Sign out dabao.','b',''),
('end','अब चोर फ़ोन खोल भी ले, तो आपका गूगल अकाउंट उसमें नहीं खुलेगा. कमेंट करो गाइड.','Ab chor phone khol bhi le, toh aapka Google account usme nahi khulega. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panicked',action='full-screen, holds up the phone',rule='format 5 hook: the symptom first, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('logged','c','blown','shocked',1)],
      caps=[('phone','Phone *chori* ho gaya'),('par','Gmail abhi bhi *logged in*')]),
 dict(emotion='calm-firm',action='stop palm, then points',rule='claim by ~6 s: new phone + SIM not enough, unless sign out; hit on SIGN',hit='sign',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('kaafi','b','explain','explaining',1),('sign','b','point','smug',1),('sign','c','leanin','shocked',1)],
      caps=[('naya','Naya phone, *naya SIM*'),('kaafi','*Kaafi nahi*'),('jab','Google se *sign out*')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('jiska','b','explain','explaining',1),('chori','c','blown','shocked',1)],
      caps=[('us','Us *dost* ko bhejo'),('jiska','Jiska phone *chori* hua')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kahan','c','phone','confused',1)],
      caps=[('sign','Sign out *kahan* se?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: exact path',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('google','b','count','explaining',1),('manage','c','leanin','neutral',0)],
      caps=[('pehla','*Settings*'),('google','*Google*'),('manage','Manage your *Google Account*')]),
 dict(emotion='explaining',action='explain then count',rule='step 2: Security > Your devices > Manage all devices',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('your','b','count','explaining',1),('manage','c','thumb','happy',0)],
      caps=[('doosra','*Security* tab'),('your','*Your devices*'),('manage','*Manage all* devices')]),
 dict(emotion='explaining',action='point then thumb',rule='step 3: pick the old phone, Sign out',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','neutral',0),('exchange','b','explain','explaining',1),('sign','c','thumb','happy',1)],
      caps=[('teesra','Chori, khoya, *exchange*'),('sign','*Sign out* dabao')]),
 dict(emotion='decisive',action='stop, then waves',rule='answer: account no longer opens on the old phone; hit on NAHI; one ask GUIDE; loops to "logged in"',hit='nahi',
      keys=[(None,'b','stop','smug',1),(None,'c','idle','shocked',0),('nahi','b','thumb','smug',1),('nahi','c','thumb','happy',1),('comment','b','wave','happy',1)],
      caps=[('ab','Chor phone *khol* bhi le'),('toh','Account *nahi khulega*'),('comment','Comment karo *GUIDE*')]),
]

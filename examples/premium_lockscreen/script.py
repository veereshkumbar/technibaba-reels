# 9 AM tutorial, 16 Dec 2026 (Wed): snatched phone -> thief turns on Airplane mode from the LOCK SCREEN -> phone offline, tracking hard.
# Fix: block network/quick controls on the lock screen.
#  Samsung: Settings > Lock screen and AOD > Secure lock settings > Lock network and security ON (older One UI: Security and privacy > Secure lock settings; or search "Lock network").
#  iPhone: Settings > Face ID & Passcode > Allow access when locked > Control Centre OFF.
#  Redmi/Xiaomi: Settings > Notifications & Control center > Items shown on the Lock screen after swiping down > Control center OFF.
# Format 5 (won't work, unless). Question at 6 s: "Kaunsi setting?"
# Facts: Gadget Review 17 Aug 2026 (thief swipes down on lock screen, kills connectivity, phone vanishes from Find My Device; Samsung path);
#  Samsung Community (Lock network and security: needs unlock to turn off network / power off; path); Tom's Guide (iPhone path, Airplane mode can stop Find My);
#  Techbone (Xiaomi path). Story of Papa = EXAMPLE label on screen.
LINES=[
('hook','बाबा! पापा का फ़ोन छिना. बोले, फ़ाइंड माय डिवाइस है, मिल जाएगा!','Baba! Papa ka phone chhina. Bole, Find My Device hai, mil jayega!','c',''),
('hook','मुश्किल. चोर लॉक स्क्रीन से एयरप्लेन मोड दबा देता है. फ़ोन ऑफ़लाइन.','Mushkil. Chor lock screen se Airplane mode daba deta hai. Phone offline.','b',''),
('share','बचेगा, जब एक सेटिंग ऑन हो. उस दोस्त को भेजो जो बोले, ट्रैकिंग ऑन है.','Bachega, jab ek setting ON ho. Us dost ko bhejo jo bole, tracking ON hai.','b',''),
('share','कौन सी सेटिंग?','Kaunsi setting?','c',''),
('s1','सैमसंग: सेटिंग्स में सर्च, लॉक नेटवर्क एंड सिक्योरिटी. ऑन.','Samsung: Settings mein search, Lock network and security. ON.','b',''),
('s2','आईफ़ोन: फ़ेस आईडी एंड पासकोड, नीचे कंट्रोल सेंटर ऑफ़.','iPhone: Face ID and Passcode, neeche Control Centre OFF.','b',''),
('s3','रेडमी: नोटिफ़िकेशन्स एंड कंट्रोल सेंटर में, लॉक स्क्रीन वाला ऑफ़.','Redmi: Notifications and Control center mein, lock screen wala OFF.','b',''),
('test','टेस्ट: फ़ोन लॉक, नीचे स्वाइप. एयरप्लेन नहीं चला? ट्रैकिंग ज़िंदा.','Test: phone lock, neeche swipe. Airplane nahi chala? Tracking zinda.','b',''),
('end','पापा का फ़ोन भी. कमेंट करो गाइड.','Papa ka phone bhi. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panic',action='full-screen, holds up the phone',rule='format 5 hook: quoted family belief, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('find','c','thumb','happy',1),('mil','c','shrug','confused',1)],
      caps=[('papa','Papa ka phone *chhina*'),('find','*Find My Device* hai'),('mil','Mil *jayega*!')]),
 dict(emotion='calm-firm',action='stop palm, then points; hit on OFFLINE',rule='the "won\'t work" lands by ~6 s',hit='offline',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('chor','b','count','explaining',1),('offline','b','point','smug',1),('offline','c','blown','shocked',1)],
      caps=[('mushkil','*Mushkil* hai'),('chor','Lock screen se *Airplane*'),('phone','Phone *offline*')]),
 dict(emotion='warm',action='counts one, then points out of frame',rule='"unless" + share ask at 8-12 s, one named person',
      keys=[(None,'b','count','explaining',1),(None,'c','leanin','neutral',0),('us','b','point','happy',1),('tracking','c','blown','shocked',1)],
      caps=[('bachega','*Ek* setting ON ho'),('us','Us *dost* ko bhejo'),('tracking','"Tracking *ON* hai"')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0)],
      caps=[('kaunsi','*Kaunsi* setting?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1 Samsung: search "Lock network"',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('search','b','count','explaining',1),('on','b','thumb','happy',1),('on','c','leanin','neutral',0)],
      caps=[('samsung','*Samsung*'),('search','Search: *Lock network*'),('on','*ON*')]),
 dict(emotion='explaining',action='explain',rule='step 2 iPhone: Face ID & Passcode > Control Centre OFF',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('neeche','b','count','explaining',1),('off','c','thumb','happy',1)],
      caps=[('iphone','*iPhone*'),('face','*Face ID* and Passcode'),('neeche','Control Centre *OFF*')]),
 dict(emotion='explaining',action='palm',rule='step 3 Redmi: Notifications & Control center > lock screen > OFF',
      keys=[(None,'b','palm','explaining',1),(None,'c','idle','neutral',0),('lock','b','count','explaining',1)],
      caps=[('redmi','*Redmi*'),('notifications','*Notifications* and Control'),('lock','Lock screen wala *OFF*')]),
 dict(emotion='decisive',action='phone, then thumbs; hit on ZINDA',rule='the moment it works = the ending of format 5',hit='zinda',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('airplane','c','leanin','confused',1),('zinda','b','thumb','happy',1),('zinda','c','thumb','happy',1)],
      caps=[('test','*Test* karo'),('phone','Lock, *swipe*'),('airplane','Airplane *nahi chala*?'),('tracking','Tracking *zinda*')]),
 dict(emotion='warm',action='point, then waves',rule='one ask: GUIDE',
      keys=[(None,'b','point','smug',1),(None,'c','idle','neutral',0),('comment','b','wave','happy',1),('comment','c','thumb','happy',1)],
      caps=[('papa','*Papa* ka phone bhi'),('comment','Comment karo *GUIDE*')]),
]

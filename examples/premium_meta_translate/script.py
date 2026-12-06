# 9 AM tutorial slot, Sun 6 Dec 2026 = Creator Guide: Meta AI voice translation for Instagram Reels (Hindi reel -> Tamil/Telugu/Bengali..., in your own voice).
# Format 5 (won't work, unless): "Sirf subtitle kaafi nahi" -> "Reel Tamil tabhi bolegi, jab Meta AI translation on ho". Question at 6 s: "Ye toggle milega kahan, aur meri awaaz Tamil kaise bolegi?"
# Skip-rate rule not active (median last 10 = 39%).
# Facts: Instagram creators blog 'Expanding translations to more languages' (updated 16 Jan 2026): toggle "Translate voices with Meta AI" before publishing ("More options" if not on the first
#  screen); translation settings link -> lip sync + target languages; option to preview and approve; notification when ready -> publish or discard, original reel unchanged; Bengali, Tamil,
#  Telugu, Marathi, Kannada rolling out besides English, Spanish, Hindi, Portuguese; availability may vary; views by language in insights.
#  Meta newsroom 9 Oct 2025 (Hindi + English): Instagram = public accounts in countries with Meta AI, free; keeps your voice and tone; optional lip sync.
#  Meta newsroom 28 Nov 2025, updated 16 Jan 2026: rolling out to everyone in India. Digit (Oct 2025): label 'Translated with Meta AI'; viewers: 3 dots > Audio and language > Do not translate.
#  Fonearena 16 Jan 2026: 5 new Indian languages, Instagram + Facebook Reels.
# Gate 3: platform feature only, no named accusations, no money/follower promises. Honesty: we do not use this ourselves; reel says what Meta's own pages say.
LINES=[
('hook','बाबा! मेरी हिंदी रील, चेन्नई वाला दोस्त समझता ही नहीं!','Baba! Meri Hindi reel, Chennai wala dost samajhta hi nahi!','c',''),
('hook','सिर्फ़ सबटाइटल काफ़ी नहीं. रील तमिल तभी बोलेगी, जब मेटा ए आई ट्रांसलेशन ऑन हो. आपकी ही आवाज़ में.','Sirf subtitle kaafi nahi. Reel Tamil tabhi bolegi, jab Meta AI translation on ho. Aapki hi awaaz mein.','b',''),
('share','उस दोस्त को भेजो, जो सिर्फ़ हिंदी में रील बनाता है.','Us dost ko bhejo, jo sirf Hindi mein reel banata hai.','b',''),
('share','ये मिलेगा कहाँ?','Ye milega kahan?','c',''),
('s1','पहला: अकाउंट पब्लिक हो. रील अपलोड करो, और शेयर से पहले रुको.','Pehla: account public ho. Reel upload karo, aur share se pehle ruko.','b',''),
('s2','दूसरा: ट्रांसलेट वॉइसेज़ विद मेटा ए आई, ऑन. ना दिखे, तो मोर ऑप्शन्स.','Doosra: Translate voices with Meta AI, on. Na dikhe, toh More options.','b',''),
('s3','तीसरा: भाषा चुनो, तमिल, तेलुगु, बांग्ला. लिप सिंक भी ऑन.','Teesra: bhasha chuno, Tamil, Telugu, Bangla. Lip sync bhi on.','b',''),
('end','रेडी होते ही नोटिफ़िकेशन. सुनके पब्लिश करो, गलत लगे तो डिस्कार्ड. कमेंट करो गाइड.','Ready hote hi notification. Sunke publish karo, galat lage toh discard. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='frustrated',action='full-screen, holds up the phone',rule='format 5 hook: the pain first, frame 0 shows the payoff (Hindi reel -> Tamil)',
      keys=[(None,'c','phone','angry',1),(None,'b','idle','neutral',0),('samajhta','c','shrug','confused',1)],
      caps=[('baba','Meri *Hindi* reel'),('chennai','Chennai wala *samjhe nahi*')]),
 dict(emotion='calm, then smug',action='stop palm, then points; hit on AWAAZ',rule='claim by ~6 s: won\'t work unless Meta AI translation; hit on AWAAZ',hit='awaaz',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('tamil','b','explain','explaining',1),('meta','b','point','smug',1),('awaaz','c','leanin','shocked',1)],
      caps=[('sirf','Sirf *subtitle* kaafi nahi'),('tamil','Reel *Tamil* bolegi'),('meta','*Meta AI* translation on'),('aapki','Aapki hi *awaaz*')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('sirf','b','explain','explaining',1)],
      caps=[('us','Us *dost* ko bhejo'),('sirf','Sirf *Hindi* reel wala')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kahan','c','phone','confused',1)],
      caps=[('ye','Milega *kahan*?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: public account, stop on the share screen',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('reel','b','count','explaining',1),('share','c','leanin','neutral',0)],
      caps=[('pehla','Account *public*'),('reel','Reel *upload*'),('share','Share se *pehle* ruko')]),
 dict(emotion='explaining',action='explain then thumb',rule='step 2: exact toggle name + fallback',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('on','b','thumb','smug',1),('na','b','count','explaining',1),('more','c','phone','neutral',0)],
      caps=[('doosra','*Translate voices*'),('on','Meta AI *ON*'),('na','Na dikhe? *More options*')]),
 dict(emotion='explaining',action='count then thumb',rule='step 3: languages + lip sync',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('tamil','c','leanin','happy',0),('lip','b','thumb','happy',1),('lip','c','thumb','happy',1)],
      caps=[('teesra','*Bhasha* chuno'),('tamil','Tamil, Telugu, *Bangla*'),('lip','*Lip sync* on')]),
 dict(emotion='decisive',action='stop, then waves',rule='answer (preview then publish or discard), hit on PUBLISH; one ask GUIDE',hit='publish',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('publish','b','thumb','smug',1),('galat','b','stop','sideeye',1),('comment','b','wave','happy',1),('comment','c','thumb','happy',1)],
      caps=[('ready','*Notification* aayega'),('sunke','Sunke *publish*'),('galat','Galat? *Discard*'),('comment','Comment karo *GUIDE*')]),
]

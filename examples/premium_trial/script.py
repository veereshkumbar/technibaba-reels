# 11:00 Sunday Creator Guide 29 Nov 2026: Instagram Trial Reels (test a new style on non-followers first). Format 5 (won't work, unless).
# Facts: Instagram creators blog + Meta newsroom (10 Dec 2024, modified Jun 2025): trial reels are shown to non-followers first; not in followers' Feed/Reels tab
# or on your grid unless you Share to everyone; before sharing tap the toggle to turn on "Trial"; ~24 hours later see views/likes/comments/shares;
# option to auto-share with followers if it performs well based on views in the first 72 hours. Eligibility: professional accounts; follower threshold
# reported differently (Betanews Jul 2025: 1,000; Superprofile Oct 2026: 200 for professional; Plumefy Nov 2026: no published threshold) -> say "sabko abhi nahi".
LINES=[
('q','बाबा! नया स्टाइल ट्राई किया, फॉलोअर्स ने स्किप कर दिया!','Baba! Naya style try kiya, followers ne skip kar diya!','c',''),
('claim','फॉलोअर्स पे एक्सपेरिमेंट मत करो. ट्रायल रील, पहले सिर्फ़ नए लोगों को जाती है.','Followers pe experiment mat karo. Trial reel, pehle sirf naye logon ko jaati hai.','b',''),
('share','उस दोस्त को भेजो, जो रील डालके डिलीट कर देता है.','Us dost ko bhejo, jo reel daalke delete kar deta hai.','b',''),
('where','पर ये मिलेगा कहाँ?','Par ye milega kahan?','c',''),
('where','प्रोफेशनल अकाउंट चाहिए. रील बनाओ, और शेयर से पहले, ट्रायल ऑन करो.','Professional account chahiye. Reel banao, aur share se pehle, Trial on karo.','b',''),
('auto','ट्रायल सेटिंग्स में ऑटो शेयर भी ऑन करो. अच्छी चली, तो बहत्तर घंटे में फॉलोअर्स तक.','Trial settings mein auto share bhi on karo. Achhi chali, toh 72 ghante mein followers tak.','b',''),
('result','चौबीस घंटे बाद व्यूज़ देखो. पसंद आई, तो शेयर टू एवरीवन.','24 ghante baad views dekho. Pasand aayi, toh Share to everyone.','b',''),
('end','ट्रायल का ऑप्शन दिखा? हाँ या ना? कमेंट करो गाइड, पूरा रास्ता डी एम में.','Trial ka option dikha? HAAN ya NA? Comment karo GUIDE, poora rasta DM mein.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='upset',action='full-screen, palms up',rule='hook: the pain every small creator has',
      keys=[(None,'c','shrug','angry',1),(None,'b','idle','neutral',0),('skip','c','leanin','shocked',1)],caps=[('baba','Naya *style* try kiya'),('followers','Followers ne *skip*')]),
 dict(emotion='calm, then smug',action='stop gesture, then leans in, hit on TRIAL',rule='format 5 claim by ~6 s: won\'t work unless trial',hit='trial',
      keys=[(None,'b','stop','neutral',1),(None,'c','idle','confused',0),('trial','b','point','smug',1),('naye','c','blown','shocked',1)],
      caps=[('followers','*Experiment* mat karo'),('trial','*Trial* reel'),('naye','Pehle *naye* log')]),
 dict(emotion='warm',action='points out of frame',rule='mid-video share ask, named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('delete','c','wave','happy',1)],caps=[('us','Us *dost* ko bhejo'),('delete','Jo *delete* kar deta')]),
 dict(emotion='curious',action='leans in',rule='the stay: where is it',
      keys=[(None,'c','leanin','confused',1),(None,'b','idle','smug',0)],caps=[('milega','*Kahan* milega?')]),
 dict(emotion='explaining',action='counts, then phone',rule='step 1 and 2: account + toggle',
      keys=[(None,'b','count','explaining',1),(None,'c','idle','neutral',0),('reel','b','explain','explaining',1),('trial','c','phone','neutral',1),('on','b','thumb','happy',1)],
      caps=[('professional','*Professional* account'),('reel','Reel *banao*'),('trial','*Trial* on karo')]),
 dict(emotion='explaining',action='explains, listener thumbs',rule='step 3: auto share setting',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('achhi','b','palm','happy',1),('followers','c','thumb','happy',1)],
      caps=[('trial','*Auto share* on'),('achhi','*Achhi* chali?'),('72','*72 ghante* mein')]),
 dict(emotion='proud',action='point, hit on EVERYONE',rule='step 4 closes the loop: results then share to everyone',hit='everyone',
      keys=[(None,'b','point','explaining',1),(None,'c','idle','neutral',0),('pasand','b','palm','smug',1),('everyone','c','blown','happy',1)],
      caps=[('24','*24 ghante* baad'),('pasand','*Pasand* aayi?'),('share','Share to *everyone*')]),
 dict(emotion='happy',action='waves, asks',rule='one ask, loops to the hook',
      keys=[(None,'b','explain','happy',1),(None,'c','idle','happy',0),('comment','b','wave','happy',1),('poora','c','thumb','happy',1)],caps=[('trial','Option *dikha*?'),('comment','Comment karo *GUIDE*'),('poora','Guide *DM* mein')]),
]

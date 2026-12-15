# 9 AM tutorial, 15 Dec 2026 (Tue): "Sponsored" fake shopping ad -> Chrome Safe Browsing Enhanced protection.
# Chrome (Android) > three dots (More) > Settings > Privacy and security > Safe Browsing > Enhanced protection. Rule: offer seen in an ad -> open the official app/site yourself; money gone -> 1930.
# Format 3 (common belief 'Google pe sabse upar = asli' -> 'woh Sponsored ad tha, site nakli'). Question at 6 s: "Toh bachein kaise?"
# Facts: Maharashtra Cyber 'Search Engine Fraud' advisory (Free Press Journal, 8 Dec 2026: fake Sponsored ads, up to 50% off latest phones, cloned shopping sites, 1930);
#  Maharashtra Cyber four-frauds advisory (FPJ, 13 Dec 2026: online shopping fraud); Help Net Security (Android path); Google Chrome Help 9890866 (Enhanced = known and potential new dangers);
#  Google blog 11 Feb 2025 (Enhanced users 2x as safe from phishing vs Standard).
# Gate 3: the Papa story is labelled EXAMPLE; no company accused.
LINES=[
('hook','बाबा! पापा ने गूगल पे फ़ोन आधे दाम में देखा. सबसे ऊपर था, कार्ड डाल दिया!','Baba! Papa ne Google pe phone aadhe daam mein dekha. Sabse upar tha, card daal diya!','c',''),
('hook','सबसे ऊपर, तो असली? नहीं. वो स्पॉन्सर्ड ऐड था, और साइट नकली.','Sabse upar, toh asli? Nahi. Woh Sponsored ad tha, aur site nakli.','b',''),
('share','उन पापा को भेजो, जो सबसे ऊपर वाली साइट से ख़रीद लेते हैं.','Un Papa ko bhejo, jo sabse upar wali site se kharid lete hain.','b',''),
('share','तो बचें कैसे?','Toh bachein kaise?','c',''),
('s1','पहला: क्रोम में तीन डॉट, सेटिंग्स, फिर प्राइवेसी एंड सिक्योरिटी.','Pehla: Chrome mein teen dot, Settings, phir Privacy and security.','b',''),
('s2','दूसरा: सेफ़ ब्राउज़िंग में एनहैंस्ड प्रोटेक्शन ऑन. ख़तरनाक साइट पे वॉर्निंग मिलेगी.','Doosra: Safe Browsing mein Enhanced protection ON. Khatarnak site pe warning milegi.','b',''),
('why','और तीसरा: ऑफ़र दिखे, तो ऐड पे नहीं. ऐप या साइट ख़ुद खोलो.','Aur teesra: offer dikhe, toh ad pe nahi. App ya site khud kholo.','b',''),
('end','पैसे कटे, तो उन्नीस तीस. कमेंट करो गाइड.','Paise kate, toh 1930. Comment karo GUIDE.','b',''),
]
VOICES={'c':('eleven:pHG3exaXQt8bmTWbaVOs',1.0,1.0,('kokoro:hm_psi',1.2,1.03)),'b':('eleven:QO2wwSVI9F7DwU5uUXDX',1.0,1.0,('kokoro:hm_omega',1.2,0.9))}
BEATS=[
 dict(emotion='panic',action='full-screen, holds up the phone',rule='format 3 hook: the quoted family moment, frame 0',
      keys=[(None,'c','phone','shocked',1),(None,'b','idle','neutral',0),('card','c','blown','shocked',1)],
      caps=[('papa','Google pe *aadhe* daam'),('sabse','*Sabse* upar tha'),('card','*Card* daal diya')]),
 dict(emotion='calm-firm',action='stop palm, then points; hit on NAKLI',rule='belief broken by ~6 s',hit='nakli',
      keys=[(None,'b','stop','explaining',1),(None,'c','idle','confused',0),('nahi','b','count','explaining',1),('nakli','b','point','smug',1),('nakli','c','leanin','shocked',1)],
      caps=[('sabse','Upar = *asli*?'),('nahi','*Nahi*'),('woh','*Sponsored* ad tha'),('nakli','Site *nakli*')]),
 dict(emotion='warm',action='points out of frame',rule='share ask in the middle, one named person',
      keys=[(None,'b','point','happy',1),(None,'c','thumb','happy',0),('jo','b','explain','explaining',1),('kharid','c','blown','shocked',1)],
      caps=[('un','*Papa* ko bhejo'),('jo','Jo *upar* wali site se')]),
 dict(emotion='curious',action='shrug',rule='the planted question, in the viewer words',
      keys=[(None,'c','shrug','confused',1),(None,'b','idle','smug',0),('kaise','c','phone','confused',1)],
      caps=[('toh','*Bachein* kaise?')]),
 dict(emotion='explaining',action='phone gesture, counts',rule='step 1: Chrome > three dots > Settings > Privacy and security',
      keys=[(None,'b','phone','explaining',1),(None,'c','idle','neutral',0),('settings','b','count','explaining',1),('privacy','c','leanin','neutral',0)],
      caps=[('pehla','*Chrome*, teen dot'),('settings','*Settings*'),('privacy','*Privacy* and security')]),
 dict(emotion='explaining',action='explain then thumbs up',rule='step 2: Safe Browsing > Enhanced protection',
      keys=[(None,'b','explain','explaining',1),(None,'c','idle','neutral',0),('enhanced','b','count','explaining',1),('warning','b','thumb','happy',1),('warning','c','thumb','happy',1)],
      caps=[('doosra','*Safe* Browsing'),('enhanced','*Enhanced* ON'),('khatarnak','Pehle *warning*')]),
 dict(emotion='serious',action='palm, then stop; hit on KHUD',rule='the rule: never buy through the ad, open the app yourself',hit='khud',
      keys=[(None,'b','palm','explaining',1),(None,'c','idle','confused',0),('ad','b','stop','smug',1),('khud','b','point','smug',1),('khud','c','blown','shocked',1)],
      caps=[('aur','*Offer* dikhe?'),('ad','*Ad* pe nahi'),('app','App *khud* kholo')]),
 dict(emotion='decisive',action='point, then waves',rule='1930; one ask GUIDE',
      keys=[(None,'b','point','smug',1),(None,'c','idle','neutral',0),('paise','c','leanin','neutral',1),('comment','b','wave','happy',1),('comment','c','thumb','happy',1)],
      caps=[('paise','Paise kate? *1930*'),('comment','Comment karo *GUIDE*')]),
]

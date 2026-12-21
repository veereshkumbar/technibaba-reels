# Paper-collage news style (default from 21 Dec 2026)
Veer's instruction: stop the old split/clay looks; all TechniBaba reels use this style (reference: reel DhK8spBoSz9).
- Hinglish single narrator, news-explainer: hook, source/date tag, explanation cards, numbers, CTA scale + COMMENT KARO.
- Terracotta, navy-dot and cream-grid backgrounds; torn-paper cards, tape, yellow label plates (Anton), white-outlined stickers, blueprint panels, big outlined Poppins captions with a yellow keyword.
- No real logos, photos or people: original vector icons, brand names as text only. No emojis.
- Pipeline: pipeline/paper/ (script -> voice_gen.py -> build.py -> mixaudio.py -> hyperframes render). Render in 26 s segments (--start/--end) and concat; a single long render dies when the call ends. Use hyperframes snapshot for previews (plain Playwright screenshots hang).
- Post only when Veer says "post".

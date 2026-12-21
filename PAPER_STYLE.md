# Paper-collage news explainer: THE format for every scheduled reel (from 21 Dec 2026)
Veer's instruction (21 Dec 2026): the old premium split, chat, clay and steps formats had poor views and no followers. EVERY reel (9 AM and 5 PM slots, all lanes) is now a paper-collage news explainer in this style. Reference reel: instagram.com/reel/DhK8spBoSz9. First reel in this style: GPT-6.3 Astra (IG 18119763386051463), see example_astra.
Old formats (SPLIT_FORMAT, PREMIUM_STYLE, CHAT_FORMAT, STEPS_FORMAT, CLAY, DOC, NEWS_FORMAT, DIRECTOR_FORMAT) are RETIRED: do not build them, even as fallback. Fallback = simplify the paper reel, never switch format.

## Structure (news explainer, one Hinglish narrator, 55-80 s before the 1.3x speed-up = 42-62 s final)
1. HOOK (line 1-2): the biggest claim in 8-12 words, a sticker + big label card on screen at frame 0. Date chip + brand name as text.
2. SOURCE CARD: red tag "<SOURCE> KA POST - <DATE>" + a highlighted quote strip (paraphrase, attribute).
3. 3-5 EXPLAINER BEATS, one idea each (3 voice lines max per beat), numbers shown big (price tags, bars, clock, calendar, chips). Show, do not list.
4. REACTION / "why you care" beat tied to a real person ("tumhare kaam/phone/paise pe kya asar").
5. CTA: balance scale with two options (A vs B) + "COMMENT KARO" button. Last voice line = the comment question.
Voice: ElevenLabs Viraj (pHG3exaXQt8bmTWbaVOs, eleven_flash_v2_5, language hi), Devanagari text for TTS, Roman Hinglish captions in 2-4 word chunks separated by `|`, `*keyword*` highlighted yellow. Veer wants it FAST: final video is sped up 1.3x (render.sh join).
Lanes stay (9 AM = a "run this check now" safety/useful-tech story, 5 PM = today's biggest tech/sports-through-tech story) but they are told as a NEWS EXPLAINER: what happened, the numbers, what it means for you. Prefer topics with a number, a date and a named source; sources must be verified (>=2) and attributed on screen.

## Look (all in pipeline/paper/lib.html, do not redesign)
Backgrounds: terracotta TERRABG, navy NAVYBG (dots), cream GRIDBG (grid). Torn-paper cards `paper()`, tape `tape()`, yellow label plates `plate()` (Anton), white-outlined stickers (class sticker), blueprint panels, price tags, clock, bars, balance scale, check chips, star bursts, icons in ICON{}. Colors: terracotta #c6563e, navy #1d2a5e, cream #efe9db, yellow #f6c933, blue #2d5db0, red #d8392b, green #2fa66a, ink #161616. Captions: Poppins 900 white, dark stroke, yellow keyword, y~1545-1735.
Rules: no emojis; no real logos, photos, footage or lookalikes (use generic vector icons and text-only brand names); no real people; one idea per scene; keep every element inside x 40-1040 and y 120-1530 (captions own 1545+); 10-12 elements max per scene; each scene animates in with pop()/slide() on the voice line it illustrates (use L(i)/LD(i) for line start/duration).
Scene bg changes every beat (rotate TERRABG, NAVYBG, GRIDBG; never the same twice in a row).

## Build (pipeline/paper/), per reel in WORKDIR (e.g. /tmp/reel-YYYYMMDD-HHMM)
0. Once per session: `mkdir -p /tmp/fonts && cd /tmp/fonts && npm i @fontsource/poppins @fontsource/anton @fontsource/caveat-brush gsap && pip install --break-system-packages soundfile`. Chrome: /usr/bin/google-chrome. Needs ELEVENLABS_API_KEY (else use Kokoro via engine/voice.py and write vo/lNN.mp3 + vo/lNN.json with an even character_start_times_seconds list).
1. Write `WORKDIR/script.py`: `LINES=[(scene_name, devanagari_voice_text, 'caption|chunks with *kw*'), ...]`, 14-18 lines (copy example_astra/script.py shape). Write `WORKDIR/scenes.js` (copy example_astra/scenes.js, replace scenes; keep the helpers' use: scene(bg,t0,t1,first), paper, plate, tape, pop, slide, mk, ICON, D.push(fn) for per-frame animation).
2. `python3 pipeline/paper/voice_gen.py WORKDIR` (prints chars used, never the key).
3. `python3 pipeline/paper/build.py WORKDIR`; `python3 pipeline/paper/mixaudio.py WORKDIR` (voice + SFX from the scene's pop/slide calls + ducked bed, -14 LUFS).
4. LOOK at it: `bash pipeline/paper/snapshot.sh WORKDIR 2,8,15,25,35,45,55,<end-0.3>` then read WORKDIR/snaps/contact-sheet*.jpg. Fix overlaps, clipped text, empty areas, then rebuild.
5. Render (each command in its OWN Bash call, foreground, a 26 s segment takes ~4 min): `bash pipeline/paper/render.sh WORKDIR seg 0`, `seg 1`, ... and `last N` for the final partial segment (N = floor(DUR/26)), then `bash pipeline/paper/render.sh WORKDIR join 1.3` -> WORKDIR/final.mp4. NEVER run a render in the background or as one long call: it is killed when the shell call ends. Plain Playwright screenshots of the page hang; only use snapshot.sh.
6. Check: ffprobe duration 40-65 s, 1080x1920, loudness about -14 LUFS (`ffmpeg -i final.mp4 -af ebur128 -f null -`), 6 sampled frames of final.mp4 on a contact sheet with no cut-off text or overlaps.

## Post (auto-post gates in RUNBOOK.md still apply; gate 1 = the checks above instead of pipeline/check.py)
Caption: hook line, 2 short lines with the key numbers, the comment question, "Source: <name>, <date>", 6-8 hashtags (#technibaba #technews #aihindi ...), no emojis. First comment = one-word question. thumb_offset about 2500 ms. Share_to_feed true. gh-pages name `YYYYMMDD-paper-<slug>.mp4`. YouTube is still manual: send the MP4 + title + description to Veer. Log in posted.md with "PAPER".
After 48 h compare views, 3-second skip rate, shares and follows against the last 10 old-format reels (Windsor) and write the verdict in research/topic_bank.md.

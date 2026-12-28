# 3D beat-cut reel (from 23 Dec 2026)
Veer asked for this after the reference reel instagram.com/p/DhQM-uLO9dP. First one: "Ye video kisi ne edit nahi ki" (Opus 5.6). Code: `engine/blender3d/`.
**Needs Veer's Mac**: awake, Blender open with the MCP add-on, Voicebox open. The cloud has no GPU, so a cloud-only scheduled run cannot make this; it makes the paper reel (PAPER_STYLE.md).

## What makes it work
- 30-36 s, 1080x1920, 30 fps, 120 BPM. 7-8 shots of 3-6 s. Each shot is its own colour world (marigold, indigo, near-black, teal and terracotta, red, black, cream, green). Never the same background twice in a row.
- One object is the hero of each shot, and something physical happens on the beat: slam, ripple, build, explode, bowl over.
- The Baba coin is in every shot except where it would crowd the frame. It is the thread, not a logo in the corner.
- One desi surprise in the middle (the cutting chai). Not chai every time: pick an object that belongs to the topic (pressure cooker, auto meter, cricket stumps, tiffin, SIM card).
- Giant 3D words ARE the caption when the voice says the same words. Only other lines get 2D word captions, one or two keywords in yellow.
- The hook starts moving on frame 0 and the claim is readable by 1.5 s. The last shot is a two-button question that viewers answer in comments.
- **Do not repeat this storyboard.** Each reel gets a new set of shots written for its topic. Reuse the helpers, not the scenes.

## Film-level version (23 Dec 2026, UPI reel): use this as the bar
Veer asked for a catchier hook, more energy, and Hollywood-level effects and camera moves. Code: `engine/blender3d/example_upi/`. Reuse the helpers, not the scenes.
- **Hook** = a claim that sounds wrong but is true ("tumhara UPI ka paisa hilta hi nahi"), with action already happening on frame 0 and a freeze by 0.5 s.
- **Camera**: every shot has one real move: bullet-time orbit, drone dive, spiral pull-out with roll, warp chase, whip pan, macro to wide, planet pull-back. Build it with `path()` keys, `shk()` on hits, roll, and a lens that goes from about 20 to 36 mm.
- **Look**: `env()` gives reflections, `slam()` flies letters in from behind the camera, `shock()` rings, sparks, motion blur 0.6.
- **Finish** (`comp.py`, driven by `plan.json`): warp blur on `cuts`, colour fringing on `ca` hits, lens flares, bloom. Captions carry their own `y`.
- **Sound**: braam and impact on 5-6 big hits, music held back during the bullet time, a riser into big cuts.
- Facts need a source line on screen for numbers. About 990 frames took 40 minutes.

## Topics that suit it
Things you can see being built, broken or compared: a new AI model or phone, how something works inside (UPI payment, DRS, 5G, chip), big number stories, X vs Y. For news, verify facts with 2 sources and say only what they say. Text-heavy step guides stay in paper style.

## Rules
No emojis. No real logos, people, photos or copies of someone else's design; brand names as text. Do not present a 3D scene as filmed footage. Claims about how the reel was made must be true for that reel.
Voice (retired 23 Dec, do not use): "TechniBaba Energy", natural pitch, tempo 1.1. He rejected the pitched-down version (23 Dec). He also preferred plain full screen over the phone-in-hand version (`phone_variant/`): use that only if he asks.

## Build
Work in `/tmp/r3d-<slug>` in the cloud and `/Users/veer/Video_Editing/technibaba_3d/<YYYYMMDD-slug>/` (= W) on the Mac.
0. Cloud: `pip install --break-system-packages bpy soundfile scipy cairocffi opencv-python-headless`. Copy `engine/blender3d/*.{py,ttf,json}` into the workdir. Read `example_opus/shots.py` for how the helpers are used.
1. **Script**: 7-8 lines, Devanagari for the voice, Roman for captions. Short lines with full stops give clean pauses to cut on.
2. **Voice first**: commit the files to W, then through the Blender MCP: `W='...'; exec(open(W+'/mac_run.py').read()); result=voice({...})`, later `voice_collect()`. Do this before rendering, both use the GPU. Stage `vo.zip`, find the speech segments by loudness, drop junk after the last word, regenerate bad takes with a new seed. `/transcribe` helps but is unreliable while the GPU is busy.
3. **Shots**: write `shots.py` (functions s1..sN, same command line at the bottom as the example) and `tim.json` (length D and cue times taken from the voice). Everything is a function of time through `anim()` and `bake()`. Check geometry in the cloud: `python3 shots.py -- s1 check`.
4. **Stills**: `stills({'s1':'0,20,60',...})`, stage `stills.zip`, look at a contact sheet. Fix cropped words (about 7.5 units fit across at lens 38 and distance 15), washed-out colours, visible floor edges, empty openings. Two rounds is normal.
5. **Full render**: `full(['s1','s2',...])`, about 1.5-2.2 s a frame, 25-35 min in total. Poll `status()`. A shot that shows other shots' frames renders last with stills in `frames/`. Tell Veer to keep the Mac awake. Every file sent to the Mac: compare its md5 there.
6. **Sound**: adapt `example_opus/mixit.py`: voice cues, one sound per hit, music from `music.py` (own code, no licence). Writes `mix.wav` (-14 LUFS) and `plan.json`.
7. **Finish**: `comp.py still 1,5,9,...` and look, then `comp.py`. Re-encode for posting: `ffmpeg -i final.mp4 -vf hqdn3d=1.5:1.5:2:2 -c:v libx264 -crf 20 -maxrate 16M -bufsize 24M -pix_fmt yuv420p -c:a copy -movflags +faststart reel.mp4` (about 25 MB; the grain makes the raw file over 200 MB).
8. Check: 1080x1920, frame count, loudness, no cut-off words. Send the MP4 to Veer. Nobody here can hear it, so ask him to listen.

## Post (only when Veer says post)
RUNBOOK section 7, gh-pages name `YYYYMMDD-3d-<slug>.mp4`, thumb_offset on the frame where the claim is fully on screen, first comment = the question. YouTube through the built-in browser; wait for "Checks complete" before Publish. Log in posted.md with "3D".
After 48 h compare views, 3-second skip rate, shares and follows with the paper reels from the same days and write the verdict in research/topic_bank.md. Until then, traction is a guess.

## Update, 23 Dec 2026 (Veer): creator-curiosity reels, new voice
These lines win over anything older in this file.
- **Direction for chat-requested 3D reels**: target people who want to become creators. Show film-level 3D, build curiosity ("ye kaise bana?"), reveal that Claude wrote the code, then ask for a follow plus one comment word (SEEKHNA HAI). No knowledge explainers unless Veer asks. Same day: the 5 PM scheduled reel is paused, and the 9 AM one now covers "learn to create with Claude" in the paper style.
- **Voice**: Voicebox profile "TechniBaba Old Voice" (a0253269-e042-409e-b0ea-09627fecb0d0), tempo 1.03, no pitch change. Voice at least 11 dB above music plus effects in every line. Mix settings: `example_seekhna/mixit.py`.
- **Hook**: open with a question or a dare in the first second, never "Ruko".
- **Hero**: our own robot, orange gamcha and juda, swings on a glowing cable. `Hero` class in `example_seekhna/kit.py`. Never Spider-Man or a lookalike.
- **Kit in `example_seekhna/`**: `city()` with procedural windows and haze, `Hero` (IK limbs, simulated scarf), `beam()` cable, `remap()` slow motion, `wireall()` solid-to-wireframe sweep, `camtext()` letters fixed to the camera, `sim.py` (Bullet rigid bodies baked to sim.npz: run it before shots.py), `codeimg.py` (code panel lines).
- Text needs small bevel (.02 or less) and dark sides, or the letters fill in and become unreadable.
- **Publishing (Veer, 24 Dec 2026)**: publish live on Instagram and YouTube at the chosen time. Do not use YouTube's Schedule option. Upload a few minutes before, then press Publish.

## Update, 24 Dec 2026 (evening): one show, three reels a week
- The 9 AM and 5 PM automatic reels are both paused. Reels are now made from chat and posted only when Veer says "post".
- Show: a 9-year developer hands his work to AI, builds in public, and shows what breaks. Kinds: Sach (true story), Tum bolo main banaunga (viewer request), Dev life comedy. Sunday, Tuesday, Thursday, 5 PM IST, published live.
- Voice: keep "TechniBaba Old Voice" for now; no real-voice recording yet.
- Never mention Veer's employer, work code or colleagues in any video, caption or comment.
- True timeline: account opened 3 Sep 2023 with a logo post; regular posting from May 2026. Do not say "posting for more than a year".
- One story runs through every reel (Veer, 24 Dec evening): "zero se live". A developer brings his apps out one by one with viewers as testers. The cricket game is the main chapter, not the whole show; other apps join as chapters. Every reel has the "LIVE APPS: n" counter in the first second (it moves only when an app is really live), one obstacle, one ask. Never list several projects in one reel.
- Use only real bugs and real numbers; mark a recreated bug as recreated. No real teams, players or leagues. Never ask for email addresses in comments: testers join by link. The baby vision app is a simulation, never a medical tool.
- DSA: all 11 long videos are private on YouTube since 24 Dec. One 35-second 3D pilot on 17 Jan decides whether the series returns.
- Episode 1 code: `example_ep1_journey/` (podium, card avalanche, train of 40, curtain, phone day 1 vs day 3, cricket ground with the game's real players). `cric.py` turns the private game repo's Cricketer.fbx into cric.blend; never commit that model, its textures or cric.blend to this public repo. PIL resizing an RGBA mask wipes its colours: resize the channels one by one.
- Playable page for viewers: https://veereshkumbar.github.io/technibaba-reels/play/chai-catcher/ (gh-pages `play/`; never prune it).
- Voice check, every reel: copy `mac_run.py` from this repo, never from an older Mac folder, and after generating read `/history/<id>` and confirm the profile is "TechniBaba Old Voice". Episode 1 first went out to Veer in the retired voice because of an old copy.

## Update, 24 Dec 2026, 19:10 (Veer): real places, not plain backdrops
- Every shot happens in a recognisable everyday place: leaving home, local train, office building and lift, garden, terrace at night, a room with a desk and a Mac, chai stall, parking. No plain colour studio, stage or empty floor. At most one abstract moment per reel, and only as a punchline.
- Fill each place with lived-in objects (chappals at the door, water bottle, tangled charger, drying clothes, society notice board, tiffin). Real scale, contact shadows, daylight or lamp light that has a visible source. No real brands; "Mac" is a generic laptop without a logo.
- Build places once and reuse them as sets: home room, train, office, terrace, society gate. It is still 3D animation and is never presented as filmed footage.
- Metadata: at most 5 hashtags on Instagram, specific ones, in the caption (5 is a platform limit since Dec 2025). First caption line = hook with words people search. YouTube title = hook first, under about 60 characters before "| TechniBaba". Check current trends the same day; never add a trend that does not fit the story.
- For each reel also export a version without music (voice and effects only), so Veer can add a trending track in the phone app.

## Update, 28 Dec 2026 (Veer): the premium layer is standard
Reference: instagram.com/p/DhX-znZB-Yv (11 words that make a 3D scene look real). Never write "make it realistic"; ask for these by name. Code: `engine/blender3d/premium.py`, call `premium(...)` once after a shot is built.
1 textures, 2 roughness map, 3 normal map, 4 ambient occlusion, 5 key light, 6 subsurface scattering, 7 emission and bloom, 8 planar reflection, 9 volumetric light, 10 depth of field, 11 filmic tone mapping (AgX).
- Tested on episode 3's chai stall: `premium(focus, key=(from,to,8.5,'#ffbe78',.010), bricks=(...), road='rdm', softs={...}, mirror=((0,-6,.02),14,9), fill=.22, amb=.42, expo=.75, fog=.0035, clean=(...))`.
- Haze must stay thin (.003-.005 outdoors). At .012 it greyed every colour. No grime on cloth, bedding, the robot or product boxes: list them in `clean`.
- It does not rescue flat lighting: the bedroom hardly improved. Give every shot one clear key light plus a lamp that can be seen (bulbs, tube light, phone glow), with the other lights at about a quarter.
- Depth of field: keep the hero and any text being read sharp. Never blur a word the viewer needs. Hang nothing in front of a sign.
- Cost: 8.5 s a frame against 2 to 2.6 s. A 25 s reel is about 1 h 45 min of rendering. Render stills first and start full renders early. Drop the mirror and haze on shots that don't show a floor or a light beam.
- Look at the first second at phone size: colours must still be bright. Realism never outranks a readable hook.
- Episode 4 (`example_ep4_newborn/`) is the first full reel on this layer: nursery set with real sun through the window (the sky panel must have visible_shadow off), our own clay baby, `aim()` for the head, elbow targets for arms, and `eye()` in comp.py for what a newborn sees. Baby's-eye shots are rendered sharp once and blurred in the finish, so two clips made five shots. Skipped on purpose: wet reflections. 800 frames took about 85 minutes.
- `base.py` has `fixgear()`: import had put the jersey texture on all gear, so pads showed the number upside down up to episode 3. Always load players through base.py.

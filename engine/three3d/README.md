# three.js + Rapier in the cloud (tested 24 Dec 2026)

3D reels without the Mac. `npm i`, `npx esbuild main.js --bundle --minify --outfile=b.js`, then `python3 run.py 108` (frame count) or `run.py 0,30,60` for stills. Fix the page path in run.py first.
- Headless Chrome with SwiftShader, no GPU, 2 cores: about 1.3 s a frame at 1080x1920 with 40 crates, 120 oranges, shadows and bloom. A 25 s reel is about 17 minutes.
- Works: Rapier rigid bodies, slow motion by stepping physics slower, bloom, vignette, shadows, fog, window textures.
- Weaker than Blender: no motion blur, harder shadows, simpler reflections.
- Set a kinematic body's start position before the first step, or it teleports through the scene and blows the crates up at frame 0.

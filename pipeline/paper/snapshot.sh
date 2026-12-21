#!/bin/bash
# bash snapshot.sh WORKDIR t1,t2,...   (plain Playwright screenshots HANG on this page; use HyperFrames snapshot)
cd $1/hf && HYPERFRAMES_BROWSER_PATH=/usr/bin/google-chrome timeout 170 npx -y hyperframes@0.9.52 snapshot --at $2 -o ../snaps --no-browser-gpu --timeout 120000 | tail -3

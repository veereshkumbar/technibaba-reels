#!/bin/bash
# bash render.sh WORKDIR [SPEED=1.3]  -> WORKDIR/final.mp4
# Renders in 26 s segments (a single long render is killed when the shell call ends; each segment must finish inside one call, 600 s max).
# Run ONE segment per Bash call: render.sh WORKDIR seg N   then   render.sh WORKDIR join
W=$1; export HYPERFRAMES_BROWSER_PATH=/usr/bin/google-chrome
if [ "$2" = seg ]; then N=$3; S=$((N*26)); E=$((S+26))
  cd $W/hf && timeout 580 npx -y hyperframes@0.9.52 render -q standard -f 30 --start $S --end $E -o ../seg$N.mp4 > ../r$N.log 2>&1; ls -la ../seg$N.mp4
elif [ "$2" = last ]; then N=$3; S=$((N*26))
  cd $W/hf && timeout 580 npx -y hyperframes@0.9.52 render -q standard -f 30 --start $S -o ../seg$N.mp4 > ../r$N.log 2>&1; ls -la ../seg$N.mp4
elif [ "$2" = join ]; then cd $W; SPEED=${3:-1.3}; ls seg*.mp4 | sort -V | sed 's/^/file /' > l.txt
  ffmpeg -y -v error -f concat -i l.txt -c:v copy -an v.mp4
  ffmpeg -y -v error -i v.mp4 -i hf/assets/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k full.mp4
  ffmpeg -y -v error -i full.mp4 -filter_complex "[0:v]setpts=PTS/$SPEED,fps=30[v];[0:a]atempo=$SPEED[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k final.mp4
  ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4
fi

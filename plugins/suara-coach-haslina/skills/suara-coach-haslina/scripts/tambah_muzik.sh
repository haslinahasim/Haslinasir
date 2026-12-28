#!/bin/bash
# usage: addmusic.sh in.mp4 music.mp3 out.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
FO=$(python3 -c "print(max(0,$D-2.5))")
ffmpeg -y -loglevel error -i "$1" -stream_loop -1 -i "$2" -filter_complex \
"[1:a]atrim=0:$D,asetpts=PTS-STARTPTS,volume=0.22,afade=t=in:d=1.5,afade=t=out:st=$FO:d=2.5,aformat=channel_layouts=stereo[m];\
[0:a]asplit=2[v][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];\
[v][md]amix=inputs=2:normalize=0,alimiter=limit=0.9[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$3"

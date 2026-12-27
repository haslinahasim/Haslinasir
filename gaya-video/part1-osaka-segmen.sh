set -e
ENH="fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.6,eq=contrast=1.05:saturation=1.15:brightness=0.02,setsar=1,format=yuv420p"
AF="aresample=48000,aformat=channel_layouts=stereo"
# v src ss dur out keepaudio(1/0)
v(){ if [ "$5" = 1 ]; then ffmpeg -loglevel error -y -ss $2 -t $3 -i $1 -vf "$ENH" -af "$AF,highpass=f=90,loudnorm=I=-16" -c:v libx264 -preset veryfast -crf 16 -c:a aac -b:a 192k $4;
  else ffmpeg -loglevel error -y -ss $2 -t $3 -i $1 -f lavfi -t $3 -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -vf "$ENH" -c:v libx264 -preset veryfast -crf 16 -c:a aac -b:a 192k -shortest $4; fi; }
p(){ fr=$(python3 -c "print(int($2*30))"); ffmpeg -loglevel error -y -loop 1 -i $1 -f lavfi -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -vf "scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='1+0.0008*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,eq=contrast=1.04:saturation=1.1,setsar=1,format=yuv420p" -frames:v $fr -t $2 -c:v libx264 -preset veryfast -crf 16 -c:a aac -b:a 192k $3; }
v c7187.mov 0.0 3.6 s01.mp4 0
v c7190.mp4 2.0 3.6 s02.mp4 0
v c7192.mov 0.0 4.4 s03.mp4 0
v c7193.mov 2.0 3.0 s04.mp4 0
v c7195.mp4 4.9 9.3 s05.mp4 1
v c7196.mov 0.0 5.4 s06.mp4 1
v c7198.mov 0.0 4.4 s07.mp4 0
p p_gift.jpg 3.8 s08.mp4
p p_room.jpg 3.0 s09.mp4
p p_bath.jpg 2.6 s10.mp4
v c7237.mov 0.5 3.0 s11.mp4 0
v c7239.mov 0.0 1.38 s12.mp4 0
v c7240.mov 0.0 1.68 s13.mp4 0
v c7244.mov 0.0 2.76 s14.mp4 0
p p_bus.jpg 3.2 s15.mp4
v c7249.mov 0.0 4.7 s16.mp4 0

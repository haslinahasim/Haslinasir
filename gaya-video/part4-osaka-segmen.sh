set -e
B=$(python3 -c "print(60/116)")
ENH="fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.6,eq=contrast=1.05:saturation=1.18:brightness=0.02,setsar=1,format=yuv420p"
v(){ d=$(python3 -c "print(round($3*4*$B,4))"); ffmpeg -loglevel error -y -ss $2 -t $d -i $1 -an -vf "$ENH" -frames:v $(python3 -c "print(round($d*30))") -c:v libx264 -preset veryfast -crf 16 $4; }
p(){ d=$(python3 -c "print(round($2*4*$B,4))"); fr=$(python3 -c "print(round($d*30))"); ffmpeg -loglevel error -y -loop 1 -i $1 -an -vf "scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='1+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,eq=contrast=1.05:saturation=1.15,setsar=1,format=yuv420p" -frames:v $fr -c:v libx264 -preset veryfast -crf 16 $3; }
v c7588.mov 0.3 1.5 s01.mp4
v c7618.mov 0.0 0.9 s02.mp4
v c7631.mov 3.0 1.5 s03.mp4
v c7638.mp4 0.0 2 s04.mp4
p p7662.jpg 1 s05.mp4
v c7667.mov 0.5 1.5 s06.mp4
v c7669.mov 0.0 1.5 s07.mp4
p p7693.jpg 1 s08.mp4
p p7709.jpg 1 s09.mp4
p p7710.jpg 1 s10.mp4
p p7726.jpg 1.5 s11.mp4
p p7731.jpg 1.5 s12.mp4
p p7749.jpg 1.5 s13.mp4
v c7765.mov 0.0 2 s14.mp4
p p7767.jpg 1 s15.mp4
p p7769.jpg 1.5 s16.mp4
p p8753.jpg 1.5 s17.mp4

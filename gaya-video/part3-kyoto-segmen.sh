set -e
B=$(python3 -c "print(60/116)")
ENH="fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.6,eq=contrast=1.05:saturation=1.18:brightness=0.02,setsar=1,format=yuv420p"
v(){ d=$(python3 -c "print(round($3*4*$B,4))"); ffmpeg -loglevel error -y -ss $2 -t $d -i $1 -an -vf "$ENH" -frames:v $(python3 -c "print(round($d*30))") -c:v libx264 -preset veryfast -crf 16 $4; }
p(){ d=$(python3 -c "print(round($2*4*$B,4))"); fr=$(python3 -c "print(round($d*30))"); ffmpeg -loglevel error -y -loop 1 -i $1 -an -vf "scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='1+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,eq=contrast=1.05:saturation=1.15,setsar=1,format=yuv420p" -frames:v $fr -c:v libx264 -preset veryfast -crf 16 $3; }
v c7391.mov 0.2 1.5 s01.mp4
v c7392.mp4 4.0 1.5 s02.mp4
p p7394.jpg 1.5 s03.mp4
v c7401.mov 1.0 1.5 s04.mp4
p prick.jpg 1.5 s05.mp4
v c7416.mov 0.0 1.5 s06.mp4
v c7436.mov 0.2 1 s07.mp4
p p7434.jpg 1 s08.mp4
p p7442.jpg 1.5 s09.mp4
p p7441.jpg 1 s10.mp4
p p7437.jpg 1 s11.mp4
p p7458.jpg 1.5 s12.mp4
p p7462.jpg 1 s13.mp4
p p7472.jpg 1 s14.mp4
p p7456.jpg 1 s15.mp4
p p7480.jpg 1.5 s16.mp4

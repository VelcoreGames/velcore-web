# bash scripts/une.sh <id> <nombre>  -> final/velcore-<nombre>.mp4
ffmpeg -nostdin -v error -y -i out/$1.mp4 -i out/$1.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000 -c:a aac -b:a 192k -movflags +faststart -shortest final/velcore-$2.mp4

# bash scripts/mira.sh <id> [paso]  -> /tmp/ver-<id>.jpg : fotogramas del video ya producido
f=out/$1.mp4; p=${2:-1.5}; ffmpeg -v error -y -i $f -vf "fps=1/$p,scale=324:-1,crop=324:500:0:40,tile=10x5:padding=4:color=gray" -frames:v 1 -q:v 3 /tmp/ver-$1.jpg

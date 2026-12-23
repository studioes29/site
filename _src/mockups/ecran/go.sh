# go.sh vue q spp sortie [projet] [réglages json]
cd /home/claude/w/ecr; X="$6"; [ -z "$X" ] && X='{}'
python3 scene.py "$(python3 cfg.py $1 $2 $3 $4 ${5:-pie} "$X")" 2>&1 | grep -iE "error|Traceback|line" | grep -v CUEW
[ -f $4.npy ] && python3 tirage.py $4.npy $4.png

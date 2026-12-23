# go.sh vue q spp sortie
cd /home/claude/w/ecr; python3 scene.py "$(python3 cfg.py $1 $2 $3 $4 $5)" 2>&1 | grep -iE "error|Traceback|line" ; python3 tirage.py $4.npy $4.png

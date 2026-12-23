# assemble le feuilletage : chaque double page tient 0,8 s, puis la page tourne ; commence sur la double page des spectacles et boucle
cd /home/claude/w/m3; O=/home/claude/site/projets/mjc-la-marelle/mo; python3 - <<'P'
L=[]
for i in (1,2,3,4,5,0):
    L+=["file 'f/%04d.png'\nduration 0.8"%(i*22)]+["file 'f/%04d.png'\nduration 0.04"%(i*22+k) for k in range(1,22)]
open('l.txt','w').write('\n'.join(L)+"\nfile 'f/0022.png'\n")
P
ffmpeg -v error -y -f concat -safe 0 -i l.txt -vf fps=25,format=yuv420p -c:v libx264 -preset slow -crf 21 -movflags +faststart -an $O/pages.mp4
ffmpeg -v error -y -i f/0022.png -quality 86 $O/pages.webp; ls -la $O; ffprobe -v error -show_entries format=duration -of csv=p=0 $O/pages.mp4

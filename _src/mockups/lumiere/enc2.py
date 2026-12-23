import cv2,subprocess,glob,sys,os
D='/home/claude/site/projets/';SL={'e26':'ellipse-saison-septembre-decembre-2026','e25':'ellipse-saison-2025-2026','f26':'festin-d-mouettes-2026','f25':'festin-d-mouettes-2025','sou':'la-soute'}
for a in sys.argv[1:]:   # pages:e26  publications:f25
    q,n=a.split(':');F=sorted(glob.glob(('f_' if q=='pages' else 'p_')+n+'/*.jpg'));N=len(F);R=lambda i:cv2.imread(F[i]);h,w=R(0).shape[:2];O=D+SL[n]+'/mo/'+q
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','30','-i','-','-c:v','libx264','-crf','22','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart','-an',O+'.mp4'],stdin=subprocess.PIPE)
    k=14 if q=='pages' else 0
    for i in range(k,N):
        z=R(i)
        if k and i>=N-k: t=(i-(N-k)+1)/(k+1);z=cv2.addWeighted(z,1-t,R(i-(N-k)),t,0)
        p.stdin.write(z.tobytes())
    p.stdin.close();p.wait();cv2.imwrite(O+'.webp',R(int(N*.44) if k else 30),[64,86]);print(a,N,os.path.getsize(O+'.mp4')/1e6)

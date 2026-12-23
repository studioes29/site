import cv2,subprocess,glob
F=sorted(glob.glob('f/*.jpg'));N=len(F);k=14;R=lambda i:cv2.imread(F[i])
h,w=R(0).shape[:2];D='/home/claude/site/projets/mjc-la-marelle/mo/'
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','30','-i','-','-c:v','libx264','-crf','22','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart','-an',D+'pages.mp4'],stdin=subprocess.PIPE)
for i in range(k,N):
    a=R(i)
    if i>=N-k: t=(i-(N-k)+1)/(k+1);a=cv2.addWeighted(a,1-t,R(i-(N-k)),t,0)
    p.stdin.write(a.tobytes())
p.stdin.close();p.wait();cv2.imwrite(D+'pages.webp',R(108),[cv2.IMWRITE_WEBP_QUALITY,84])

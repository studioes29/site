import subprocess,re,sys,os
from PIL import Image
def boxes(pdf):
    t=subprocess.run(['pdfinfo','-box',pdf],capture_output=True,text=True).stdout
    g=lambda n:[float(x) for x in re.search(n+r':\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)',t).groups()]
    return g('MediaBox'),g('TrimBox'),int(re.search(r'Pages:\s+(\d+)',t).group(1))
def page(pdf,p,out,h):
    m,tr,n=boxes(pdf);dpi=h/(tr[3]-tr[1])*72*1.02
    subprocess.run(['pdftocairo','-r','%.1f'%dpi,'-jpeg','-jpegopt','quality=95','-f',str(p),'-l',str(p),'-singlefile',pdf,out+'_'],check=True)
    im=Image.open(out+'_.jpg').convert('RGB');s=dpi/72
    im=im.crop((round(tr[0]*s),round((m[3]-tr[3])*s),round(tr[2]*s),round((m[3]-tr[1])*s)));im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS);im.save(out+'.jpg',quality=95);os.remove(out+'_.jpg');return im.size
if __name__=='__main__':
    for p in range(1,25): s=page(sys.argv[1],p,'t/a%02d'%p,2400)
    print(s)
    for p in range(1,29): s=page(sys.argv[2],p,'t/b%02d'%p,1800)
    print(s)

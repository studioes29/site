"""Déroule un film de feuilletage dont la géométrie est connue : rend chaque page à plat, ombrage annulé."""
import sys,os,asyncio,re,cv2,numpy as np,json
from playwright.async_api import async_playwright
nom,tpl,NL,HP=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);PAS=int(sys.argv[5]) if len(sys.argv)>5 else 2
D=f'uw_{nom}';os.makedirs(D,exist_ok=True);TW,TH=1056,round(1056*HP/350);NS=16
for n in range(1,2*NL+1):
    im=np.zeros((400,1600,3),np.uint8)
    for s in range(NS): im[:,s*100:(s+1)*100]=(40,8+s*15,2*n+50) # BGR : R=page, G=bande
    cv2.imwrite(f'{D}/i{n:02d}.png',im)
cv2.imwrite(f'{D}/w.png',np.full((8,8,3),255,np.uint8));cv2.imwrite(f'{D}/k.png',np.zeros((8,8,3),np.uint8))
t=open(tpl).read()
def var(expr,css): return re.sub(r"const P=n=>[^,]+(\([^)]*\))*[^,]*,\s*NL",lambda m:f"const P=n=>{expr}, NL",t.replace("'p'+String(n).padStart(2,'0')+'.jpg'",expr) if 0 else t).replace("'p'+String(n).padStart(2,'0')+'.jpg'",expr).replace('</style>',css+'</style>')
open(f'{D}/id.html','w').write(var("'i'+String(n).padStart(2,'0')+'.png'",".g,.v,#fade{display:none!important}.fc i{display:none!important}#ombre{display:none}.fc{image-rendering:pixelated}"))
open(f'{D}/w.html','w').write(var("'w.png'",""));open(f'{D}/k.html','w').write(var("'k.png'",""))
JS="""()=>{const out=[];const persp=()=>{const m=new DOMMatrix();m.m34=-1/2400;return new DOMMatrix().translate(640,224).multiply(m).translate(-640,-224)};
const loc=(e)=>{const c=getComputedStyle(e);const l=parseFloat(e.style.left||c.left)||0,tp=parseFloat(c.top)||0;let m=new DOMMatrix().translate(l,tp);if(c.transform!=='none'){const o=c.transformOrigin.split(' ').map(parseFloat);m=m.translate(o[0],o[1]).multiply(new DOMMatrix(c.transform)).translate(-o[0],-o[1])}return m};
const cache=new Map();const mat=e=>{if(e.id==='sc')return persp();if(cache.has(e))return cache.get(e);const m=mat(e.parentElement).multiply(loc(e));cache.set(e,m);return m};
document.querySelectorAll('.fc').forEach(f=>{const s=f.parentElement;const cs=getComputedStyle(s);if(cs.visibility==='hidden')return;const im=f.style.backgroundImage.match(/i(\\d+)\\.png/);const w=parseFloat(s.style.width),h=HP_,m=mat(f);const q=[[0,0],[w,0],[w,h],[0,h]].map(([x,y])=>{const p=m.transformPoint(new DOMPoint(x,y));return [p.x/p.w,p.y/p.w]});out.push([+im[1],parseFloat(f.style.backgroundPosition)||0,w,q])});return out}""".replace('HP_',str(HP))
async def main():
    acc={};wei={}
    for n in range(1,2*NL+1): acc[n]=np.zeros((TH,TW,3),np.float32);wei[n]=np.zeros((TH,TW),np.float32)
    F=sorted(os.listdir(f'fr_{nom}_br'))
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);P=[]
        for k in('id','w','k'):
            p=await b.new_page(viewport={'width':1280,'height':800},device_scale_factor=2);await p.goto(f'file://{os.getcwd()}/{D}/{k}.html');await p.wait_for_timeout(1500);P.append(p)
        print('durée',await P[0].evaluate('window.DUREE'),len(F))
        for i in range(12,len(F),PAS):
            S=[]
            for p in P:
                await p.evaluate(f'rendu({i/30})');S.append(cv2.imdecode(np.frombuffer(await p.screenshot(type='png'),np.uint8),1))
            ob=cv2.imread(f'fr_{nom}_br/{F[i]}').astype(np.float32);idm,w,k=S[0].astype(int),S[1].astype(np.float32),S[2].astype(np.float32)
            g=np.maximum(w-k,8);tx=np.clip((ob-k)/g*255,0,255);q=(w-k).mean(-1)/255
            pg=(idm[...,2]-50);bd=(idm[...,1]-8);ok=(abs(idm[...,0]-40)<3)&(pg%2==0)&(bd%15==0);pg=np.where(ok,pg//2,0);bd=np.where(ok,bd//15,-1)
            MK={}
            for n,pos,wd,quad in await P[0].evaluate(JS):
                if wd>100: strips=[(None,0,350.)]
                else: strips=[(round(-pos/(350/NS)),-pos,wd)]
                if n not in MK:
                    z=cv2.morphologyEx((pg==n).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));MK[n]=cv2.erode(z,np.ones((3,3),np.uint8)) if z.sum()>400 else None
                if MK[n] is None: continue
                for s,x0,wd2 in strips:
                    Q=np.float32(quad)*2;sx=TW/350;A=np.float32([[x0*sx,0],[(x0+wd2)*sx,0],[(x0+wd2)*sx,TH],[x0*sx,TH]])
                    M=cv2.getPerspectiveTransform(A-.5,Q-.5);area=abs(cv2.contourArea(Q))/(wd2*sx*TH)
                    if area<.12: continue
                    a,bb=int(max(0,np.floor(x0*sx))),int(min(TW,np.ceil((x0+wd2)*sx)));T=np.float64([[1,0,a],[0,1,0],[0,0,1]]);mm=MK[n]
                    v=cv2.warpPerspective(tx,M@T,(bb-a,TH),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP);mw=cv2.warpPerspective(mm.astype(np.float32),M@T,(bb-a,TH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
                    ql=cv2.warpPerspective(q.astype(np.float32),M@T,(bb-a,TH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP);W=(mw>.98)*area**6*ql**2
                    acc[n][:,a:bb]+=np.clip(v,0,255)*W[...,None];wei[n][:,a:bb]+=W
        await b.close()
    for n in acc:
        w=wei[n];v=acc[n]/np.maximum(w,1e-9)[...,None];tr=w<=1e-9;im=np.clip(v,0,255).astype(np.uint8)
        c=tr.mean();
        if tr.any(): im=cv2.inpaint(im,tr.astype(np.uint8),3,cv2.INPAINT_TELEA)
        im=cv2.addWeighted(im,1.55,cv2.GaussianBlur(im,(0,0),1.6),-.55,0);cv2.imwrite(f'{D}/p{n:02d}.png',im);print(n,'trous %.3f'%c,end=' | ')
asyncio.run(main())

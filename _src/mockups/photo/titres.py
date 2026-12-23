import re
from svgpathtools import parse_path
def ext(p,box,out,pad=0,rects=()):
    s=open('p%d.svg'%p).read(); G={m[0]:m[1] for m in re.findall(r'<g id="(glyph-\d+-\d+)">\s*<path d="([^"]*)"',s)}
    K=[];X=[]
    b=s[s.index('</defs>'):]if '</defs>' in s else s
    fill='#000'
    for m in re.finditer(r'<g fill="rgb\(([^)]*)\)|<use xlink:href="#(glyph-\d+-\d+)" x="([\d.-]+)" y="([\d.-]+)"|<path fill-rule="nonzero" fill="rgb\(([^)]*)\)" fill-opacity="([\d.]+)" d="([^"]*)"|<path fill="none"[^>]*?stroke="rgb\(([^)]*)\)"[^>]*?d="([^"]*)"([^>]*)',b):
        hx=lambda c:'#%02x%02x%02x'%tuple(round(float(v.strip(' %'))*2.55) for v in c.split(','))
        if m[1]: fill=hx(m[1]);continue
        if m[2]:
            d=G.get(m[2],'')
            if not d.strip(): continue
            q=parse_path(d); x0,x1,y0,y1=q.bbox(); X0,X1,Y0,Y1=x0+float(m[3]),x1+float(m[3]),y0+float(m[4]),y1+float(m[4])
            if X0>=box[0] and X1<=box[2] and Y0>=box[1] and Y1<=box[3]:
                d=re.sub(r'-?\d+\.\d+',lambda z:('%.2f'%float(z[0])).rstrip('0').rstrip('.'),d)
                K.append('<path fill="%s" transform="translate(%.2f %.2f)" d="%s"/>'%(fill,float(m[3]),float(m[4]),d.strip())); X.append((X0,Y0,X1,Y1))
        elif m[5] or m[8]:
            d=m[7] or m[9]
            try:x0,x1,y0,y1=parse_path(d).bbox()
            except Exception: continue
            if x0>=box[0] and x1<=box[2] and y0>=box[1] and y1<=box[3]:
                print('  forme',hx(m[5] or m[8]),m[6],(x0,y0,x1,y1))
                K.append('<path %s d="%s"/>'%(('fill="%s" fill-opacity="%s"'%(hx(m[5]),m[6])) if m[5] else 'fill="none" stroke="%s" stroke-width=".5"'%hx(m[8]),d.strip()));X.append((x0,y0,x1,y1))
    if not X: print('vide',out);return
    a=(min(x[0] for x in X)-pad,min(x[1] for x in X)-pad,max(x[2] for x in X)+pad,max(x[3] for x in X)+pad)
    open(out,'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%.2f %.2f %.2f %.2f" width="%d" height="%d">%s</svg>'%(a[0],a[1],a[2]-a[0],a[3]-a[1],4*(a[2]-a[0]),4*(a[3]-a[1]),''.join(K))); print(out,len(K),[round(v) for v in a])
ext(6,(95,280,365,378),'hagrid.svg')
ext(6,(190,392,290,432),'infos.svg',1)
#ext(3,(85,110,300,215),'edito.svg')
ext(16,(36,60,112,395),'ecole.svg')

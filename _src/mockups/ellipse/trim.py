from PIL import Image
import sys
def trim(png,dpi,media,trimb):
    im=Image.open(png); W,H=im.size; s=dpi/72
    x0,y0,x1,y1=trimb; mh=media[3]
    return im.crop((round(x0*s),round((mh-y1)*s),round(x1*s),round((mh-y0)*s)))

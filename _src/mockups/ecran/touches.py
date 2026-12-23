# légendes du clavier (AZERTY), dessinées en gris clair sur noir : une image par touche dans un atlas
from PIL import Image,ImageDraw,ImageFont
R=[['esc','F1','F2','F3','F4','F5','F6','F7','F8','F9','F10','F11','F12','suppr'],
 ['²','&|1','é|2','"|3',"'|4",'(|5','-|6','è|7','_|8','ç|9','à|0',')|°','=|+','⌫'],
 ['tab','A','Z','E','R','T','Y','U','I','O','P','^','$','entrée'],
 ['maj','Q','S','D','F','G','H','J','K','L','M','ù','*',''],
 ['maj','<','W','X','C','V','B','N',',|?',';|.',':|/','!|§','maj'],
 ['fn','ctrl','alt','cmd','','cmd','alt','◀','▲','▶']]
# largeurs (en touches)
L=[[1]*14,[1]*13+[1.5],[1.5]+[1]*12+[1],[1.75]+[1]*12+[.75],[1.25]+[1]*11+[2.25],[1,1,1,1.25,5.25,1.25,1,1,1,1]]

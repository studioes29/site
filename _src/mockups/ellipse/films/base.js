const cl=x=>Math.max(0,Math.min(1,x)), es=x=>-(Math.cos(Math.PI*cl(x))-1)/2, oc=x=>1-Math.pow(1-cl(x),3), ic=x=>Math.pow(cl(x),3);
const spr=(x,k=6,w=11)=>{x=Math.max(0,x);return 1-Math.exp(-k*x)*Math.cos(w*x)};  // ressort amorti
const lerp=(a,b,t)=>a+(b-a)*t;
function grain(){document.body.insertAdjacentHTML('beforeend','<div class="v"></div><svg class="g" width="1280" height="800"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .2  0 0 0 0 .25  0 0 0 0 .3  0 0 0 1.4 -.2"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg><div id="fade"></div>')}
function carte(src,w,h,r){const d=document.createElement('div');d.className='c';d.style.cssText=`left:${-w/2}px;top:${-h/2}px;width:${w}px;height:${h}px;border-radius:${r||3}px`;d.innerHTML='<img src="'+src+'">';document.getElementById('sc').appendChild(d);return d}
function fondu(t,D){document.getElementById('fade').style.opacity=Math.max(cl((t-(D-.45))/.45),1-cl(t/.3))}

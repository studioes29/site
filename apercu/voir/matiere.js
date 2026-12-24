/* La matière du métier : le nom de l'établissement, inscrit dans une matière calculée (WebGL 2) et éclairé en lumière rasante.
   farine, bois, metal, cheveux, sable, eau, nappe, herbe, ardoise, neon, papier.
   Deux passes : le relief et la couleur sont calculés une fois (et à chaque changement de nom), l'éclairage à chaque image.
   Matiere.pour(texte) donne la matière d'une activité ; Matiere.creer(cadre, options) l'installe et rend { nom, pointeur, fin }. */
(function () {
  'use strict';
  var REGLES = [
    ['farine', /boulang|p[aâ]tiss|cr[eê]p|pizz|biscuit|fournil|viennois|meunier|moulin/i],
    ['cheveux', /coiff|barb(ier|er)|perruq|chevel|hair|salon de/i],
    ['bois', /menuis|charpent|[ée]b[ée]nist|bois|parquet|luthier|tonnel|scierie|cuisinist|meuble/i],
    ['metal', /garage|m[ée]cani|auto\b|autos\b|automob|carross|serrur|soud|m[ée]tal|ferron|forge|moto|cycle|v[ée]lo|pneu|usin/i],
    ['eau', /plomb|piscin|chauffag|sanitair|poissonn|nautiq|voile|surf|plong|kayak|natation|aqua|laverie|pressing|ostr[ée]i|hu[iî]tre|crust/i],
    ['neon', /[ée]lectri|\bbar\b|tatou|tattoo|pierc|cin[ée]ma|bowling|discoth|n[ée]on|concert|karaok|gaming/i],
    ['ardoise', /couvr(eur|eu)|couverture|toitur|ma[cç]on|carrel|tailleur de pierre|marbr|ardois|\bcave\b|caviste|\bvins?\b|bistro|brasserie|pub\b|[ée]cole|ramon/i],
    ['nappe', /restau|auberge|traiteur|table d|cantine|brasserie|h[oô]tel|chambres? d|g[iî]te|caf[ée]|salon de th[ée]|[ée]picerie|fromag|boucher|charcut|snack|glac|chocolat|couture|mercerie|retouche|textile|tapiss/i],
    ['herbe', /fleur|jardin|paysag|p[ée]pini|horticul|golf|ferme|mara[iî]ch|camping|[ée]questr|[ée]curie|poney|v[ée]g[ée]tal|[ée]lagu|maison verte|foot|rugby/i],
    ['sable', /ost[ée]o|kin[ée]|sophro|massag|bien-[eê]tre|yoga|spa\b|institut|esth[ée]t|beaut[ée]|ongl|r[ée]flexo|naturo|psych|hypno|m[ée]dita|pilates|soin|th[ée]rap/i]
  ];
  function pour(t) { t = String(t || ''); for (var i = 0; i < REGLES.length; i++) if (REGLES[i][1].test(t)) return REGLES[i][0]; return 'papier'; }
  /* police (dans f/), interligne, capitales, espace entre lettres (en cadratins) */
  var FAB = { farine: [.98, 0, .012], bois: [.96, 0, 0], metal: [.86, 1, .012], cheveux: [.94, 0, .004], sable: [.98, 0, .015], eau: [1.02, 0, 0], nappe: [1, 0, .02], herbe: [.92, 0, .012], ardoise: [1.02, 1, .012], neon: [1.02, 0, .01], papier: [.98, 0, 0] };

  var COMMUN = 'precision highp float;precision highp int;precision highp sampler2D;\n' +
    'float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}\n' +
    'float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}\n' +
    'float fb(vec2 p){float a=.5,s=0.;mat2 m=mat2(.8,.6,-.6,.8);for(int i=0;i<5;i++){s+=a*vn(p);p=m*p*2.03+7.1;a*=.5;}return s;}\n' +
    'mat2 ro(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}\n';
  /* chaque matière donne : hauteur (px), couleur (linéaire), brillance, direction des fibres ; d = distance au bord des lettres, positive dedans */
  var MAT = {
    farine: 'void mat(vec2 P,float d,out float h,out vec3 c,out float g,out float a){' +
      'float n=fb(P*.011+S),gr=h1(floor(P*D)),gg=vn(P*1.1);' +
      'float w=d+(vn(P*.16)-.5)*4.2+(gg-.5)*2.6;float ins=smoothstep(-1.5,2.,w);' +
      'float nap=smoothstep(.16,.46,n+.17+(gg-.5)*.16-.32*smoothstep(.72,1.,length((P-R*.5)/R*vec2(1.7,1.75))));' +
      'float reste=smoothstep(.58,.8,vn(P*vec2(.22,.28)+3.)*.6+gg*.42)*.42*smoothstep(17.,1.,d)+smoothstep(.93,.99,gr)*.3;' +
      'float f=nap*mix(1.,reste,ins);' +
      'float bour=exp(-pow((w+6.)/4.6,2.))*(.55+.9*vn(P*.13));' +
      'h=f*(3.+9.*n+3.*vn(P*.045))+bour*6.5*nap+f*gg*.5+f*gr*.08;' +
      'float v=vn(vec2(P.x*.012+3.,P.y*.42))*.6+vn(vec2(P.x*.03,P.y*1.5))*.4;' +
      'vec3 tb=mix(FO*.9+vec3(.012,.006,.002),FO*2.2+vec3(.05,.027,.012),v);c=mix(tb,vec3(.90,.83,.73)*(.95+.07*gr),clamp(f*1.25,0.,1.));g=.12*(1.-f);a=0.;}',
    bois: 'void mat(vec2 P,float d,out float h,out vec3 c,out float g,out float a){' +
      'float L=R.y/3.;float k=floor(P.y/L),yy=P.y-k*L;vec2 q=P+vec2(k*531.,k*97.);' +
      'float cy=L*(.35+.3*h1(vec2(k,2.+S.x)));float w=fb(q*vec2(.0021,.012))*46.;' +
      'float r=sqrt(pow((q.x-R.x*(.3+.5*h1(vec2(k,S.x)))-k*531.)*.075,2.)+pow((yy-cy)*1.05,2.)+30.)+w;' +
      'float an=fract(r/12.5),ri=pow(an,2.6);float fi=vn(vec2(q.x*.018,q.y*1.35))*.55+vn(vec2(q.x*.05,q.y*3.1))*.45;float po=smoothstep(.76,.95,vn(vec2(q.x*.045,q.y*1.05)));' +
      'float j=smoothstep(1.6,0.,min(yy,L-yy));float ins=smoothstep(-.6,.8,d);' +
      'h=-ri*.5+fi*.45-po*.7-j*6.;h-=min(max(d,0.)*1.25,17.);h+=ins*(vn(vec2(P.x*.05,P.y*.4))-.5)*1.4;' +
      'vec3 cl=vec3(.60,.385,.205),so=vec3(.30,.155,.066);c=mix(cl,so,ri*.62+po*.35)*(.76+.42*fi)*(.86+.28*h1(vec2(k,9.)));c=mix(c,c*vec3(.62,.55,.50),ins*(.45+.55*smoothstep(0.,13.,d)));c*=1.-j*.7;g=.16;a=0.;}',
    metal: 'void mat(vec2 P,float d,out float h,out vec3 c,out float g,out float a){' +
      'float b=vn(vec2(P.x*.011,P.y*1.9))*.5+vn(vec2(P.x*.004+9.,P.y*.7))*.5;float ra=smoothstep(.985,1.,vn(ro(.5)*P*vec2(.02,.9)+4.));' +
      'float e=smoothstep(-1.,8.,d);h=b*.32-ra*.3-e*7.;float ins=smoothstep(.5,2.5,d);' +
      'float pe=smoothstep(.2,.32,vn(P*.33)*.5+fb(P*.09)*.6-.12);' +
      'c=mix(vec3(.29,.30,.31)*(.7+.6*b),AC*(.85+.2*b),ins*pe);g=mix(1.,.35,ins*pe);a=0.;}',
    cheveux: 'void mat(vec2 P,float d,out float h,out vec3 c,out float g,out float a){' +
      'float ins=smoothstep(-2.5,2.5,d);float w1=58.*sin(P.x*.0062+S.x)+30.*vn(P*.004+S);' +
      'float dw=58.*.0062*cos(P.x*.0062+S.x);vec2 q=vec2(P.x,P.y+w1);' +
      'float th=.95;vec2 q2=ro(th)*P+vec2(0.,16.*sin(P.x*.012));' +
      'float m1=vn(vec2(q.x*.006,q.y*.10))*5.+vn(vec2(q.x*.004+5.,q.y*.5))*2.+vn(vec2(q.x*.005,q.y*1.7))*1.2;' +
      'float m2=vn(vec2(q2.x*.010,q2.y*.16))*6.+vn(vec2(q2.x*.012+5.,q2.y*.42))*2.+vn(vec2(q2.x*.02,q2.y*1.3))*.8;' +
      'h=mix(m1,m2+3.5,ins)-3.2*exp(-d*d/14.);float t=mix(vn(vec2(q.x*.003,q.y*1.1))*.6+vn(vec2(q.x*.004+3.,q.y*2.9))*.4,vn(vec2(q2.x*.006,q2.y*.9)),ins);float t2=mix(vn(vec2(q.x*.01,q.y*2.)),vn(vec2(q2.x*.01,q2.y*2.)),ins);' +
      'vec3 A=mix(FO*.45+vec3(.006,.002,.0),AC*.26,.05+.75*t),B=mix(AC*.95,CL*.8,.12+.6*t2);c=mix(A,B,ins*.92)*(.6+.8*t2);g=1.;a=mix(atan(-dw),-th,ins);}',
    sable: 'void mat(vec2 P,float d,out float h,out vec3 c,out float g,out float a){' +
      'float gr=h1(floor(P*D)),gr2=vn(P*.9);float o=-d;float near=smoothstep(78.,48.,o+8.*sin(P.x*.01));' +
      'float u=P.y+13.*sin(P.x*.0062+S.x)+7.*vn(P*.006);float ph=mix(u/17.,o/17.,step(.5,near));' +
      'float s=.5+.5*cos(ph*6.2832);s=pow(s,.75);float bo=smoothstep(0.,.5,abs(near-.5)*2.);' +
      'float ins=smoothstep(-5.,2.,d);h=mix(s*5.4*bo,-1.5+2.4*fb(P*.02),ins)+gr*.22+gr2*.7;' +
      'c=mix(vec3(.70,.57,.42),vec3(.80,.69,.54),gr*.6+.4*gr2);c=mix(c,mix(FO,AC,.28)*(.8+.35*gr),ins*.9);g=.02;a=0.;}',
    nappe: 'void mat(vec2 P,float d,out float h,out vec3 c,out float g,out float a){' +
      'vec2 q=ro(.10)*P;float pl=fb(ro(.7)*P*vec2(.0016,.0062)+S)*150.+fb(P*.004)*30.;q+=vec2(pl*.11,pl*.05);' +
      'float K=58.;vec2 e=smoothstep(.485,.5,abs(fract(q/K*.5)-.5)*1.+.25);' +
      'float tx=.5+.5*sin(q.x*2.6),ty=.5+.5*sin(q.y*2.6);float tr=mix(tx,ty,step(.5,fract((floor(q.x*.83)+floor(q.y*.83))*.5)));' +
      'float v=(e.x+e.y)*.5;c=mix(CL*.94,AC*.82,v*(.86+.14*tr));h=pl+tr*.35;' +
      'float bd=smoothstep(-9.,-7.6,d),ins=smoothstep(-.4,.8,d);c=mix(c,CL,bd);h+=bd*1.6+bd*(1.-ins)*.6*sin((P.x-P.y)*1.7);' +
      'float sa=sin((P.x*.94+P.y*.34)*1.5+vn(P*.05)*1.5);h+=ins*(6.2*sqrt(clamp(d/9.,0.,1.))+sa*.5);c=mix(c,FO*1.2*(.86+.2*sa),ins);g=mix(.02,.5,ins);a=mix(0.,1.2,ins);}',
    herbe: 'void mat(vec2 P,float d,out float h,out vec3 c,out float g,out float a){' +
      'float w=d+(vn(P*.35)-.5)*7.;float ins=smoothstep(-2.,2.,w);h=0.;float t=0.;' +
      'for(int l=0;l<4;l++){float fl=float(l);float K=8.5+fl*1.7;vec2 q=ro(fl*1.7+.3)*P+fl*37.;vec2 i=floor(q/K);for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){vec2 k=i+vec2(x,y);float r=h1(k+fl*13.),r2=h1(k*1.7+fl*5.+3.);' +
      'vec2 o=(k+vec2(r,r2))*K-q;float an=mix(r*6.28,.4+r*.9,ins);float le=mix(13.,6.5,ins);vec2 u=ro(an)*(-o);float s=clamp(u.x/le,0.,1.);float ww=mix(1.7,.2,s);float m=smoothstep(ww,ww*.4,abs(u.y+s*s*3.*(r2-.5)))*step(0.,u.x)*step(u.x,le);' +
      'float hh=m*(mix(9.,4.,ins)*(.35+.65*s)+r2*3.);if(hh>h){h=hh;t=r2;}}}' +
      'vec3 hi=mix(vec3(.045,.105,.018),vec3(.10,.19,.035),t),lo=mix(vec3(.40,.52,.15),vec3(.62,.70,.30),t);c=mix(vec3(.018,.035,.010),mix(hi,lo,ins),smoothstep(0.,4.,h));h-=ins*4.;' +
      'for(int pa=0;pa<2;pa++){float K=pa==0?82.:15.;float de=pa==0?.70:(F1>.5?.06:2.);for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){vec2 k=floor(P/K)+vec2(x,y);float r=h1(k+S+float(pa)*31.);if(r>de){float r2=h1(k*1.3+7.);vec2 ce=(k+.15+.7*vec2(h1(k+1.),h1(k+2.)))*K;float dc=texture(sd,ce/R).r;float ok=pa==0?step(dc,-15.):step(2.5,dc);vec2 o=P-ce;float R0=length(o),an=atan(o.y,o.x)+r*9.;float np=5.+floor(r2*4.);float to=(pa==0?6.4+2.2*r2:9.5+4.*r2);float pt=to*(.74+.26*cos(an*np));float m=smoothstep(pt,pt-1.3,R0)*ok;float hf=(pa==0?15.:14.+6.*r2)+1.6*cos(an*np)-R0*.22;if(m>.5&&hf<h-2.)m=0.;' +
      'vec3 pc=pa==0?mix(vec3(.88,.86,.82),AC,F1*step(.5,r2)):mix(mix(AC,CL,step(.62,r2)),AC*vec3(.55,.35,.45),step(.86,r2));pc*=.72+.36*smoothstep(0.,to,R0);c=mix(c,pc,m);h=mix(h,hf,m);float mm=smoothstep(3.,2.1,R0)*step(.3,m);c=mix(c,vec3(.80,.47,.05),mm);h+=mm*2.;}}}g=.10;a=0.;}',
    ardoise: 'void mat(vec2 P,float d,out float h,out vec3 c,out float g,out float a){' +
      'float n=fb(P*.012+S),st=fb(ro(.18)*P*vec2(.006,.05));float cl=smoothstep(.47,.5,fb(ro(.25)*P*vec2(.004,.017)+4.));float gr=h1(floor(P*D)),gg=vn(P*.8);' +
      'h=st*4.+cl*2.6+gg*.4;c=mix(vec3(.030,.036,.043),vec3(.072,.080,.090),st*.8+n*.4)*(.85+.3*gg);' +
      'float to=smoothstep(.32,.62,vn(ro(.7)*P*vec2(.05,.42))*.6+gg*.42+.1*n)*.72+.28;float bv=d+(gg-.5)*2.6;float ins=smoothstep(-.8,1.2,bv);float cr=ins*mix(to,1.,smoothstep(7.,0.,d)*.6);' +
      'float ha=smoothstep(26.,0.,-d)*.03+smoothstep(.55,.8,fb(ro(.5)*P*vec2(.004,.02)+9.))*.06;' +
      'c=mix(c,vec3(.83,.81,.76)*(.86+.2*gr),clamp(cr*.92+ha,0.,1.));h+=cr*1.4*gg;g=.05;a=0.;}',
    neon: 'void mat(vec2 P,float d,out float h,out vec3 c,out float g,out float a){' +
      'vec2 B=vec2(92.,33.);float r=floor(P.y/B.y);vec2 q=vec2(P.x+mod(r,2.)*B.x*.5,P.y);vec2 i=floor(q/B),f=q-i*B;vec2 e=min(f,B-f)+(vn(P*.2)-.5)*2.6;float m=smoothstep(1.4,4.6,min(e.x,e.y));float k=h1(i+S);' +
      'h=m*(6.+2.5*k)+fb(P*.09)*3.2+vn(P*.7)*1.1;c=mix(FO*.9,mix(FO*1.5,FO*3.1+.012,k*.6+.4*fb(P*.05)),m);g=.12;a=0.;}',
    papier: 'void mat(vec2 P,float d,out float h,out vec3 c,out float g,out float a){' +
      'float n=fb(P*.05+S),f=fb(P*.32),gr=vn(P*1.2);float e=smoothstep(-2.6,4.2,d);float ins=smoothstep(-.7,.7,d+(gr-.5)*.7);' +
      'vec2 b=min(P,R-P);float l=min(b.x,b.y)-26.;float fi=smoothstep(1.5,.4,abs(l))*step(0.,min(b.x,b.y));' +
      'h=(n*2.2+f*1.3+gr*.25)*(1.-.8*e)-e*11.-fi*3.;c=mix(CL*(.93+.09*f),mix(FO,AC,F1)*(.9+.2*gr),max(ins*.985,fi*.8));g=.05+.12*ins;a=0.;}'
  };
  var EAU = 'uniform vec2 M;uniform float T;' +
    'float vg(vec2 p){float s=0.;float a=1.;vec2 q=p*.0062;for(int i=0;i<4;i++){float t=T*(.55+.17*float(i));s+=a*(sin(q.x*1.7+t+1.6*sin(q.y*1.2-t*.7))+sin(q.y*1.9-t*1.1+1.5*sin(q.x*1.1+t*.6)));q=ro(1.1)*q*1.72+3.1;a*=.52;}' +
    'float r=length(p-M);return s*3.1+PU*7.*sin(r*.085-T*6.)*exp(-r*.011);}\n' +
    'float ca(vec2 p){vec2 q=mod(p*.0115,6.28318)-250.;float t=T*.5;vec2 i=q;float c=1.;for(int n=0;n<4;n++){float k=t*(1.-(3.5/float(n+1)));i=q+vec2(cos(k-i.x)+sin(k+i.y),sin(k-i.y)+cos(k+i.x));c+=1./length(vec2(q.x/(sin(i.x+k)/.005),q.y/(cos(i.y+k)/.005)));}c/=4.;c=1.17-pow(c,1.4);return pow(abs(c),8.);}\n' +
    'void main(){vec2 P=vec2(uv.x,1.-uv.y)*R;float e=2.;float h=vg(P);vec2 n=vec2(vg(P+vec2(e,0))-h,vg(P+vec2(0,e))-h)/e;vec2 Q=P+n*34.;float d=texture(sd,Q/R).r;' +
    'float K=25.;vec2 i=floor(Q/K),f=fract(Q/K);float j=smoothstep(.0,.075,min(min(f.x,1.-f.x),min(f.y,1.-f.y)));float k=h1(i);vec3 c=mix(vec3(.20,.53,.60),vec3(.33,.68,.72),k*.7+.15);' +
    'float ins=smoothstep(-.9,.9,d);vec3 L=mix(vec3(.012,.060,.13),vec3(.022,.095,.18),k);c=mix(c,L,ins);c=mix(vec3(.62,.80,.80)*mix(1.,.36,ins),c,j);' +
    'float cc=ca(Q+n*20.);c*=.80+.25*(1.-uv.y);c+=vec3(.75,.95,.88)*cc*mix(.62,.20,ins);' +
    'vec3 N=normalize(vec3(-n*1.7,1.));vec3 H=normalize(vec3(-.35,-.55,.62)+vec3(0,0,1));float sp=pow(max(dot(N,H),0.),90.);c+=vec3(1.,.98,.92)*sp*.55;c=mix(c,vec3(.75,.88,.90),.10*pow(1.-N.z,1.));' +
    'c*=mix(.25,1.,ON);c=pow(max(c,0.),vec3(.4545));c+=(h1(gl_FragCoord.xy+fract(T))-.5)*.018;o=vec4(c,1.);}';
  var LUM = 'uniform sampler2D ta,tb;uniform vec2 M;uniform float T;' +
    'void main(){vec4 A=texture(ta,uv),B=texture(tb,uv);vec2 P=vec2(uv.x,1.-uv.y)*R;vec2 nn=A.xy*2.-1.;vec3 N=vec3(nn,sqrt(max(0.,1.-dot(nn,nn))));' +
    'vec3 al=B.rgb*B.rgb;float hh=texture(sd,vec2(uv.x,1.-uv.y)).r;' +
    'vec3 l=vec3(M-P,LZ);float di=length(l);l.xy*=min(1.,LZ*RA/max(length(l.xy),1.));l=normalize(l);vec3 V=vec3(0,0,1),H=normalize(l+V);' +
    /* ombre portée du relief, en remontant vers la lumière */
    'float so=1.;vec2 dl=normalize(l.xy+1e-4);float pe=l.z/max(length(l.xy),.05);float ji=h1(gl_FragCoord.xy);for(int i=0;i<14;i++){float s=(float(i)+ji)*1.9+1.;float x=texture(tb,uv+vec2(dl.x,-dl.y)*s/R).a*HM;so=min(so,1.-smoothstep(.15,2.4,x-B.a*HM-s*pe));}so=mix(OM,1.,so);' +
    'float nl=max(dot(N,l),0.);float at=mix(1.,1./(1.+pow(di/(R.x*.62),2.)),.72);' +
    'float g=A.a;float sp;if(AN>.5){float t=(A.b-.5)*6.2832;vec3 tg=normalize(vec3(cos(t),sin(t),0.)+N*(texture(tb,uv).a-.5)*.25);float th=dot(tg,H);sp=pow(sqrt(max(0.,1.-th*th)),mix(60.,150.,g))*g*1.15;}else sp=pow(max(dot(N,H),0.),mix(14.,60.,g))*g*1.6;' +
    'vec3 lc=vec3(1.,.95,.87)*3.05*IN;vec3 am=vec3(.30,.33,.38)*AM;vec3 c=al*(am*(.6+.4*N.z)+lc*nl*so*at)+lc*sp*so*at*mix(vec3(.10),al*1.2+.05,step(.9,AN))*(.35+nl);' +
    'NEON c*=mix(.10,1.,ON);c=c/(1.+c*.16);c=pow(max(c,0.),vec3(.4545));vec2 b=uv-.5;c*=1.-.34*dot(b,b)*1.5;c+=(h1(gl_FragCoord.xy)-.5)*.022;o=vec4(c,1.);}';
  var LUMN = 'float D1=hh;float vi=.93+.07*sin(T*31.)*sin(T*7.3)*step(.985,sin(T*.9));float on=smoothstep(.15,1.,ON)*vi;' +
    'float ex=max(-D1,0.);vec3 G=AC*1.25+.02;c=al*vec3(.10,.11,.15);c+=al*G*on*(5.2*exp(-ex/26.)+2.4*exp(-ex/95.))*(.35+.65*N.z)*(.75+.5*dot(N.xy,vec2(.3,-.5)));' +
    'float tu=smoothstep(-.9,.7,D1);float co=smoothstep(1.5,9.,D1);vec3 tc=mix(G*1.5,vec3(1.35,1.28,1.20),co*.82);c=mix(c,mix(vec3(.10),tc,on),tu);c+=G*on*.32*exp(-ex/9.);';
  /* lumière : hauteur, intensité, ambiance, échelle de relief, fibres */
var LUX = { farine: [170, .98, .46, 16, 0, .35, 2.1], bois: [170, 1.12, .5, 20, 0, .3, 2.], metal: [280, .62, .5, 14, 1, .3, 1.5], cheveux: [280, 1.05, .6, 16, 1, .4, 1.5], sable: [150, .92, .45, 12, 0, .35, 2.2], nappe: [230, .80, .55, 200, 0, .45, 1.7], herbe: [260, 1.75, 1., 20, 0, .3, 1.4], ardoise: [220, 1.15, .7, 12, 0, .4, 1.9], neon: [300, 1, .5, 16, 0, .4, 1.25], papier: [150, .95, .55, 14, 0, .35, 2.3] };

  function lin(x) { return x.map(function (v) { v /= 255; return Math.pow(v, 2.2).toFixed(4); }).join(','); }
  function rvb(c, def) { var x = String(c || def).replace('#', ''); if (!/^[0-9a-f]{6}$/i.test(x)) x = def.replace('#', ''); return [0, 2, 4].map(function (i) { return parseInt(x.substr(i, 2), 16); }); }

  /* distance exacte au bord (Felzenszwalb), en pixels du masque */
  function dt(f, w, h) {
    var n = Math.max(w, h), v = new Int32Array(n), z = new Float32Array(n + 1), a = new Float32Array(n), b = new Float32Array(n), INF = 1e20;
    function un(len) { var k = 0; v[0] = 0; z[0] = -INF; z[1] = INF; for (var q = 1; q < len; q++) { var s; do { var r = v[k]; s = (a[q] + q * q - a[r] - r * r) / (2 * q - 2 * r); } while (s <= z[k] && --k > -1); k++; v[k] = q; z[k] = s; z[k + 1] = INF; } k = 0; for (q = 0; q < len; q++) { while (z[k + 1] < q) k++; var d = q - v[k]; b[q] = d * d + a[v[k]]; } }
    for (var x = 0; x < w; x++) { for (var y = 0; y < h; y++) a[y] = f[y * w + x]; un(h); for (y = 0; y < h; y++) f[y * w + x] = b[y]; }
    for (y = 0; y < h; y++) { for (x = 0; x < w; x++) a[x] = f[y * w + x]; un(w); for (x = 0; x < w; x++) f[y * w + x] = b[x]; }
  }
  /* le nom sur une à quatre lignes, à la plus grande taille qui tient */
  function composer(cx, nom, fam, fab, W, H, mx, my) {
    var mots = nom.split(/\s+/).filter(Boolean), best = null, LW = W - 2 * mx, LH = H - 2 * my;
    function largeur(t) { return cx.measureText(t).width + fab[2] * 100 * (t.length - 1); }
    cx.font = '100px ' + fam;
    var n = mots.length, max = Math.min(4, n);
    (function ess(i, lignes) {
      if (i === n) {
        if (lignes.length > max) return;
        var w = Math.max.apply(null, lignes.map(largeur)), s = Math.min(LW / w, LH / (100 * (fab[0] * (lignes.length - 1) + .92))) , petits = lignes.filter(function (l) { return /^(de|du|des|la|le|les|et|à|au|aux|en|d|l)$/i.test(l) || / (de|du|des|la|le|les|et|à|au|aux|en|&)$/i.test(l); }).length;
        var note = s * (1 - .16 * petits) * (1 - .03 * lignes.length); if (!best || note > best.n) best = { n: note, s: s, l: lignes }; return;
      }
      for (var j = i + 1; j <= n; j++) ess(j, lignes.concat([mots.slice(i, j).join(' ')]));
    })(0, []);
    var px = Math.min(best.s * 100, H * .62), hl = fab[0] * px, haut = (H - hl * (best.l.length - 1)) / 2;
    cx.font = px + 'px ' + fam; cx.textBaseline = 'alphabetic'; cx.fillStyle = '#fff';
    var m = cx.measureText('Hx'), asc = m.actualBoundingBoxAscent || px * .72;
    best.l.forEach(function (t, i) {
      var esp = fab[2] * px, w = cx.measureText(t).width + esp * (t.length - 1), x = (W - w) / 2, y = haut + i * hl + asc / 2;
      if (Math.abs(esp) < .01) { cx.fillText(t, x, y); return; }
      for (var k = 0; k < t.length; k++) { cx.fillText(t[k], x + cx.measureText(t.slice(0, k + 1)).width - cx.measureText(t[k]).width + esp * k, y); }
    });
  }
  function charger(m, base) {
    if (!document.fonts || !window.FontFace) return Promise.resolve();
    var f = new FontFace('Matiere ' + m, 'url(' + base + 'f/m-' + m + '.woff2)');
    return f.load().then(function (x) { document.fonts.add(x); }, function () { });
  }

  function creer(cadre, o) {
    var m = MAT[o.matiere] || o.matiere === 'eau' ? o.matiere : 'papier', fab = FAB[m];
    var cv = document.createElement('canvas'), gl = cv.getContext('webgl2', { antialias: false, alpha: false, powerPreference: 'low-power' });
    if (!gl) return null;
    cv.setAttribute('aria-hidden', 'true'); cv.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;display:block'; cadre.appendChild(cv);
    var calme = matchMedia('(prefers-reduced-motion: reduce)').matches, base = o.base || '', nom = o.nom, mort = false, pret = false, W = 0, H = 0, D = 1, ec = 1, montre = false, raf = 0, vu = true, naiss = 0, sale = true;
    var AC = lin(rvb(o.accent, '#c8863a')), FO = lin(rvb(o.fond, '#1d1a16')), CL = lin(rvb(o.clair, '#f1ebe1')), gr = (o.graine || 7) % 97;
    var TETE = '#version 300 es\n' + COMMUN + 'in vec2 uv;uniform vec2 R;uniform float D,ON,PU;uniform sampler2D sd;\n#define AC vec3(' + AC + ')\n#define FO vec3(' + FO + ')\n#define CL vec3(' + CL + ')\n#define F1 ' + (o.fleurs ? '1.' : '0.') + '\n#define S vec2(' + (gr * 1.37).toFixed(2) + ',' + (gr * .61).toFixed(2) + ')\n';
    var VS = '#version 300 es\nin vec2 q;out vec2 uv;void main(){uv=q*.5+.5;gl_Position=vec4(q,0,1);}';
    function prog(fs) {
      var p = gl.createProgram();
      [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, fs]].forEach(function (x) { var s = gl.createShader(x[0]); gl.shaderSource(s, x[1]); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); gl.attachShader(p, s); });
      gl.bindAttribLocation(p, 0, 'q'); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error('lien');
      var u = {}; return { p: p, u: function (n) { return n in u ? u[n] : (u[n] = gl.getUniformLocation(p, n)); } };
    }
    var pc, pl, L = LUX[m];
    try {
      if (m === 'eau') pl = prog(TETE + 'out vec4 o;' + EAU);
      else {
        pc = prog(TETE + 'layout(location=0) out vec4 oa;layout(location=1) out vec4 ob;\n' + MAT[m] +
          '\nvoid main(){vec2 P=vec2(uv.x,1.-uv.y)*R;float h,g,a,hx,hy,g2,a2;vec3 c,c2;mat(P,texture(sd,P/R).r,h,c,g,a);vec2 X=P+vec2(1,0),Y=P+vec2(0,1);mat(X,texture(sd,X/R).r,hx,c2,g2,a2);mat(Y,texture(sd,Y/R).r,hy,c2,g2,a2);' +
          'vec3 N=normalize(vec3(h-hx,h-hy,1.5));oa=vec4(N.xy*.5+.5,a/6.2832+.5,g);ob=vec4(sqrt(clamp(c,0.,1.)),clamp(h/' + L[3].toFixed(1) + '+' + (m === 'nappe' ? '0.' : '.5') + ',0.,1.));}');
        pl = prog(TETE + 'out vec4 o;\n#define LZ ' + L[0].toFixed(1) + '\n#define IN ' + L[1].toFixed(3) + '\n#define AM ' + L[2].toFixed(3) + '\n#define HM ' + L[3].toFixed(1) + '\n#define AN ' + L[4].toFixed(1) + '\n#define RA ' + (L[6] || 1.25).toFixed(2) + '\n#define OM ' + L[5].toFixed(2) + '\n' + LUM.replace('NEON', m === 'neon' ? LUMN : ''));
      }
    } catch (e) { if (window.console) console.warn('matière', m, e.message); cv.remove(); return null; }
    var buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    var fin16 = gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float');
    function tex(lin) { var t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(function (x) { gl.texParameteri(gl.TEXTURE_2D, x[0], x[1]); }); return t; }
    var ts = tex(), ta, tb, fbo;
    if (pc) { ta = tex(); tb = tex(); fbo = gl.createFramebuffer(); }
    var mq = document.createElement('canvas'), cx = mq.getContext('2d', { willReadFrequently: true });
    function lettres() {
      var k = Math.min(1.25, 1100 / W), w = Math.round(W * k), h = Math.round(H * k); mq.width = w; mq.height = h; cx.fillStyle = '#000'; cx.fillRect(0, 0, w, h);
      var mx = Math.max(26, W * .065) * k, my = Math.max(30, H * .13) * k; if (m === 'papier') { mx += 14 * k; my += 6 * k; }
      composer(cx, fab[1] ? nom.toUpperCase() : nom, '"Matiere ' + m + '",Georgia,serif', fab, w, h, mx, my);
      var px = cx.getImageData(0, 0, w, h).data, n = w * h, a = new Float32Array(n), b = new Float32Array(n), i;
      for (i = 0; i < n; i++) { var v = px[i * 4] / 255; a[i] = v >= 1 ? 0 : v <= 0 ? 1e20 : Math.pow(Math.max(0, .5 - v), 2); b[i] = v <= 0 ? 0 : v >= 1 ? 1e20 : Math.pow(Math.max(0, v - .5), 2); }
      dt(a, w, h); dt(b, w, h);
      for (i = 0; i < n; i++) a[i] = (Math.sqrt(b[i]) - Math.sqrt(a[i])) / k / ec;
      gl.bindTexture(gl.TEXTURE_2D, ts); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1); gl.texImage2D(gl.TEXTURE_2D, 0, gl.R16F, w, h, 0, gl.RED, gl.FLOAT, a);
    }
    function commun(p) { gl.useProgram(p.p); gl.uniform2f(p.u('R'), W / ec, H / ec); gl.uniform1f(p.u('D'), D * ec); gl.uniform1i(p.u('sd'), 0); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, ts); }
    function cuire() {
      sale = false; lettres(); if (!pc) return;
      gl.bindFramebuffer(gl.FRAMEBUFFER, fbo);
      [ta, tb].forEach(function (t, i) { gl.bindTexture(gl.TEXTURE_2D, t); if (fin16) gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA16F, cv.width, cv.height, 0, gl.RGBA, gl.HALF_FLOAT, null); else gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, cv.width, cv.height, 0, gl.RGBA, gl.UNSIGNED_BYTE, null); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0 + i, gl.TEXTURE_2D, t, 0); });
      gl.drawBuffers([gl.COLOR_ATTACHMENT0, gl.COLOR_ATTACHMENT1]); if (fin16 && gl.checkFramebufferStatus(gl.FRAMEBUFFER) !== gl.FRAMEBUFFER_COMPLETE) { fin16 = null; return cuire(); } gl.viewport(0, 0, cv.width, cv.height); commun(pc); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    }
    var but = null, pos = null, pousse = 0, dern = 0, t0 = performance.now();
    function image(now) {
      raf = 0; if (mort || !pret || !W) return;
      if (!vu) return;
      if (now - dern < 30 && !calme) { raf = requestAnimationFrame(image); return; }
      dern = now; if (sale) cuire(); if (!naiss) naiss = now;
      var t = calme ? 4 : (now - t0) / 1000, on = calme ? 1 : Math.min(1, (now - naiss) / 1100); on = 1 - Math.pow(1 - on, 3);
      // sans pointeur, la lumière va et vient lentement au-dessus de la matière
      var c = but || [W * (.24 + .20 * Math.sin(t * .42)), H * (.02 + .07 * Math.cos(t * .33))];
      if (!but && on < 1) c = [c[0] - (1 - on) * W * .5, c[1]];
      if (!pos) pos = c.slice(); pos[0] += (c[0] - pos[0]) * (but ? .14 : .06); pos[1] += (c[1] - pos[1]) * (but ? .14 : .06); pousse *= .965;
      gl.viewport(0, 0, cv.width, cv.height); commun(pl); gl.uniform1f(pl.u('ON'), on); gl.uniform1f(pl.u('PU'), m === 'eau' ? pousse : 0); gl.uniform2f(pl.u('M'), pos[0] / ec, pos[1] / ec); gl.uniform1f(pl.u('T'), t);
      if (pc) { gl.uniform1i(pl.u('ta'), 1); gl.uniform1i(pl.u('tb'), 2); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, ta); gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, tb); }
      gl.drawArrays(gl.TRIANGLES, 0, 3);
      if (!montre) { montre = true; if (o.vu) o.vu(); }
      if (!calme) raf = requestAnimationFrame(image);
    }
    function lancer() { if (!raf && !mort) raf = requestAnimationFrame(image); }
    function taille() {
      var w = cadre.clientWidth, h = cadre.clientHeight; if (w < 80 || h < 80 || (w === W && h === H)) return;
      W = w; H = h; ec = Math.max(.6, Math.min(1, w / 860)); D = o.nettete || Math.max(1.5, Math.min(window.devicePixelRatio || 1, 2)); while (W * D * H * D > 2.4e6 && D > 1) D -= .1;
      cv.width = Math.round(W * D); cv.height = Math.round(H * D); sale = true; lancer();
    }
    var ob = new ResizeObserver(taille); ob.observe(cadre); taille();
    var io = new IntersectionObserver(function (e) { vu = e[e.length - 1].isIntersecting; if (vu) lancer(); }); io.observe(cadre);
    charger(m, base).then(function () { pret = true; sale = true; lancer(); });
    function pointeur(x, y) { if (x == null) { but = null; return; } but = [x * W, y * H]; pousse = Math.min(1, pousse + .12); lancer(); }
    return {
      matiere: m, toile: cv, pointeur: pointeur,
      nom: function (n) { if (n === nom) return; nom = n; sale = true; lancer(); },
      fin: function () { mort = true; ob.disconnect(); io.disconnect(); var x = gl.getExtension('WEBGL_lose_context'); if (x) x.loseContext(); cv.remove(); }
    };
  }
  /* teintes par défaut de chaque matière : fond, clair, puis un ou plusieurs accents (le logo, s'il est fourni, passe devant) */
  var TONS = {
    farine: ['#2a1c12', '#f3ece0', '#b5652b'], bois: ['#2b1a10', '#f2eadd', '#a8622e'], metal: ['#15181b', '#eceeed', '#e4672c', '#e0b01e', '#3f7fe0'],
    cheveux: ['#1d120d', '#f4ece4', '#c98a55', '#b5583f'], sable: ['#3a2a20', '#f3ecdf', '#a5694a', '#6f8466'], eau: ['#0e2c38', '#ecf5f5', '#157a93'],
    nappe: ['#221a17', '#f7f1e6', '#b4362c', '#2f5d8a', '#3d6b47'], herbe: ['#14261a', '#f1f3e8', '#cf4f78', '#dd7f2c'], ardoise: ['#1a2024', '#eef0ee', '#c8552f'],
    neon: ['#17101c', '#f3eef2', '#ff5a4a', '#33b6ff', '#ff4fa0'], papier: ['#1b2a4a', '#f3eee3', '#b0782c', '#a8432f']
  };
  function tons(m, graine) { var t = TONS[m] || TONS.papier; return { fond: t[0], clair: t[1], accent: t[2 + (graine || 0) % (t.length - 2)] }; }
  function possible() { try { return !!(window.WebGL2RenderingContext && window.ResizeObserver && document.createElement('canvas').getContext('webgl2')); } catch (e) { return false; } }
  window.Matiere = { pour: pour, creer: creer, tons: tons, possible: possible };
})();

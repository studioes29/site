// Pose un objet imprimé dans une lumière mesurée sur photo. x à droite, y vers le bas, z vers le haut (cm).
#include <math.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
typedef struct{float tx,ty,c,s,z0,H;int cu0,ncu,cap0,ncap;float x0,x1,zm,ray;}Obj;
typedef struct{int p0,n,texF,texB,mat;float x0,x1,z0,z1,uoff,ulen;}Cur; // mat 0 page 1 tranche 2 feuillet en vol
typedef struct{float x0,x1;int n,o;float ns;}Cap;
typedef struct{int w,h;const uint8_t*d;}Tex;
typedef struct{float C[3],M[9],lens,foc;int W,H,spp,nl,na;float L[3],lr;float A,sun[3],sky[3],tab[3];float Hw[9],la[6];int pw,ph;const float*S,*G;int gw,gh;float gs;int gmode;float gain;
 int nobj;const Obj*o;const Cur*cu;const Cap*cap;const float*px,*pz,*pu,*nx,*nz,*cl,*ch;const Tex*tx;float ks,rough,trans;int seed;}Sc;
static float LUT[256];
typedef struct{float t;int ob,cu,seg,cap;float s,y;}Hit;
static inline uint32_t R(uint32_t*s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;return*s=x;}
static inline float U(uint32_t*s){return(R(s)>>8)*(1.f/16777216);}
static int trace(const Sc*c,const float*ro,const float*rd,float tmax,Hit*h,int any,int self){
 h->t=tmax;h->ob=-1;float tt[512];
 for(int i=0;i<c->nobj;i++){const Obj*o=&c->o[i];
  float X=ro[0]-o->tx,Y=ro[1]-o->ty,ox=o->c*X+o->s*Y,oy=-o->s*X+o->c*Y,oz=ro[2]-o->z0,dx=o->c*rd[0]+o->s*rd[1],dy=-o->s*rd[0]+o->c*rd[1],dz=rd[2];
  float ix=1/(fabsf(dx)<1e-7f?1e-7f:dx),iy=1/(fabsf(dy)<1e-7f?1e-7f:dy),iz=1/(fabsf(dz)<1e-7f?1e-7f:dz);
  float a=(o->x0-ox)*ix,b=(o->x1-ox)*ix,t0=fminf(a,b),t1=fmaxf(a,b);a=(0-oy)*iy;b=(o->H-oy)*iy;t0=fmaxf(t0,fminf(a,b));t1=fminf(t1,fmaxf(a,b));a=(-.01f-oz)*iz;b=(o->zm-oz)*iz;t0=fmaxf(t0,fminf(a,b));t1=fminf(t1,fmaxf(a,b));
  if(t1<0||t0>t1||t0>h->t)continue;
  for(int k=o->cu0;k<o->cu0+o->ncu;k++){const Cur*u=&c->cu[k];
   a=(u->x0-ox)*ix;b=(u->x1-ox)*ix;t0=fminf(a,b);t1=fmaxf(a,b);a=(u->z0-oz)*iz;b=(u->z1-oz)*iz;t0=fmaxf(t0,fminf(a,b));t1=fminf(t1,fmaxf(a,b));if(t1<0||t0>t1||t0>h->t)continue;
   const float*px=c->px+u->p0,*pz=c->pz+u->p0;int n=u->n-1;float H=o->H,lim=h->t;
   for(int j=0;j<n;j++){float ex=px[j+1]-px[j],ez=pz[j+1]-pz[j],ax=px[j]-ox,az=pz[j]-oz,d=1/(dx*ez-dz*ex),t=(ax*ez-az*ex)*d,s=(ax*dz-az*dx)*d,y=oy+t*dy;
    int ok=(t>1e-4f)&(t<lim)&(s>=-1e-3f)&(s<=1.001f)&(y>=0)&(y<=H);tt[j]=ok?t:1e9f;}
   float m=1e9f;for(int j=0;j<n;j++)m=tt[j]<m?tt[j]:m;
   if(m<h->t){if(o->ray>0){float xx=ox+m*dx,yy=oy+m*dy,r=o->ray,ax=xx<o->x0+r?o->x0+r-xx:xx>o->x1-r?xx-o->x1+r:0,ay=yy<r?r-yy:yy>H-r?yy-H+r:0;if(ax>0&&ay>0&&ax*ax+ay*ay>r*r)continue;}if(any){h->t=m;h->ob=i;return 1;}int j=0;while(tt[j]!=m)j++;float ex=px[j+1]-px[j],ez=pz[j+1]-pz[j],ax=px[j]-ox,az=pz[j]-oz;h->s=fminf(1,fmaxf(0,(ax*dz-az*dx)/(dx*ez-dz*ex)));h->t=m;h->ob=i;h->cu=k;h->seg=j;h->cap=-1;h->y=oy+m*dy;}}
  if(!any)for(int q=0;q<2;q++){float yy=q?o->H:0,t=(yy-oy)*iy;if(t<1e-4f||t>=h->t)continue;float x=ox+t*dx,z=oz+t*dz;
   for(int k=o->cap0;k<o->cap0+o->ncap;k++){const Cap*p=&c->cap[k];if(x<p->x0||x>p->x1)continue;float f=(x-p->x0)/(p->x1-p->x0)*(p->n-1);int j=(int)f;if(j>p->n-2)j=p->n-2;f-=j;float a=c->cl[p->o+j]*(1-f)+c->cl[p->o+j+1]*f,b=c->ch[p->o+j]*(1-f)+c->ch[p->o+j+1]*f;
    if(z>=a&&z<=b){h->t=t;h->ob=i;h->cap=k;h->seg=q;h->s=(z-a)/(b-a+1e-6f);h->y=x;}}}
 }
 return h->ob>=0;}
static inline void tex(const Tex*t,float u,float v,float*o){float x=u*t->w-.5f,y=v*t->h-.5f;x=x<0?0:x>t->w-1.001f?t->w-1.001f:x;y=y<0?0:y>t->h-1.001f?t->h-1.001f:y;int i=x,j=y;float f=x-i,g=y-j;const uint8_t*p=t->d+3*(j*t->w+i),*q=p+3*t->w;
 for(int k=0;k<3;k++)o[k]=(LUT[p[k]]*(1-f)+LUT[p[k+3]]*f)*(1-g)+(LUT[q[k]]*(1-f)+LUT[q[k+3]]*f)*g;}
static inline void l2p(const Sc*c,float x,float y,float*u,float*v){float X=c->la[0]*x+c->la[1]*y+c->la[2],Y=c->la[3]*x+c->la[4]*y+c->la[5];const float*h=c->Hw;float w=h[6]*X+h[7]*Y+h[8];*u=(h[0]*X+h[1]*Y+h[2])/w;*v=(h[3]*X+h[4]*Y+h[5])/w;}
static inline float bil(const float*a,int w,int h,float x,float y){x=x<0?0:x>w-1.01f?w-1.01f:x;y=y<0?0:y>h-1.01f?h-1.01f:y;int i=x,j=y;float f=x-i,g=y-j;const float*p=a+j*w+i;return(p[0]*(1-f)+p[1]*f)*(1-g)+(p[w]*(1-f)+p[w+1]*f)*g;}
// éclairement direct d'un point : on suit le rayon de la lampe jusqu'au plan de la table, où la lumière a été mesurée
static inline float direct(const Sc*c,const float*p){float k=c->L[2]/(c->L[2]-p[2]),x=c->L[0]+(p[0]-c->L[0])*k,y=c->L[1]+(p[1]-c->L[1])*k,u,v;l2p(c,x,y,&u,&v);float d=bil(c->S,c->pw,c->ph,u,v)-c->A;return(d>0?d:0)*c->gain;}
static float tgrain(const Sc*c,const float*p){if(c->gmode==0){float u,v;l2p(c,p[0],p[1],&u,&v);return bil(c->G,c->gw,c->gh,u,v);}
 float x=fmodf(p[0]*c->gs+1e4f*c->gw*2,2*c->gw),y=fmodf(p[1]*c->gs+1e4f*c->gh*2,2*c->gh);if(x>=c->gw)x=2*c->gw-x;if(y>=c->gh)y=2*c->gh-y;return bil(c->G,c->gw,c->gh,x,y);}
static void surf(const Sc*c,const Hit*h,const float*rd,float*n,float*al,float*bk,int*mat){const Obj*o=&c->o[h->ob];float ln[3];bk[0]=bk[1]=bk[2]=0;
 if(h->cap>=0){float f=h->s*c->cap[h->cap].ns;f-=floorf(f);float v=.80f-.30f*powf(fabsf(2*f-1),4);al[0]=v;al[1]=v*.985f;al[2]=v*.955f;ln[0]=0;ln[1]=h->seg?1:-1;ln[2]=0;*mat=1;}
 else{const Cur*u=&c->cu[h->cu];int j=u->p0+h->seg;float s=h->s;ln[0]=c->nx[j]*(1-s)+c->nx[j+1]*s;ln[2]=c->nz[j]*(1-s)+c->nz[j+1]*s;ln[1]=0;float U_=c->pu[j]*(1-s)+c->pu[j+1]*s,V=h->y/o->H;*mat=u->mat;
  float dx=o->c*rd[0]+o->s*rd[1];int fr=dx*ln[0]+rd[2]*ln[2]<0;
  if(u->mat==1){float f=U_*u->ulen;f-=floorf(f);float v=.80f-.30f*powf(fabsf(2*f-1),4);al[0]=v;al[1]=v*.985f;al[2]=v*.955f;}
  else{int a=fr?u->texF:u->texB,b=fr?u->texB:u->texF;U_=u->uoff+U_*u->ulen;tex(&c->tx[a],fr?U_:1-U_,V,al);if(u->mat==2)tex(&c->tx[b],fr?1-U_:U_,V,bk);for(int k=0;k<3;k++)al[k]=.02f*fminf(1,c->ks/.3f)+.90f*al[k];}}
 n[0]=o->c*ln[0]-o->s*ln[1];n[1]=o->s*ln[0]+o->c*ln[1];n[2]=ln[2];float l=1/sqrtf(n[0]*n[0]+n[1]*n[1]+n[2]*n[2]);if((n[0]*rd[0]+n[1]*rd[1]+n[2]*rd[2])>0)l=-l;for(int k=0;k<3;k++)n[k]*=l;}
static float ombre(const Sc*c,const float*p,const float*n,float sg,uint32_t*rs,float*ld,int i,int N,float r0){ // un tirage sur le disque de la lampe
 float a=6.2831853f*((i+r0)/N+U(rs)*.12f),r=c->lr*sqrtf((((i*7)%N)+U(rs))/N);float d[3]={c->L[0]-p[0],c->L[1]-p[1],c->L[2]-p[2]};float D=sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]);for(int k=0;k<3;k++)d[k]/=D;
 float hx=-d[1],hy=d[0],hl=1/sqrtf(hx*hx+hy*hy+1e-9f);hx*=hl;hy*=hl;float vx=-d[2]*hy,vy=d[2]*hx,vz=d[0]*hy-d[1]*hx;float ca=cosf(a)*r,sa=sinf(a)*r;ld[0]=d[0]+hx*ca+vx*sa;ld[1]=d[1]+hy*ca+vy*sa;ld[2]=d[2]+vz*sa;
 float o[3]={p[0]+n[0]*sg*.012f,p[1]+n[1]*sg*.012f,p[2]+n[2]*sg*.012f};Hit h;return trace(c,o,ld,1e6f,&h,1,-1)?0:1;}
void rend(const Sc*c,int y0,int y1,float*out,float*amb,float*gb){for(int i=0;i<256;i++){float x=i/255.f;LUT[i]=x<=.04045f?x/12.92f:powf((x+.055f)/1.055f,2.4f);}
 int sq=(int)(sqrtf(c->spp)+.5f);
 for(int y=y0;y<y1;y++)for(int x=0;x<c->W;x++){uint32_t rs=(uint32_t)(y*c->W+x)*2654435761u^(c->seed*7919u+77u);if(!rs)rs=1;R(&rs);R(&rs);float O[3]={0,0,0},Am[3]={0,0,0},Al[3]={0,0,0},gn[3]={0,0,0},gz=0,gi=0;
  for(int sp=0;sp<c->spp;sp++){float jx=(sp%sq+U(&rs))/sq,jy=(sp/sq+U(&rs))/((c->spp+sq-1)/sq);float X=x+jx,Y=y+jy,ro[3],rd[3];
   for(int k=0;k<3;k++){ro[k]=c->C[k];rd[k]=c->M[3*k]*X+c->M[3*k+1]*Y+c->M[3*k+2];}
   float l=1/sqrtf(rd[0]*rd[0]+rd[1]*rd[1]+rd[2]*rd[2]);for(int k=0;k<3;k++)rd[k]*=l;
   if(c->lens>0){float f=c->foc,a=6.2831853f*U(&rs),r=c->lens*sqrtf(U(&rs));float hx=-rd[1],hy=rd[0],hl=1/sqrtf(hx*hx+hy*hy+1e-9f);hx*=hl;hy*=hl;float w[3]={-rd[2]*hy,rd[2]*hx,rd[0]*hy-rd[1]*hx};float q[3],e[3]={(hx*cosf(a)+w[0]*sinf(a))*r,(hy*cosf(a)+w[1]*sinf(a))*r,w[2]*sinf(a)*r};for(int k=0;k<3;k++){q[k]=ro[k]+rd[k]*f;ro[k]+=e[k];rd[k]=q[k]-ro[k];}l=1/sqrtf(rd[0]*rd[0]+rd[1]*rd[1]+rd[2]*rd[2]);for(int k=0;k<3;k++)rd[k]*=l;}
   Hit h;float tp=-ro[2]/rd[2];float p[3],n[3]={0,0,1},al[3],bk[3]={0,0,0};int mat=-1,id=0;
   if(trace(c,ro,rd,tp,&h,0,-1)){surf(c,&h,rd,n,al,bk,&mat);id=1+h.ob*64+(h.cap>=0?60:h.cu-c->o[h.ob].cu0);}
   else{h.t=tp;float q[3];for(int k=0;k<3;k++)q[k]=ro[k]+rd[k]*tp;float g=tgrain(c,q);for(int k=0;k<3;k++)al[k]=c->tab[k]*g;}
   for(int k=0;k<3;k++)p[k]=ro[k]+rd[k]*h.t;if(mat<0)p[2]=0;
   if(mat==3)for(int k=0;k<3;k++){float e=(al[k]-.02f)/.90f;if(e<0)e=0;O[k]+=.70f*e;al[k]=.006f+.16f*e;} // écran allumé : il éclaire de lui-même, la vitre garde un peu de la lumière de la fenêtre
   // direct
   float D=direct(c,p),E=0,T=0,Sp=0;float lz=0;{float dx=c->L[0]-p[0],dy=c->L[1]-p[1],dz=c->L[2]-p[2];lz=dz/sqrtf(dx*dx+dy*dy+dz*dz);}
   if(D>0){float r0=U(&rs);for(int i=0;i<c->nl;i++){float ld[3];float dx=c->L[0]-p[0],dy=c->L[1]-p[1],dz=c->L[2]-p[2];float nl=(n[0]*dx+n[1]*dy+n[2]*dz)/sqrtf(dx*dx+dy*dy+dz*dz);if(nl<=0&&mat!=2)break;float v=ombre(c,p,n,nl>0?1:-1,&rs,ld,i,c->nl,r0);if(v==0)continue;
     if(nl>0){E+=nl/lz;if(mat==0||mat>=2){float hv[3]={ld[0]-rd[0],ld[1]-rd[1],ld[2]-rd[2]};float q=1/sqrtf(hv[0]*hv[0]+hv[1]*hv[1]+hv[2]*hv[2]);float nh=(n[0]*hv[0]+n[1]*hv[1]+n[2]*hv[2])*q,vh=-(rd[0]*hv[0]+rd[1]*hv[1]+rd[2]*hv[2])*q;float a2=c->rough*c->rough;a2*=a2;float dd=nh*nh*(a2-1)+1;float nv=-(n[0]*rd[0]+n[1]*rd[1]+n[2]*rd[2]);float F=.04f+.96f*powf(1-vh,5);Sp+=F*a2/(dd*dd)/(4*(nv>.15f?nv:.15f))/lz;}}
     else T+=-nl/lz;}E/=c->nl;T/=c->nl;Sp/=c->nl;}
   // ambiante : ciel de la pièce + lumière renvoyée par la table et les pages
   float a[3]={0,0,0};float t1[3]={n[2],0,-n[0]};if(fabsf(n[1])>.9f){t1[0]=1;t1[1]=0;t1[2]=0;}float q=1/sqrtf(t1[0]*t1[0]+t1[1]*t1[1]+t1[2]*t1[2]+1e-9f);for(int k=0;k<3;k++)t1[k]*=q;float t2[3]={n[1]*t1[2]-n[2]*t1[1],n[2]*t1[0]-n[0]*t1[2],n[0]*t1[1]-n[1]*t1[0]};float r0=U(&rs);
   for(int i=0;i<c->na;i++){float u=(i+U(&rs))/c->na,f=6.2831853f*(r0+((sp*c->na+i)*.61803399f));float r=sqrtf(u),z=sqrtf(1-u),cf=cosf(f)*r,sf=sinf(f)*r;float d[3],o[3];for(int k=0;k<3;k++){d[k]=t1[k]*cf+t2[k]*sf+n[k]*z;o[k]=p[k]+n[k]*.012f;}
    Hit g;float tm=d[2]<-1e-4f?-o[2]/d[2]:1e6f;int hit=trace(c,o,d,tm,&g,0,-1);
    if(!hit&&d[2]>=0){float w=.80f+.4f*d[2];for(int k=0;k<3;k++)a[k]+=c->sky[k]*c->A*w;}
    else{float q2[3],ga[3],gn_[3]={0,0,1},gb_[3];int gm=0;for(int k=0;k<3;k++)q2[k]=o[k]+d[k]*(hit?g.t:tm);if(hit)surf(c,&g,d,gn_,ga,gb_,&gm);else{q2[2]=0;for(int k=0;k<3;k++)ga[k]=c->tab[k];}
     float e=0,dd=direct(c,q2);if(dd>0){float dx=c->L[0]-q2[0],dy=c->L[1]-q2[1],dz=c->L[2]-q2[2],m=1/sqrtf(dx*dx+dy*dy+dz*dz),nl=(gn_[0]*dx+gn_[1]*dy+gn_[2]*dz)*m;if(nl>0){float ld[3];e=dd*nl/(dz*m)*ombre(c,q2,gn_,1,&rs,ld,0,1,0);}}
     for(int k=0;k<3;k++)a[k]+=ga[k]*(c->sky[k]*c->A*.45f+c->sun[k]*e);}}
   for(int k=0;k<3;k++){a[k]/=c->na;O[k]+=c->sun[k]*D*(al[k]*E+c->trans*bk[k]*al[k]*T*1.0f+(mat==3?.10f:1.f)*c->ks*Sp);Am[k]+=a[k];Al[k]+=al[k];gn[k]+=n[k];}gz+=h.t;if(sp==0)gi=id;else if(gi!=id)gi=-1;}
  float w=1.f/c->spp;long i=(long)y*c->W+x;for(int k=0;k<3;k++){out[3*i+k]=O[k]*w;amb[3*i+k]=Am[k]*w;gb[8*i+k]=Al[k]*w;gb[8*i+3+k]=gn[k]*w;}gb[8*i+6]=gz*w;gb[8*i+7]=gi;}}
// lissage de la seule lumière ambiante (bruit de tirage), sans franchir les bords
void lisse(int W,int H,int r,const float*amb,const float*gb,float*o,int y0,int y1){for(int y=y0;y<y1;y++)for(int x=0;x<W;x++){long i=(long)y*W+x;const float*g=gb+8*i;float s=0,a[3]={0,0,0};
  for(int v=-r;v<=r;v++)for(int u=-r;u<=r;u++){int X=x+u,Y=y+v;if(X<0||Y<0||X>=W||Y>=H)continue;long j=(long)Y*W+X;const float*q=gb+8*j;if(q[7]!=g[7]&&(u||v))continue;float d=g[3]*q[3]+g[4]*q[4]+g[5]*q[5];if(d<.97f&&(u||v))continue;float w=1.f/(1+.5f*(u*u+v*v)/(float)(r));s+=w;for(int k=0;k<3;k++)a[k]+=w*amb[3*j+k];}
  for(int k=0;k<3;k++)o[3*i+k]=a[k]/s;}}

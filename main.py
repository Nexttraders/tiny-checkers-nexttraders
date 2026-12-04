import json,os,sys,urllib.request as r
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
Y=[];J=[]
for q in range(32):
 a=q>>2;b=(q&3)*2+(a&1);s=[-1]*4;j=[-1]*4
 for d,(x,y) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  c=a+x;e=b+y
  if 0<=c<8 and 0<=e<8:s[d]=c*4+(e>>1)
  c=a+2*x;e=b+2*y
  if 0<=c<8 and 0<=e<8:j[d]=c*4+(e>>1)
 Y.append(s);J.append(j)
A=[0,0,2,4,7,11,16,0];P=[[0]*32 for _ in range(2)]
for q in range(32):
 a=q>>2;b=(q&3)*2+(a&1);v=A[a]
 if 2<=a<=5 and 2<=b<=5:v+=3
 if b==0 or b==7:v-=1
 if a==0:v+=8 if b in(2,6) else 4 if b==4 else 0
 P[0][q]=v;c=min(b,7-b)+min(a,7-a);P[1][q]=3*c-6
def V(B,W,K,sd):
 m=0;p=0;z=B
 while z:
  x=z&-z;q=x.bit_length()-1;z^=x
  if K>>q&1:m+=175;p+=P[1][q]
  else:m+=100;p+=P[0][q]
 z=W
 while z:
  x=z&-z;q=x.bit_length()-1;z^=x
  if K>>q&1:m-=175;p-=P[1][31-q]
  else:m-=100;p-=P[0][31-q]
 n=(B|W).bit_count();s=m+p+m*(24-n)//96
 return s if sd==0 else -s
def C(sq,kg,oc,th,tk,st,sd,mo):
 f=0
 for d in range(4):
  if not kg and d//2!=sd:continue
  l=J[sq][d]
  if l<0 or oc>>l&1:continue
  mid=Y[sq][d]
  if not th>>mid&1:continue
  f=1;nk=tk|1<<mid
  if not kg and l>>2==7-7*sd:mo.append((st,l,nk,1))
  else:C(l,kg,oc&~(1<<mid),th&~(1<<mid),nk,st,sd,mo)
 if not f and tk:mo.append((st,sq,tk,0))
def G(B,W,K,sd):
 u=B if sd==0 else W;t=W if sd==0 else B;o=u|t;mo=[];z=u
 while z:
  x=z&-z;q=x.bit_length()-1;z^=x;C(q,K>>q&1,o^(1<<q),t,0,q,sd,mo)
 if mo:return list({(m[1],m[2]):m for m in mo}.values())
 z=u
 while z:
  x=z&-z;q=x.bit_length()-1;z^=x;kg=K>>q&1
  for d in range(4):
   if not kg and d//2!=sd:continue
   to=Y[q][d]
   if to>=0 and not o>>to&1:mo.append((q,to,0,1 if not kg and to>>2==7-7*sd else 0))
 return mo
def M(B,W,K,sd,mv,q):
 f,t,tk,cr=mv;kg=K>>f&1
 if sd==0:B2=(B^(1<<f))|(1<<t);W2=W&~tk
 else:W2=(W^(1<<f))|(1<<t);B2=B&~tk
 K2=K&~tk
 if kg:K2=(K2^(1<<f))|(1<<t)
 elif cr:K2|=1<<t
 return B2,W2,K2,1-sd,0 if tk else q+1
X=Exception
N=0;L=0;T={}
def S(B,W,K,sd,q,d,a,b,pl):
 global N;N+=1
 if N>=L:raise X
 if q>=40:return 0
 if d<=-6:return V(B,W,K,sd)
 mv=G(B,W,K,sd)
 if not mv:return -100000+pl
 if d<=0 and not mv[0][2]:return V(B,W,K,sd)
 if d<0:d=0
 k=(B,W,K,sd,q);e=T.get(k)
 if e and e[0]>=d:
  s=e[1]
  if e[2]==1:return s
  if e[2]==2 and s>=b:return s
  if e[2]==3 and s<=a:return s
 mv.sort(key=lambda m:(-m[2].bit_count(),-m[3]))
 if e and e[3] in mv:mv.insert(0,mv.pop(mv.index(e[3])))
 best=-100001;bm=mv[0];a0=a
 for i,m in enumerate(mv):
  B2,W2,K2,s2,q2=M(B,W,K,sd,m,q);r=d-1-(i>2 and d>2 and not m[2])
  s=-S(B2,W2,K2,s2,q2,r,-a-1,-a,pl+1)if i else -S(B2,W2,K2,s2,q2,d-1,-b,-a,pl+1)
  if i and s>a:s=-S(B2,W2,K2,s2,q2,d-1,-b,-a,pl+1)if s<b else s
  if s>best:best=s;bm=m
  if s>a:a=s
  if a>=b:break
 T[k]=(d,best,1 if best<=a0 else 2 if best>=b else 3,bm)
 return best
def R(pos,legal):
 f=pos.split();B=W=K=0
 for i,ch in enumerate(f[0]):
  if ch=='b':B|=1<<i
  elif ch=='B':B|=1<<i;K|=1<<i
  elif ch=='w':W|=1<<i
  elif ch=='W':W|=1<<i;K|=1<<i
 sd=0 if f[1]=='b' else 1;q=int(f[2]);rm=[]
 for st in legal:
  ph=[(int(st[i+1])-1)*4+((ord(st[i])-97)>>1) for i in range(0,len(st),2)];tk=0
  for i in range(len(ph)-1):
   for d in range(4):
    if J[ph[i]][d]==ph[i+1]:tk|=1<<Y[ph[i]][d]
  g=ph[0];t=ph[-1];cr=1 if not K>>g&1 and t>>2==7-7*sd else 0
  rm.append((g,t,tk,cr,st))
 if len(rm)==1:return rm[0][4]
 n=(B|W).bit_count();lim=11250 if n>=20 else 17500 if n>=14 else 25000 if n>=8 else 30000
 global N,L,T;N=0;L=lim;T={}
 for depth in range(1,10):
  try:
   res=[];a=-100001
   for m in rm:
    B2,W2,K2,s2,q2=M(B,W,K,sd,m[:4],q);s=-S(B2,W2,K2,s2,q2,depth-1,-100001,-a,1);res.append((s,m))
    if s>a:a=s
   res.sort(key=lambda x:-x[0]);rm=[m for _,m in res];best=rm[0]
  except X:break
 return best[4]
def post(p,b):
 q=r.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with r.urlopen(q) as x:return json.load(x)
 except Exception:sys.exit(p)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":R(g["position"],g["legal_moves"])})

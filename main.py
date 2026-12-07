import json,os,sys
from urllib.request import Request,urlopen
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
A=[0,0,2,4,7,11,16,0]
S=[];J=[];P=[0]*32;Q=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;st=[];ju=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;b=f+df
  st.append(a*4+(b-a%2)//2 if 0<=a<8 and 0<=b<8 else -1)
  a=r+2*dr;b=f+2*df
  ju.append(a*4+(b-a%2)//2 if 0<=a<8 and 0<=b<8 else -1)
 S.append(tuple(st));J.append(tuple(ju))
 m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 P[s]=m;Q[s]=3*(min(f,7-f)+min(r,7-r))-6
def post(p,b):
 q=Request(U+p,data=json.dumps(b).encode())
 try:
  with urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(f"{p}: {e}")
def sq(x):
 r=int(x[1])-1
 return r*4+(ord(x[0])-97-r%2)//2
def gen(B,W,K,side):
 us=B if side==0 else W
 th=W if side==0 else B
 oc=B|W;out=[];ps=[]
 b=us
 while b:
  x=b&-b;ps.append(x.bit_length()-1);b-=x
 def jp(a,s,kg,oc2,th2,tk):
  ds=(0,1,2,3) if kg else (0,1) if side==0 else (2,3)
  fd=False
  for d in ds:
   l=J[s][d]
   if l<0 or oc2>>l&1:continue
   m=S[s][d]
   if not th2>>m&1:continue
   fd=True
   if(side==0 and l>=28)or(side and l<4):out.append((a,l,tk|1<<m,1))
   else:jp(a,l,kg,oc2&~(1<<m),th2&~(1<<m),tk|1<<m)
  if not fd and tk:out.append((a,s,tk,0))
 for s in ps:jp(s,s,K>>s&1,oc&~(1<<s),th,0)
 if out:return out
 for s in ps:
  kg=K>>s&1
  ds=(0,1,2,3) if kg else (0,1) if side==0 else (2,3)
  for d in ds:
   t=S[s][d]
   if t>=0 and not oc>>t&1:
    out.append((s,t,0,(side==0 and t>=28)or(side and t<4)))
 return out
def ev(B,W,K,side):
 mt=ps=n=0
 for m,sg in((B,1),(W,-1)):
  while m:
   x=m&-m;s=x.bit_length()-1;m-=x;n+=1
   if K>>s&1:mt+=sg*130;ps+=sg*Q[31-s if sg<0 else s]
   else:mt+=sg*100;ps+=sg*P[31-s if sg<0 else s]
 tr=int(mt*(24-n)/96)
 sc=mt+ps+tr
 return sc if side==0 else -sc
T={};N=[0];H=[[0]*1024,[0]*1024]
class Ab(Exception):pass
def ap(B,W,K,side,mv):
 f,t,c,cr=mv;wk=K>>f&1
 if side==0:B=B&~(1<<f)|1<<t;W&=~c
 else:W=W&~(1<<f)|1<<t;B&=~c
 K=K&~c&~(1<<f)
 if wk or cr:K|=1<<t
 return B,W,K
def sr(B,W,K,side,q,d,al,be,pl):
 N[0]+=1
 if N[0]>8000:raise Ab
 if q>=40:return 0
 mv=gen(B,W,K,side)
 if not mv:return -100000+pl
 if d<=0 and not mv[0][2]:return ev(B,W,K,side)
 k=B|W<<32|K<<64|side<<96|q<<97
 e=T.get(k);bm=None
 if e and e[0]>=d:
  s=e[1]
  if e[2]==0 or(e[2]==1 and s>=be)or(e[2]==2 and s<=al):return s
  bm=e[3]
 mv.sort(key=lambda x:(x==bm,x[2].bit_count(),x[3],H[side][x[0]*32+x[1]]),reverse=True)
 bs=-100001;bm=mv[0];a0=al
 for m in mv:
  B2,W2,K2=ap(B,W,K,side,m)
  s=-sr(B2,W2,K2,1-side,0 if m[2] else q+1,d-1,-be,-al,pl+1)
  if s>bs:bs=s;bm=m
  if s>al:al=s
  if al>=be:
   if not m[2] and not m[3]:H[side][m[0]*32+m[1]]+=d*d
   break
 T[k]=(d,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def ch(B,W,K,side,q):
 mv=gen(B,W,K,side)
 if len(mv)==1:return mv[0]
 N[0]=0;best=mv[0];od=[(m,0) for m in mv]
 try:
  for d in range(1,13):
   al=-100001;cur=None;sc=[]
   for m,_ in od:
    B2,W2,K2=ap(B,W,K,side,m)
    s=-sr(B2,W2,K2,1-side,0 if m[2] else q+1,d-1,-100001,-al,1)
    sc.append((m,s))
    if s>al:al=s;cur=m
   best=cur;od=sorted(sc,key=lambda x:x[1],reverse=True)
   if al>=99900:break
 except Ab:pass
 return best
def mt(ms,f,t,c):
 for s in ms:
  pa=[sq(s[i:i+2]) for i in range(0,len(s),2)]
  if pa[0]!=f or pa[-1]!=t:continue
  if not c:return s
  cc=0;ok=True
  for a,b in zip(pa,pa[1:]):
   for d in range(4):
    if J[a][d]==b:cc|=1<<S[a][d];break
   else:ok=False
  if ok and cc==c:return s
 return ms[0]
def pr(p):
 a=p.split();B=W=K=0
 for i,ch in enumerate(a[0]):
  if ch!=".":
   if ch in"bB":B|=1<<i
   else:W|=1<<i
   if ch<"a":K|=1<<i
 return B,W,K,0 if a[1]=="b" else 1,int(a[2])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,side,q=pr(g["position"])
  mv=ch(B,W,K,side,q)
  g=post("/move",{"game":g["game"],"move":mt(g["legal_moves"],mv[0],mv[1],mv[2])})
print(g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)

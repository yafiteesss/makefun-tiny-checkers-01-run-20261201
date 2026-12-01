import json,os,urllib.request as R
U=os.getenv("MAKEFUN_ENV_URL")
def post(p,b):
 with R.urlopen(R.Request(U+p,json.dumps(b).encode()))as r:return json.load(r)
S=[-1]*128;MP=[0]*32;KP=[0]*32;AJ=[0]*32;FJ=[0]*64
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 MP[s]=(0,0,2,4,7,11,16,0)[r]+3*(1<r<6 and 1<f<6)-(f%7==0)+(0,0,8,0,4,0,8,0)[f]*(r==0)
 KP[s]=3*(min(f,7-f)+min(r,7-r))-6
 for d in range(4):
  r1=r+(1 if d<2 else-1);f1=f+(-1,1,-1,1)[d]
  if-1<r1<8 and-1<f1<8:
   m=r1*4+f1//2;S[s*4+d]=m;AJ[s]|=1<<m;FJ[s+(d>1)*32]|=1<<m
KV=200;MT=10**5;NB=15000
TT={};KL=[0]*128;HI=[0]*2048;ND=0;LM=0
A=[[100+x for x in MP],[KV+x for x in KP]]
def V(s,g,sd):return A[g][s]if not sd else-A[g][31-s]
def gen(b,w,k,sd):
 us=(b,w)[sd];th=(w,b)[sd];mv=[];sm=[];oc=b|w
 def jp(st,s,kg,oc,th,tk,ds):
  an=False
  for d in ds:
   m=S[s*4+d];l=S[m*4+d]if m>=0 else-1
   if l<0 or oc>>l&1 or not th>>m&1:continue
   an=True;t=tk|1<<m
   if not kg and(l>27 if not sd else l<4):mv.append((st|l<<5|1024,t))
   else:jp(st,l,kg,oc^1<<m,th^1<<m,t,ds)
  if not an and tk:mv.append((st|s<<5,tk))
 p=us
 while p:
  l=p&-p;p^=l;s=l.bit_length()-1;kg=k>>s&1;ds=range(4) if kg else range(sd*2,sd*2+2)
  aj=AJ[s] if kg else FJ[sd*32+s]
  if th&aj:jp(s,s,kg,oc^l,th,0,ds)
  dm=aj&~oc
  while dm:
   q=dm&-dm;dm^=q;t=q.bit_length()-1;sm.append((s|t<<5|(1024 if not kg and(t>27 if not sd else t<4)else 0),0))
 return mv or sm
def ap(b,w,k,ev,mt,sd,m,c):
 f=m&31;t=m>>5&31;cr=m>>10&1;bf=1<<f;bt=1<<t;wk=k>>f&1;sg=1-2*sd
 b,w=(b^bf|bt,w&~c)if not sd else(b&~c,w^bf|bt)
 ev+=-V(f,wk,sd)+V(t,wk|cr,sd)
 cc=c
 while cc:
  l=cc&-cc;cc^=l;q=l.bit_length()-1;ck=k>>q&1
  ev+=-V(q,ck,sd^1);mt+=sg*(100,KV)[ck]
 k2=k&~c^(bf if wk else 0)
 if wk|cr:k2|=bt
 if cr:mt+=sg*(KV-100)
 return b,w,k2,ev,mt
def ev0(p):
 b=w=k=ev=mt=0
 for i,ch in enumerate(p):
  if ch!='.':
   t=1<<i;u=ch<'a';d=ch in 'bB'
   if d:b|=t
   else:w|=t
   if u:k|=t
   ev+=V(i,u,(1,0)[d]);mt+=(100,KV)[u]*(-1,1)[d]
 return b,w,k,ev,mt
def sr(b,w,k,ev,mt,sd,qt,gp,dp,al,be,pl):
 global ND
 ND+=1
 if ND>=LM:raise StopIteration
 if qt>39 or gp>399:return 0
 dp=max(dp,0)
 key=b|(w<<32)|(k<<64)|(sd<<96)|(qt<<97)
 t=TT.get(key);ttm=-1;ttc=0
 if t:
  d,s,fl,mm,cc=t
  if d>=dp and (fl==1 or fl==2 and s>=be or fl==3 and s<=al):return s
  ttm=mm;ttc=cc
 mv=gen(b,w,k,sd)
 if not mv:return -MT+pl
 if pl>=128 or (dp<=0 and not mv[0][1]):return (ev+mt*(24-(b|w).bit_count())//96)*(1-2*sd)
 ol=sorted([((m==ttm and c==ttc,c!=0,c.bit_count()*4,m>1023,m==KL[pl],HI[sd<<10|m&1023]),m,c) for m,c in mv],reverse=True)
 best=-MT-1;bm,bc=mv[0];a0=al
 for j,(_,m,c) in enumerate(ol):
  b2,w2,k2,ev2,mt2=ap(b,w,k,ev,mt,sd,m,c)
  nq=(qt+1,0)[c>0]
  sc=-sr(b2,w2,k2,ev2,mt2,sd^1,nq,gp+1,dp-1,-be if j==0 else-al-1,-al,pl+1)
  if j and al<sc<be:sc=-sr(b2,w2,k2,ev2,mt2,sd^1,nq,gp+1,dp-1,-be,-sc,pl+1)
  if sc>best:best=sc;bm=m;bc=c
  if sc>al:al=sc
  if al>=be:
   if not c and not m>1023:KL[pl]=m;HI[sd<<10|m&1023]+=dp*dp+1
   break
 TT[key]=(dp,best,1+(best>=be)+2*(best<=a0),bm,bc)
 return best
def ch(b,w,k,ev,mt,sd,qt,gp,lg):
 global ND,LM
 len(TT)>3e5 and TT.clear()
 if len(lg)==1:return lg[0][2]
 ND=0;od=[(0,*x)for x in lg];best=lg[0][2]
 for d in range(64):
  LM=NB if d else 9e8
  al=-MT-1
  try:
   for i,(o,m,c,s) in enumerate(od):
    b2,w2,k2,ev2,mt2=ap(b,w,k,ev,mt,sd,m,c)
    sc=-sr(b2,w2,k2,ev2,mt2,sd^1,(qt+1,0)[c>0],gp+1,d,-MT-1,-al,1)
    od[i]=(sc,m,c,s)
    if sc>al:al=sc
  except StopIteration:break
  od.sort(reverse=True);best=od[0][3]
  if od[0][0]>=MT-128:break
 return best
def sq(s):
 r=int(s[1])-1;return r*4+(ord(s[0])-97-r%2)//2
def pm(mv,k,sd):
 ss=[sq(x)for x in zip(mv[::2],mv[1::2])]
 f=ss[0];t=ss[-1];c=0
 for a,z in zip(ss,ss[1:]):
  for d in range(4):
   m=S[a*4+d]
   if S[m*4+d]==z:c|=1<<m
 return f|t<<5|(1024 if not(k>>f&1)and(t>27 if not sd else t<4)else 0),c,mv
g={}
while g.get("status")!="done":
 g=post("/game",{})
 while g["status"]=="your_move":
  p=g["position"].split()
  b,w,k,ev,mt=ev0(p[0]);sd=p[1]!="b"
  lg=[pm(m,k,sd)for m in g["legal_moves"]]
  g=post("/move",{"game":g["game"],"move":ch(b,w,k,ev,mt,sd,int(p[2]),g["plies"],lg)})

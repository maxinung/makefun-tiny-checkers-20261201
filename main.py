import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
R=[];L=[];N=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2;R.append(r);L.append(f);N.append(chr(97+f)+str(r+1))
ST=[];JM=[]
for i in range(32):
 s=[];j=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=R[i]+dr,L[i]+df
  if 0<=a<8 and 0<=b<8 and(a+b)%2==0:
   k=a*4+b//2;s.append(k)
   c,d=a+dr,b+df
   j.append((k,c*4+d//2)if 0<=c<8 and 0<=d<8 else(k,-1))
  else:s.append(-1);j.append((-1,-1))
 ST.append(s);JM.append(j)
def V(c):return sum(100 if x[1]%2 else 200 for x in c)
def jn(b,i,p,path,caps,out,fo,ds):
 f=0
 for d in ds:
  m,l=JM[i][d]
  if l>=0 and b[m] in fo and b[l]==0:
   f=1;v=b[m];b[m]=0;b[i]=0;b[l]=p
   q=path+[l];w=caps+[(m,v)]
   if p%2 and((p<3 and R[l]==7)or(p>2 and R[l]==0)):out.append((tuple(q),V(w)))
   else:jn(b,l,p,q,w,out,fo,ds)
   b[m]=v;b[i]=p;b[l]=0
 if not f and len(path)>1:out.append((tuple(path),V(caps)))
def gn(b,s):
 cp=[];mv=[];ow=(1,2)if s>0 else(3,4);fo=(3,4)if s>0 else(1,2)
 for i,p in enumerate(b):
  if p not in ow:continue
  ds=(0,1,2,3)if p%2==0 else((0,1)if s>0 else(2,3))
  for d in ds:
   m,l=JM[i][d]
   if l>=0 and b[m] in fo and b[l]==0:jn(b,i,p,[i],[],cp,fo,ds)
   j=ST[i][d]
   if j>=0 and b[j]==0:mv.append(((i,j),150 if p%2 and((p<3 and R[j]==7)or(p>2 and R[j]==0))else 0))
 if cp:return sorted(cp,key=lambda x:-x[1])
 return sorted(mv,key=lambda x:-x[1])
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=R[i];f=L[i]
   if p%2:
    v=100+(r if p<3 else 7-r)*5
    if(p<3 and r==0)or(p>2 and r==7):v+=8
   else:v=200+(7-abs(2*f-7)-abs(2*r-7))*2
   t+=v if p<3 else-v
 if t>0:t+=(24-n)*3
 elif t<0:t-=(24-n)*3
 return t*s
def do(b,mv):
 p=b[mv[0]];b[mv[0]]=0;cp=[]
 for x,y in zip(mv,mv[1:]):
  if abs(R[x]-R[y])==2:
   m=(R[x]+R[y])//2*4+(L[x]+L[y])//2//2
   cp.append((m,b[m]));b[m]=0
 l=mv[-1];cr=p%2 and((p<3 and R[l]==7)or(p>2 and R[l]==0))
 b[l]=p+1 if cr else p
 return cp,cr
def un(b,mv,cp,cr):
 p=b[mv[-1]];b[mv[-1]]=0
 if cr:p-=1
 for m,v in cp:b[m]=v
 b[mv[0]]=p
T={};ND=0;LIM=24000
class A(Exception):pass
def sr(b,s,d,a,be,pl):
 global ND
 ND+=1
 if ND>LIM:raise A
 if len(T)>300000:T.clear()
 k=(bytes(b),s);e=T.get(k)
 if e and e[3]>=d:
  v,fl,mv,_=e
  if fl==0:return v
  if fl==1 and v>=be:return v
  if fl==2 and v<=a:return v
 ms=gn(b,s)
 if not ms:return -99999+pl
 if d<=0 and abs(R[ms[0][0][1]]-R[ms[0][0][0]])<2:return ev(b,s)
 if e:ms=[m for m in ms if m[0]==e[2]]+[m for m in ms if m[0]!=e[2]]
 bs=-10**9;bm=None;ao=a
 for mv,sc in ms:
  cp,cr=do(b,mv)
  v=-sr(b,-s,d-1,-be,-a,pl+1)
  un(b,mv,cp,cr)
  if v>bs:bs=v;bm=mv
  if v>a:a=v
  if a>=be:break
 fl=0
 if bs<=ao:fl=2
 elif bs>=be:fl=1
 T[k]=(bs,fl,bm,d)
 return bs
def ch(b,s,legal):
 global ND
 ms=gn(b,s)
 if len(ms)==1:return ms[0][0]
 lg={tuple(N.index(m[i:i+2])for i in range(0,len(m),2)):m for m in legal}
 order=[m for m in ms if m[0] in lg]or ms
 ND=0;best=order[0][0]
 for d in range(1,16):
  try:
   a=-10**9;bv=-10**9;bm=None
   for mv,sc in order:
    cp,cr=do(b,mv)
    v=-sr(b,-s,d-1,-10**9,-a,1)
    un(b,mv,cp,cr)
    if v>bv:bv=v;bm=mv
    if v>a:a=v
   best=bm
   order=[m for m in order if m[0]==bm]+[m for m in order if m[0]!=bm]
  except A:break
 return best
def post(p,body):
 q=urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q)as r:return json.load(r)
 except Exception:return{"status":"error"}
def bd(pos):
 f=pos.split();b=bytearray(32)
 for i,c in enumerate(f[0]):b[i]=".bBwW".index(c)
 return b,1 if f[1]=="b" else-1
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  b,s=bd(g["position"]);n=g["game"];lm=g["legal_moves"]
  g=post("/move",{"game":n,"move":"".join(N[i]for i in ch(b,s,lm))})
  while g.get("status")=="error":
   lm=lm[1:]
   g=post("/resign",{"game":n})if not lm else post("/move",{"game":n,"move":lm[0]})

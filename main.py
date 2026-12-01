import json,os,sys,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL")or sys.exit("no env")
MP=(-1,8,4,8,0,0,0,-1,1,5,5,5,4,7,7,3,6,10,10,10,11,14,14,10,15,16,16,16,0,0,0,-1)
KP=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3);KP+=KP[::-1]
S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d in range(4):
  a=1 if d<2 else-1;b=-1 if d%2==0 else 1
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+y//2
for q in range(128):
 if S[q]>=0:J[q]=S[S[q]*4+q%4]
D=((0,1),range(4),(2,3),range(4))
def jm(b,q,p,pa,ca,S=S,J=J):
 o=[]
 for d in D[p-1]:
  m=S[q*4+d];t=J[q*4+d]
  if m>=0 and t>=0 and b[m]and(b[m]-1)//2!=(p-1)//2 and not b[t]:
   if(p==1 and t>27)or(p==3 and t<4):o.append((pa+(t,),ca+(m,)))
   else:
    c=b[:];c[m]=0;c[q]=0;c[t]=p
    x=jm(c,t,p,pa+(t,),ca+(m,))
    o+=x if x else[(pa+(t,),ca+(m,))]
 return o
def gn(b,s,S=S,J=J):
 c=[];m=[]
 for q,p in enumerate(b):
  if p and(p-1)//2==s:
   h=0
   for d in D[p-1]:
    x=S[q*4+d];t=J[q*4+d]
    if x>=0 and t>=0 and b[x] and(b[x]-1)//2!=s and not b[t]:c+=jm(b,q,p,(q,),());h=1;break
   if not h:
    for d in D[p-1]:
     t=S[q*4+d]
     if t>=0 and not b[t]:m.append(((q,t),()))
 return c or m
def ap(b,m):
 c=b[:];p=c[m[0][0]];c[m[0][0]]=0
 for x in m[1]:c[x]=0
 q=m[0][-1]
 c[q]=p+1 if(p==1 and q>27)or(p==3 and q<4)else p
 return c
def ev(b,s,nc,MP=MP,KP=KP):
 m=0;p=0;n=0
 for q,v in enumerate(b):
  if v:
   n+=1
   if v<3:
    if v&1:m+=100;p+=MP[q]
    else:m+=130;p+=KP[q]
   elif v&1:m-=100;p-=MP[31-q]
   else:m-=130;p-=KP[31-q]
 t=m+p+int(m*(24-n)/96)-2*nc*((m>0)-(m<0))
 return t if s==0 else-t
T={};H=[0]*1024;K=[0]*128;N=0;BU=32000
class A(Exception):pass
def ky(b,m,h,k1,k2,H=H):
 c=sum(100 if b[x]&1 else 130 for x in m[1])if m[1] else 0
 return(10000000 if m==h else 0)+c*100+(5000 if m==k1 else 2500 if m==k2 else 0)+min(H[m[0][0]*32+m[0][-1]],2000)
def sr(b,s,d,a,be,pl,nc,T=T,H=H,K=K):
 global N;N+=1
 if N>BU:raise A
 if nc>=40:return 0
 h=None
 if d>0:
  k=(bytes(b),s,nc);e=T.get(k)
  if e and e[0]>=d:
   v=e[1]+pl if e[1]<-9000 else e[1]-pl if e[1]>9000 else e[1]
   h=e[3]
   if e[2]==0:return v
   if e[2]==1 and v>=be:return v
   if e[2]==2 and v<=a:return v
 ms=gn(b,s)
 if not ms:return pl-9999
 if d<=0:
  st=ev(b,s,nc);a=max(a,st)
  if a>=be:return be
  if not ms[0][1]:return a
 k1=K[pl*2];k2=K[pl*2+1]
 ms.sort(key=lambda m:-ky(b,m,h,k1,k2))
 w=-99999;bm=None;a0=a
 for i,m in enumerate(ms):
  c=ap(b,m);n2=0 if m[1] else nc+1
  r=d-1
  if i>2 and d>2 and not m[1]:r=d-2
  if i:
   v=-sr(c,1-s,r,-a-1,-a,pl+1,n2)
   if a<v<be or r<d-1 and v>a:v=-sr(c,1-s,d-1,-be,-a,pl+1,n2)
  else:v=-sr(c,1-s,d-1,-be,-a,pl+1,n2)
  if v>w:w=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1]:
    if K[pl*2]!=m:K[pl*2+1]=K[pl*2];K[pl*2]=m
    H[m[0][0]*32+m[0][-1]]+=d*d+1
   break
 if bm and d>0:
  v2=w-pl if w<-9000 else w+pl if w>9000 else w
  T[k]=(d,v2,1 if w>=be else 2 if w<=a0 else 0,bm)
 return w
def ch(b,s,ms,nc):
 global N,BU;N=0
 BU=32000 if sum(map(bool,b))>11 else 18000
 if len(T)>200000:T.clear()
 if len(ms)==1:return ms[0]
 bm=ms[0]
 for d in range(1,13):
  try:
   a=-99999;be=99999;f=0
   ms.sort(key=lambda m:m!=bm)
   for m in ms:
    z=0 if m[1] else nc+1
    if f:
     v=-sr(ap(b,m),1-s,d-1,-a-1,-a,1,z)
     if a<v<be:v=-sr(ap(b,m),1-s,d-1,-be,-a,1,z)
    else:v=-sr(ap(b,m),1-s,d-1,-be,-a,1,z)
    f=1
    if v>a:a=v;bm=m
    if a>=be:break
  except A:break
 return bm
def post(p,y):
 r=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as z:return json.load(z)
 except Exception as e:sys.exit(p+" "+str(e))
def tx(m):return"".join(chr(97+q%4*2+(q//4)%2)+str(q//4+1)for q in m[0])
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();b=[".bBwW".index(c)for c in ps[0]];s=0 if ps[1]=="b" else 1
  ms=gn(b,s)
  lt=set(g["legal_moves"]);mt={tx(m):m for m in ms}
  if set(mt)^lt:print("DIFF",file=sys.stderr)
  mv=tx(ch(b,s,ms,int(ps[2])))
  if mv not in lt:mv=sorted(lt)[0]
  g=post("/move",{"game":g["game"],"move":mv})

import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):return json.loads(R.urlopen(R.Request(U+p,data=json.dumps(b).encode())).read())
ST=[];JP=[]
for i in range(32):
 r,f=i>>2,(i&3)*2+(i>>2&1);s=[];j=[]
 for dr,dc in(1,1),(1,-1),(-1,1),(-1,-1):
  r1,c1,r2,c2=r+dr,f+dc,r+2*dr,f+2*dc
  s.append(r1*4+c1//2 if 0<=r1<8 and 0<=c1<8 else -1)
  j.append(r2*4+c2//2 if 0<=r2<8 and 0<=c2<8 else -1)
 ST.append(s);JP.append(j)
OWN=((1,2),(3,4));MAN=(1,3);CR=(7,0)
D=((0,1),(0,1,2,3),(2,3),(0,1,2,3))
def caps(b,p,e,h,o):
 v=b[p]
 for d in D[v-1]:
  m=ST[p][d];l=JP[p][d]
  if m>=0 and l>=0 and b[m] in OWN[1-e] and b[l]==0:
   w=b[m];b[m]=0;b[p]=0;b[l]=v
   if v in MAN and(l>>2)==CR[e]:o.append(h+(l,))
   else:
    n=len(o);caps(b,l,e,h+(l,),o)
    if len(o)==n:o.append(h+(l,))
   b[p]=v;b[m]=w;b[l]=0
def gen(b,e):
 o=[]
 for i in range(32):
  if b[i] in OWN[e]:caps(b,i,e,(i,),o)
 if o:return o
 for i in range(32):
  v=b[i]
  if v in OWN[e]:
   for d in D[v-1]:
    t=ST[i][d]
    if t>=0 and b[t]==0:o.append((i,t))
 return o
def mid(a,c):
 rm=((a>>2)+(c>>2))//2;fm=(((a&3)*2+(a>>2&1))+((c&3)*2+(c>>2&1)))//2
 return rm*4+fm//2
def do(b,mv,e,s,n):
 b=list(b);v=b[mv[0]];cap=0;s-=V[v][mv[0]]
 for a,c in zip(mv,mv[1:]):
  if abs((c>>2)-(a>>2))==2:
   cap=1;mm=mid(a,c);s-=V[b[mm]][mm];b[mm]=0;n-=1
 nv=v+1 if v in MAN and(mv[-1]>>2)==CR[e]else v
 b[mv[-1]]=nv;s+=V[nv][mv[-1]];b[mv[0]]=0
 return b,cap,s,n
V=[0]*5
V[1]=[ord(c)+50 for c in "1:6:2221377469958<<9=@@<ABBB2221"]
V[2]=[ord(c)+160 for c in "&28,.:4(*6<02>8,,8>20<6*(4:.,82&"]
V[3]=[-V[1][(7-(i>>2))*4+(3-(i&3))]for i in range(32)];V[4]=[-V[2][(7-(i>>2))*4+(3-(i&3))]for i in range(32)]
def probe(b,e):
 r=0
 for i in range(32):
  v=b[i]
  if v in OWN[e]:
   for d in D[v-1]:
    t=ST[i][d]
    if t>=0:
     if b[t]==0:r=1
     elif b[t] in OWN[1-e]:
      l=JP[i][d]
      if l>=0 and b[l]==0:return 2
 return r
INF=10**9;TT={};ND=[0];BUD=16000;KIL={};GB=None;GS=0;GT=None;GP=0
class Abort(Exception):pass
def rank(m):
 s=0
 if m==GT:s+=10**7
 if m in KIL.get(GP,()):s+=20000
 b=GB
 for x,y in zip(m,m[1:]):
  if abs((y>>2)-(x>>2))==2:s+=100000+(300 if b[mid(x,y)]in(2,4)else 100)
 if b[m[0]]in MAN and(m[-1]>>2)==CR[GS]:s+=50000
 return s
def neg(b,e,d,a,be,y,nc,s,k):
 ND[0]+=1
 if ND[0]>BUD:raise Abort
 if nc>=40:return 0
 if d<=0:
  p=probe(b,e)
  if p==0:return -100000+y
  if p==1:
   w=s+int(s*(20-k)*.0125)if k<20 else s
   return w if e==0 else -w
 mv=gen(b,e)
 if not mv:return -100000+y
 dd=d if len(mv)==1 else d-1
 key=(bytes(b),e);hit=TT.get(key)
 if hit and hit[0]>=d:
  if hit[2]==0:return hit[1]
  if hit[2]==1:a=max(a,hit[1])
  else:be=min(be,hit[1])
  if a>=be:return hit[1]
 global GB,GS,GT,GP
 GB=b;GS=e;GT=hit[3] if hit else None;GP=y;mv.sort(key=rank,reverse=True)
 kil=KIL.get(y,())
 a0=a;best=None;first=1
 for m in mv:
  nb,c,ns,nk=do(b,m,e,s,k);nc2=0 if c else nc+1
  if first:v=-neg(nb,1-e,dd,-be,-a,y+1,nc2,ns,nk);first=0
  else:
   v=-neg(nb,1-e,dd,-a-1,-a,y+1,nc2,ns,nk)
   if a<v<be:v=-neg(nb,1-e,dd,-be,-a,y+1,nc2,ns,nk)
  if v>a:
   a=v;best=m
   if a>=be:
    if not c and m not in kil:KIL[y]=(m,)+(kil[:1])
    break
 TT[key]=(d,a,2 if a<=a0 else 1 if a>=be else 0,best)
 return a
def choose(b,e,nc):
 mv=gen(b,e)
 if len(mv)==1:return mv[0]
 ND[0]=0;best=mv[0];sc={m:0 for m in mv};s0=0;k0=0
 for i,x in enumerate(b):
  if x:s0+=V[x][i];k0+=1
 try:
  for d in range(1,40):
   a=-INF;cur=best
   for m in sorted(mv,key=sc.get,reverse=True):
    nb,c,ns,nk=do(b,m,e,s0,k0)
    v=-neg(nb,1-e,d-1,-INF,-a,1,0 if c else nc+1,ns,nk)
    sc[m]=v
    if v>a:a=v;cur=m
   best=cur
 except Abort:pass
 return best
CM={".":0,"b":1,"B":2,"w":3,"W":4}
def play():
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   p=g["position"].split();b=[CM[c]for c in p[0]];e=0 if p[1]=="b"else 1
   mv=choose(b,e,int(p[2]));s="".join("abcdefgh"[(i&3)*2+(i>>2&1)]+str((i>>2)+1)for i in mv)
   if s not in g["legal_moves"]:s=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":s})
if __name__=="__main__":play()

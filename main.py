import json,os,urllib.request as r,random as R
T=[-1]*128;U=[-1]*128;A=[0,0,2,4,7,11,16,0];M=[];G=[];Q=[];N="abcdefgh";L=int.bit_length;I=-10**9;DS=((0,1),(2,3),(0,1,2,3))
for q in range(32):
 a=q>>2;b=(q&3)*2+(a&1);v=A[a];Q.append(N[b]+str(a+1))
 v+=3*(2<=a<=5 and 2<=b<=5);v-=b in(0,7)
 if a==0:v+=8 if b in(2,6) else 4 if b==4 else 0
 M.append(v);G.append(3*(min(b,7-b)+min(a,7-a))-6)
 for d in range(4):
  dr=1-d//2*2;df=d%2*2-1;c=a+dr;e=b+df
  if 0<=c<8 and 0<=e<8:T[q*4+d]=c*4+(e>>1)
  c+=dr;e+=df
  if 0<=c<8 and 0<=e<8:U[q*4+d]=c*4+(e>>1)
P=[(M[q],G[q],M[31-q],G[31-q]) for q in range(32)]
g=R.Random(7);Z=[g.getrandbits(64) for _ in range(129)]
C=(0b1111<<28,15)
def jp(sq,st,kg,ds,oc,th,tk,pa,ou,cr):
 a=0
 for d in ds:
  l=U[sq*4+d]
  if l<0 or oc>>l&1:continue
  m=T[sq*4+d]
  if not th>>m&1:continue
  a=1;n=tk|1<<m
  if not kg and cr>>l&1:ou.append((st|l<<5|1<<10|n<<11,pa+[l]))
  else:jp(l,st,kg,ds,oc&~(1<<m),th&~(1<<m),n,pa+[l],ou,cr)
 if not a and tk:ou.append((st|sq<<5|tk<<11,pa))
def gn(B,W,K,s):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W;cr=C[s];ou=[];st=[]
 z=us
 while z:
  l=z&-z;q=L(l)-1;z^=l;kg=K>>q&1;ds=DS[2 if kg else s]
  jp(q,q,kg,ds,oc&~l,th,0,[q],ou,cr)
  for d in ds:
   t=T[q*4+d]
   if t>=0 and not oc>>t&1:st.append((q|t<<5|((cr>>t&1 and not kg)<<10),[q,t]))
 return ou or st
def ap(B,W,K,s,h,ma,ps,np_,v):
 f=v&31;t=v>>5&31;cp=v>>11;w=v>>10&1;kg=K>>f&1;nk=kg or w;c=cp;sg=1-2*s;ob=2*s
 h^=Z[(ob+kg)*32+f]^Z[(ob+nk)*32+t]^Z[128]
 ps+=sg*(P[t][ob+nk]-P[f][ob+kg])
 if w:ma+=sg*200
 while c:
  l=c&-c;q=L(l)-1;c^=l;k=K>>q&1
  h^=Z[(2-ob+k)*32+q];ma+=sg*(300 if k else 100);ps+=sg*P[q][2-ob+k]
 K&=~cp
 if kg:K=K&~(1<<f)|1<<t
 elif w:K|=1<<t
 if s==0:B=B&~(1<<f)|1<<t;W&=~cp
 else:W=W&~(1<<f)|1<<t;B&=~cp
 return B,W,K,s^1,h,ma,ps,np_-cp.bit_count()
class G:
 def __init__(s):
  s.t={};s.k=[0]*256
 def sr(s,B,W,K,y,h,ma,ps,np_,d,al,be,pl,q):
  s.n+=1
  if s.n>s.b:s.a=1;return 0
  if q>=40 or s.p+pl>=400:return 0
  k=h^q<<8;z=s.t.get(k);tm=0
  if z:
   if z[1]>=d:
    if z[2]==1 or z[2]==2 and z[0]>=be or z[2]==3 and z[0]<=al:return z[0]
   tm=z[3]
  vs=gn(B,W,K,y)
  if not vs:return -100000+pl
  if d<=0 and not vs[0][0]>>11:
   x=ma+ps+ma*(24-np_)//96+2*len(vs)
   return x if not y else -x
  def o(v):
   x=0
   if v[0]==tm:x+=1000000
   c=v[0]>>11
   if c:x+=100*c.bit_count()+200*(c&K).bit_count()
   if v[0]>>10&1:x+=50
   if v[0]==s.k[pl]:x+=40
   return -x
  vs.sort(key=o)
  bs=I;bm=0;a=al
  for v in vs:
   m=v[0]
   if d<=0 and not m>>11:continue
   B2,W2,K2,y2,h2,ma2,ps2,np2=ap(B,W,K,y,h,ma,ps,np_,m)
   sc=-s.sr(B2,W2,K2,y2,h2,ma2,ps2,np2,d-1,-be,-a,pl+1,0 if m>>11 else q+1)
   if s.a:return 0
   if sc>bs:bs=sc;bm=m
   if sc>a:
    a=sc
    if a>=be:
     if not m>>11:s.k[pl]=m
     break
  s.t[k]=(bs,d,bs<=al and 3 or bs>=be and 2 or 1,bm)
  return bs
 def bm(s,B,W,K,y,q,pl):
  s.p=pl;h=0;ma=0;ps=0;np_=(B|W).bit_count()
  for B2,sg,ob in((B,1,0),(W,-1,2)):
   z=B2
   while z:
    l=z&-z;q2=L(l)-1;z^=l;kg=K>>q2&1;h^=Z[(ob+kg)*32+q2];ma+=sg*(300 if kg else 100);ps+=sg*P[q2][ob+kg]
  if y:h^=Z[128]
  vs=gn(B,W,K,y)
  if len(vs)==1:return vs[0]
  bs=vs[0];d=1;s.n=0;s.a=0
  while 1:
   al=I;cb=None;cs=I
   for v in vs:
    m=v[0]
    B2,W2,K2,y2,h2,ma2,ps2,np2=ap(B,W,K,y,h,ma,ps,np_,m)
    sc=-s.sr(B2,W2,K2,y2,h2,ma2,ps2,np2,d-1,I,-al,1,0 if m>>11 else q+1)
    if s.a:break
    if sc>cs:cs=sc;cb=v
    if sc>al:al=sc
   if s.a:break
   if cb:bs=cb
   d+=1
   if d>40:break
  return bs
V=os.environ.get("MAKEFUN_ENV_URL") or exit(1)
def pt(p,b):return json.load(r.urlopen(r.Request(V+p,json.dumps(b).encode())))
e=G();g=pt("/game",{})
while g["status"]!="done":
 s=g["position"].split();B=W=K=0
 for i,ch in enumerate(s[0]):
  j=".bBwW".find(ch)
  if j:
   if j<3:B|=1<<i
   else:W|=1<<i
   if j%2==0:K|=1<<i
 y=s[1]!='b';qu=int(s[2]);np_=(B|W).bit_count()
 e.b=(12000,16000,30000)[(np_<10)+(np_<16)]
 v=e.bm(B,W,K,y,qu,g["plies"])
 t="".join(Q[x] for x in v[1])
 if t not in g["legal_moves"]:t=g["legal_moves"][0]
 g=pt("/move",{"game":g["game"],"move":t})
 if g["status"]=="over":g=pt("/game",{})

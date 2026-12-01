import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
S=["abcdefgh"[(i&3)*2+((i>>2)&1)]+str((i>>2)+1)for i in range(32)]
F=(0,0,0,2,0);L=(0,1,3,3,3);K=160;M=100000;N=9000;C=[0];Y=[0]
T=[None]*(1<<18);W=(1<<18)-1
k=[[0,0]for _ in range(256)];h=[0]*2048
A=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
B=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
r=tuple(31-i for i in range(32))
V=tuple(tuple((0,100+A[i],K+B[i],-(100+A[r[i]]),-(K+B[r[i]]))[z]for i in range(32))for z in range(5))
y=(0,100,K,-100,-K)
def X(a,b):return a*4+(b>>1)if 0<=a<8 and 0<=b<8 else-1
P=[];J=[]
for i in range(32):
 a,b=i>>2,(i&3)*2+((i>>2)&1)
 for c,d in((1,-1),(1,1),(-1,-1),(-1,1)):P.append(X(a+c,b+d));J.append(X(a+2*c,b+2*d))
P=tuple(P);J=tuple(J)
class A(Exception):pass
def jp(b,s,q,t,c,o):
 n=False
 for d in range(F[q],L[q]+1):
  l=J[s*4+d]
  if l<0 or b[l]:continue
  m=P[s*4+d];w=b[m]
  if not w or(w-1)//2==(q-1)//2:continue
  n=True;b[m]=0
  if(q==1 and l>=28)or(q==3 and l<4):o.append((t+(l,),c+(m,),True))
  else:jp(b,l,q,t+(l,),c+(m,),o)
  b[m]=w
 if not n and c:o.append((t,c,False))
def gn(b,d):
 c=[];o=[]
 for s in range(32):
  q=b[s]
  if not q or(q-1)//2!=d:continue
  n=len(o);v=False
  for a in range(F[q],L[q]+1):
   t=P[s*4+a]
   if t>=0 and not b[t]:o.append(((s,t),(),(q==1 and t>=28)or(q==3 and t<4)))
   l=J[s*4+a]
   if l>=0 and not b[l]:
    m=b[P[s*4+a]]
    if m and(m-1)//2!=d:v=True;break
  if v:
   del o[n:];b[s]=0;jp(b,s,q,(s,),(),c);b[s]=q
 return c or o
def ev(b,d):
 s=0;m=0;n=0
 for i,q in enumerate(b):
  if q:s+=V[q][i];m+=y[q];n+=1
 s+=m*(24-n)//96
 return s if d==0 else-s
def mk(b,v,d):
 t,c,w=v;q=b[t[0]];u=[]
 for x in c:
  z=b[x];u.append(z);b[x]=0
 b[t[0]]=0;n=(2 if d==0 else 4)if w else q;b[t[-1]]=n
 return(q,tuple(u),n)
def um(b,v,d,n):
 t,c,w=v;q,z,r=n;b[t[-1]]=0;b[t[0]]=q
 for x,y in zip(c,z):b[x]=y
def ng(b,d,q,w,p,a,l,t):
 C[0]+=1
 if Y[0] and C[0]>Y[0]:raise A
 if q>=40 or w+p>=400:return 0
 ms=gn(b,d)
 if not ms:return-M+p
 if a<=0 and not ms[0][1]:return ev(b,d)
 z=(tuple(b),d,q);i=hash(z)&W;e=T[i];tm=None
 if e and e[0]==z:
  tm=e[4]
  if e[1]>=a:
   s=e[2]
   if s>M-1000:s-=p
   elif s<-M+1000:s+=p
   if e[3]==1:return s
   if e[3]==2 and s>=t:return s
   if e[3]==3 and s<=l:return s
 sc=[]
 for v in ms:
  t2,c,w2=v
  if v==tm:x=1<<28
  elif c:
   x=10000
   for y in c:x+=170 if b[y] in(2,4)else 100
   if w2:x+=50
  elif w2:x=5000
  elif(t2[0]|t2[-1]<<5)in k[p]:x=4000
  else:x=h[d*1024+t2[0]*32+t2[-1]]
  sc.append((-x,v))
 sc.sort()
 best=-M-1;bm=ms[0];a0=l
 for j,(x,v) in enumerate(sc):
  n=mk(b,v,d);nq=0 if v[1]else q+1
  if j>=3 and not v[1] and not v[2] and a>=3:
   s=-ng(b,d^1,nq,w,p+1,a-2,-l-1,-l)
   if s>l:s=-ng(b,d^1,nq,w,p+1,a-1,-t,-l)
  else:s=-ng(b,d^1,nq,w,p+1,a-1,-t,-l)
  um(b,v,d,n)
  if s>best:best=s;bm=v
  if s>l:l=s
  if l>=t:
   if not v[1] and not v[2]:
    g=v[0][0]|v[0][-1]<<5
    if k[p][0]!=g:k[p][1]=k[p][0];k[p][0]=g
    h[d*1024+v[0][0]*32+v[0][-1]]+=a*a
   break
 s2=best
 if s2>M-1000:s2+=p
 elif s2<-M+1000:s2-=p
 T[i]=(z,a,s2,3 if best<=a0 else(2 if best>=t else 1),bm)
 return best
def bv(b,d,q,w):
 ms=gn(b,d)
 if len(ms)==1:return ms[0]
 sc={};bm=ms[0];a=1;C[0]=0
 while 1:
  Y[0]=0 if a==1 else N
  try:
   o=sorted(ms,key=lambda v:-sc.get(v,0));l=-M-1
   for v in o:
    n=mk(b,v,d);s=-ng(b,d^1,0 if v[1]else q+1,w,1,a-1,-M-1,-l);um(b,v,d,n);sc[v]=s
    if s>l:l=s;bm=v
   if l>=M-200:break
  except A:break
  a+=1
 return bm
def ps(p,d):
 r=u.Request(U+p,data=json.dumps(d).encode())
 try:
  with u.urlopen(r)as x:return json.load(x)
 except Exception as e:sys.exit(e)
def pa(s):
 f=s.split();return[".bBwW".index(c)for c in f[0]],0 if f[1]=="b" else 1,int(f[2])
def main():
 while True:
  g=ps("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,d,q=pa(g["position"]);v=bv(b,d,q,g["plies"]);t="".join(S[x]for x in v[0])
   if t not in g["legal_moves"]:t=g["legal_moves"][0]
   g=ps("/move",{"game":g["game"],"move":t})
if __name__=="__main__":main()

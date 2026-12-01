import os,json,urllib.request as w
R=[i//4 for i in range(32)];F=[i%4*2+i//4%2 for i in range(32)]
def ix(f,r):return r*4+(f-r%2)//2 if 0<=f<8 and 0<=r<8 else -1
NB=[];LD=[]
for i in range(32):
 n=[];l=[]
 for a,b in((-1,-1),(1,-1),(-1,1),(1,1)):
  n.append(ix(F[i]+a,R[i]+b));l.append(ix(F[i]+2*a,R[i]+2*b))
 NB.append(n);LD.append(l)
def drs(p):return range(4) if p in(2,4) else((2,3) if p==1 else(0,1))
def cap(b,q,p,t,o):
 for d in drs(p):
  a=NB[q][d];l=LD[q][d]
  if a>=0 and l>=0 and b[l]==0 and b[a] and(b[a]<3)!=(p<3):
   c=b[:];c[a]=0;c[q]=0;c[l]=p;v=t+[l]
   if(p==1 and R[l]==7)or(p==3 and R[l]==0):o.append(v)
   else:
    k=len(o);cap(c,l,p,v,o)
    if len(o)==k:o.append(v)
def mov(b,s):
 c=[]
 for q,p in enumerate(b):
  if p and(p<3)==(s==0):cap(b,q,p,[q],c)
 if c:return c
 m=[]
 for q,p in enumerate(b):
  if p and(p<3)==(s==0):
   for d in drs(p):
    t=NB[q][d]
    if t>=0 and b[t]==0:m.append([q,t])
 return m
def app(b,v):
 c=b[:];p=c[v[0]];c[v[0]]=0
 for a,d in zip(v,v[1:]):
  if abs(R[d]-R[a])==2:c[ix((F[a]+F[d])//2,(R[a]+R[d])//2)]=0
 q=v[-1]
 if p==1 and R[q]==7:p=2
 if p==3 and R[q]==0:p=4
 c[q]=p;return c
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;v=100 if p in(1,3) else 140
   if p in(1,3):
    v+=R[i]*5 if p==1 else(7-R[i])*5
    if(p==1 and R[i]==0)or(p==3 and R[i]==7):v+=4
   else:v+=6-abs(F[i]-3)-abs(R[i]-3)
   t+=v if p<3 else-v
 if n<17:t=t*(100+(16-n)*5)//100
 return t if s==0 else-t
N=0;B=10000;T={};K=[[0,0] for _ in range(64)]
class S(Exception):pass
def vic(b,v):
 j=b[ix((F[v[0]]+F[v[1]])//2,(R[v[0]]+R[v[1]])//2)]
 return 140 if j in(2,4) else 100
def qs(b,s,a,e,qd):
 global N
 c=[]
 for q,p in enumerate(b):
  if p and(p<3)==(s==0):cap(b,q,p,[q],c)
 if not c or qd>32:return ev(b,s)
 c.sort(key=lambda v:-vic(b,v)-len(v)*20)
 x=-999999
 for v in c:
  N+=1
  if N>B:raise S
  z=-qs(app(b,v),1-s,-e,-a,qd+1)
  if z>x:x=z
  if x>a:a=x
  if a>=e:break
 return x
def f(b,s,d,a,e,y):
 global N
 N+=1
 if N>B:raise S
 if d==0:return qs(b,s,a,e,0)
 m=mov(b,s)
 if not m:return-99999+y
 k=(bytes(b),s,d);g=T.get(k);t=g[1]if g else None
 if g:
  if g[0]==0:return g[2]
  if g[0]==1 and g[2]>a:a=g[2]
  if g[0]==2 and g[2]<e:e=g[2]
  if a>=e:return g[2]
 def o(v):
  z=0;p=b[v[0]];q=v[-1]
  if v==t:z+=9999
  if abs(R[v[1]]-R[v[0]])==2:z+=500+vic(b,v)+len(v)*20
  if(p==1 and R[q]==7)or(p==3 and R[q]==0):z+=300
  if v==K[y][0] or v==K[y][1]:z+=200
  return z
 m.sort(key=o,reverse=True)
 x=-999999;bm=m[0];a0=a
 for v in m:
  z=-f(app(b,v),1-s,d-1,-e,-a,y+1)
  if z>x:x=z;bm=v
  if x>a:a=x
  if a>=e:
   if abs(R[v[1]]-R[v[0]])!=2:K[y][1]=K[y][0];K[y][0]=v
   break
 T[k]=(2 if x<=a0 else 1 if x>=e else 0,bm,x)
 return x
def best(b,s):
 m=mov(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 global N,T,K
 N=0;T={};K=[[0,0] for _ in range(64)]
 r=m[0]
 for d in range(1,13):
  try:
   a=-999999
   for v in m:
    z=-f(app(b,v),1-s,d-1,-999999,-a,1)
    if z>a:a=z;r=v
   m.remove(r);m.insert(0,r)
  except S:break
 return r
def nm(i):return chr(97+F[i])+str(R[i]+1)
def ps(p):
 a=p.split();d={'.':0,'b':1,'B':2,'w':3,'W':4}
 return [d[c] for c in a[0]],0 if a[1]=='b' else 1
def rq(h,j,o):
 q=w.Request(h+j,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with w.urlopen(q) as z:return json.load(z)
def main():
 h=os.environ['MAKEFUN_ENV_URL']
 while 1:
  g=rq(h,'/game',{})
  if g.get('status')=='done':return
  if g.get('status')!='your_move':return
  b,s=ps(g['position']);v=best(b,s)
  if v is None:
   rq(h,'/resign',{'game':g['game']});continue
  try:rq(h,'/move',{'game':g['game'],'move':''.join(map(nm,v))})
  except Exception:
   for l in g.get('legal_moves',[]):
    try:rq(h,'/move',{'game':g['game'],'move':l});break
    except Exception:pass
if __name__=='__main__':main()

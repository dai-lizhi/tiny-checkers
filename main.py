import os,json,urllib.request as u
D=((-1,-1),(-1,1),(1,-1),(1,1))
K=lambda m:abs(m[1]//8-m[0]//8)==2
def C(b,s,i,r,c,p,t,o):
 m=0;v=b[i]
 for a,d in (D if abs(v)==2 else D[:2] if v>0 else D[2:]):
  x,y=r+a,c+d;j,k=r+2*a,c+2*d
  if 0<=j<8 and 0<=k<8:
   q=b[x*8+y]
   if q*s<0 and b[j*8+k]==0 and x*8+y not in t:
    b[i]=0;b[x*8+y]=0;b[j*8+k]=v
    if j==(1-v)*7//2:b[j*8+k]=v*2;o.append(tuple(p+[j*8+k]));m=1
    else:C(b,s,j*8+k,j,k,p+[j*8+k],t|{x*8+y},o);m=1
    b[j*8+k]=0;b[x*8+y]=q;b[i]=v
 if not m and len(p)>1:o.append(tuple(p))
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:C(b,s,i,i//8,i%8,[i],set(),o)
 if o:return o
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   r,c=i//8,i%8;d=D if abs(p)==2 else D[:2] if p>0 else D[2:]
   for a,e in d:
    j,k=r+a,c+e
    if 0<=j<8 and 0<=k<8 and b[j*8+k]==0:m.append((i,j*8+k))
 return m
def A(b,v):
 n=list(b);f=n[v[0]];n[v[0]]=0
 for a,c in zip(v,v[1:]):
  r,t=a//8,a%8;w,x=c//8,c%8
  if abs(w-r)==2:n[((r+w)//2)*8+(t+x)//2]=0
 e=v[-1]
 if e//8==(1-f)*7//2:f*=2
 n[e]=f;return n
def E(b,s):
 t=0
 for i,p in enumerate(b):
  r=i//8;t+=((100+(7-r if p>0 else r)*6+(5 if (7-r if p>0 else r)==0 else 0))*p if abs(p)==1 else 300*p)
 return t*s
class S:
 def __init__(s,B=20000):s.T={};s.n=0;s.B=B;s.a=0
 def q(s,b,v,a,z):
  s.n+=1
  if s.n>s.B:s.a=1
  t=E(b,v)
  if t>=z:return z
  if t>a:a=t
  for m in G(b,v):
   if K(m):
    x=-s.q(A(b,m),-v,-z,-a)
    if s.a:return a
    if x>=z:return z
    if x>a:a=x
  return a
 def f(s,b,v,d,a,z,y):
  s.n+=1
  if s.n>s.B:s.a=1;return 0
  if d==0:return s.q(b,v,a,z)
  k=(tuple(b),v,d);h=s.T.get(k)
  if h:
   c,g,_=h
   if g==0 or g==1 and c>=z or g==2 and c<=a:return c
  m=G(b,v)
  if not m:return -9999+y
  m.sort(key=K,reverse=True)
  r=-99999;w0=m[0];t=a
  for w in m:
   c=-s.f(A(b,w),-v,d-1,-z,-t,y+1)
   if s.a:return 0
   if c>r:r=c;w0=w
   if c>t:t=c
   if t>=z:break
  s.T[k]=(r,2 if r<=a else 1 if r>=z else 0,w0)
  return r
 def best(s,b,v,L=0):
  m=L or G(b,v)
  if not m:return None
  if len(m)==1:return m[0]
  r=m[0];s.n=0;s.a=0
  for d in range(1,11):
   if len(s.T)>200000:s.T={}
   a=c0=-99999;r0=r
   for w in m:
    c=-s.f(A(b,w),-v,d-1,-99999,-a,1)
    if s.a:break
    if c>c0:c0=c;r0=w
    if c>a:a=c
   if s.a:break
   r=r0;s.a=0
  return r
U=os.getenv('MAKEFUN_ENV_URL','')
def post(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 with u.urlopen(q,timeout=15) as r:return json.load(r)
def main():
 if not U:return
 s=S()
 while 1:
  try:g=post('/game',{})
  except Exception:return
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   z=g['position'].split()
   b=[0]*64
   for i,ch in enumerate(z[0]):
    b[(7-i//4)*8+(i%4)*2+(i//4)%2]={'b':-1,'B':-2,'w':1,'W':2}.get(ch,0)
   L=[tuple((8-int(m[j+1]))*8+ord(m[j])-97 for j in range(0,len(m),2)) for m in g['legal_moves']]
   mv=s.best(b,1 if z[1]=='w' else -1,L)
   ms=''.join(chr(x%8+97)+str(8-x//8) for x in mv)
   try:g=post('/move',{'game':g['game'],'move':ms})
   except Exception:return
main()

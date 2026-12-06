from glob import*
from json import*
from math import*
for p in glob('/input/*.in'):
 b,r=[],[]
 for x in load(open(p))['games']:
  i,*_,v,f,s,a,d=x.values()
  a=d[-a:];m=len(a)
  o=m>1 and 72*sum((2*j-m+1)*log(t+1)for j,t in enumerate(a))/(m*m*m-m)
  if v>=25e3:
   if d[0]:b+=[o]
  elif m<5 or all(y<2.55*(t or 1)for t,y in zip(a,a[1:])):
   q=100*f/(v or 1)
   r+=[(-log(max(10,2*a[-3*(m>2)]+3*a[-2*(m>1)]+5*a[-1])*(min(q,6)+1)*(min(s,25)+1)**.4/(1e5-v))-max(-1,min(3*(m>4),o))-.03*m-(1.4*(q>=4)if m<2 else.8*(m<5)),i)]
 c=sorted(b)[len(b)//2]if b else 0
 dump([i for j,(z,i)in enumerate(sorted(r)[:10])if c>=-.2 and(j<2 or z<=3*c-1.9)],open('/output'+p[6:-2]+'out','w'))
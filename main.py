import os
n,=os.listdir('/input')
t=open('/input/'+n).read().split()[1:]
i=open('/output/'+n[:-2]+'out','w')
while t:
 r,l=map(int,t[:2]);w=l+1
 s='#'.join(t[2:2+r])+'#'*w;t=t[2+r:]
 a=f={s.find('S')};e=s.find('E');d=0
 while f and e not in f:
  d+=1;f={o for m in f for p in(1,-1,w,-w)if s[o:=m+p]>'#'}-a;a|=f
 print(d*(e in f)or-1,file=i)

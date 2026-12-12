from bisect import bisect_left as B
from glob import glob as G
s=G("/input/*.in")[0];n=iter(map(int,open(s).read().split()));o=[]
for _ in range(next(n)):
 t=[];c=next(n)
 while c:
  c-=1;v=next(n);j=B(t,v);t[j:j+1]=[v]
 o+=[str(len(t))]
open("/output/"+s[7:-3]+".out","w").write("\n".join(o))

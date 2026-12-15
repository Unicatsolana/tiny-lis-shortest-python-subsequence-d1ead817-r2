from glob import*;from bisect import*
p,=glob('/input/*');w=open(f'/output/{p[7:-2]}out','w')
for r in[*open(p)][2::2]:
 t=[]
 for v in map(int,r.split()):i=bisect(t,v-1);t[i:i+1]=v,
 print(len(t),file=w)
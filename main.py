import glob,bisect
f,=glob.glob('/input/*')
a=map(int,open(f).read().split()[1:])
w=open('/output'+f[6:-2]+'out','w')
for n in a:
 t=[]
 while n:n-=1;x=next(a);t[(i:=bisect.bisect(t,x-1)):i+1]=x,
 print(len(t),file=w)
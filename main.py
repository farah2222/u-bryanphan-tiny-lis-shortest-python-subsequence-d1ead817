import bisect,glob
f=glob.glob('/input/*')[0]
v=map(int,open(f).read().split())
w=open(f'/output/{f[7:-3]}.out','w')
for _ in[0]*next(v):
 d=[]
 for _ in[0]*next(v):x=next(v);d[bisect.bisect_left(d,x):bisect.bisect_left(d,x)+1]=x,
 print(len(d),file=w)

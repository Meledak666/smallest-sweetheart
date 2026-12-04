import json,os,re
w='yay hug nap calm vent hype alone game'.split()
L=lambda s:re.findall(r'\w+',s.lower())
N=lambda s:[x for x in re.findall(r'\w+',s)if x[0].isupper()]
d=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(d)[0]
c=json.load(open(d+'/'+f))
n,m,h,s=c.values()
U=[x[6:]for x in h if x[0]>'d']
C=[x[11:]for x in h if x[0]<'d']
g={x for x in L(s)if x[2:]}
B=[l for l in U if set(x for x in L(l)if x[2:])&g]
R=N(' '.join(B))
r='%s, %s!'%(n,w['hapsadtiranxangexclonbor'.find(m[:3])//3])
if R:r+=' '+' '.join(R)
if C and L(r)==L(C[-1]):r+=' x'
open(o+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':N(s)}))

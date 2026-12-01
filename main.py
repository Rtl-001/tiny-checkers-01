import json,os,urllib.request as U
E=os.getenv("MAKEFUN_ENV_URL")
R=range(32);D=((1,-1),(1,1),(-1,-1),(-1,1));ST=[];NM=[];PM=[];PK=[]
for s in R:
 r=s>>2;f=(s&3)*2+(r&1);NM.append("abcdefgh"[f]+str(r+1))
 ST.append([(r+dr)*4+(f+df>>1)if 0<=r+dr<8 and 0<=f+df<8 else-1 for dr,df in D])
 PM.append((0,1,3,6,10,15,22,0)[r]+(4 if 1<r<6 and 1<f<6 else(8*(f%4==2)+4*(f==4))*(r==0))-(f==0 or f==7));PK.append(4*(min(f,7-f)+min(r,7-r))-8)
JP=[[ST[t][d]if t>=0 else-1 for d,t in enumerate(x)]for x in ST]
VL=[[],[100+x for x in PM],[145+x for x in PK]];VL+=[[-VL[k][31-s]for s in R]for k in(1,2)]
MV=(0,100,145,-100,-145);DR=((0,1),range(4),(2,3),range(4))
z=1
def rnd():
 global z;z=(z*6364136223846793005+1)&2**64-1;return z^(z>>33)
ZB=[[rnd()for s in R]for p in R];ZS=rnd()
B=[0]*32;S=Q=GP=SC=MT=NP=H=NODES=LIM=ABORT=0;TT={};UD=[];HT=[0]*1024;BUDGET=5700
def parse(pos,plies):
 global B,S,Q,GP,SC,MT,NP,H
 t=pos.split();B=list(map(".bBwW".index,t[0]))
 S=t[1]=="w";Q=int(t[2]);GP=plies;SC=MT=NP=0;H=ZS*S
 for s,p in enumerate(B):
  if p:SC+=VL[p][s];MT+=MV[p];NP+=1;H^=ZB[p][s]
def jmp(s,p,path,cap,cv,out):
 b=B;jp=JP;st=ST;dr=DR;any=0
 for d in dr[p-1]:
  l=jp[s][d]
  if l<0 or b[l]:continue
  m=st[s][d];q=b[m]
  if not q or(q>2)==S:continue
  any=1;b[m]=0;path.append(l);cap.append(m);w=cv+100+45*(q&1==0)
  if p&1 and l>>2==7*(p<3):out.append((tuple(path),tuple(cap),1,w,path[0]*32+l))
  else:jmp(l,p,path,cap,w,out)
  path.pop();cap.pop();b[m]=q
 if not any and cap:out.append((tuple(path),tuple(cap),0,cv,path[0]*32+s))
def gen():
 b=B;st=ST;dr=DR;out=[];q=[]
 for s in R:
  p=b[s]
  if p and(p>2)==S:
   b[s]=0;jmp(s,p,[s],[],0,out);b[s]=p
   for d in dr[p-1]:
    t=st[s][d]
    if t>=0 and b[t]==0:q.append(((s,t),(),p&1 and t>>2==7*(p<3),0,s*32+t))
 return out or q
def make(m):
 global S,Q,GP,SC,MT,NP,H
 b=B;vl=VL;mv=MV;zb=ZB;ud=UD
 path,cap,cr,_,_=m;fr=path[0];to=path[-1];p=b[fr];p2=p+cr
 ud.append((m,tuple(b[c]for c in cap),Q,SC,MT,NP,H))
 SC-=vl[p][fr];MT+=mv[p2]-mv[p];H^=zb[p][fr]^zb[p2][to]^ZS
 for c in cap:
  q=b[c];SC-=vl[q][c];MT-=mv[q];H^=zb[q][c];b[c]=0
 b[fr]=0;b[to]=p2;SC+=vl[p2][to];NP-=len(cap);Q=0 if cap else Q+1;GP+=1;S^=1
def unmake():
 global S,Q,GP,SC,MT,NP,H
 b=B;m,taken,Q,SC,MT,NP,H=UD.pop();path,cap,cr,_,_=m;S^=1;GP-=1
 p=b[path[-1]];b[path[-1]]=0;b[path[0]]=p-cr
 for c,q in zip(cap,taken):b[c]=q
def nm(d,a,b,ply):
 global NODES,ABORT
 tt=TT;ht=HT;gn=gen;mk=make;um=unmake;f=nm
 NODES+=1
 if NODES>=LIM:ABORT=1;return 0
 if Q>=40:return 0
 ms=gn()
 if not ms:return-100000+ply
 if GP>=400:return 0
 if d<=0 and not ms[0][1]:s=SC+MT*(24-NP)//96;t=s*(40-Q)//16 if Q>24 else s;return(-t if S else t)+len(ms)
 key=H*64+Q;e=tt.get(key);tm=e and e[3]
 if e and e[0]>=d and(e[1]==0 or(e[2]>=b if e[1]==1 else e[2]<=a)):return e[2]
 ms.sort(key=lambda m:-900000*(m==tm)-(90000+m[3]if m[1]else 5000*m[2]+ht[m[4]]));best=-100001;bm=ms[0];a0=a
 for i,m in enumerate(ms):
  mk(m);sc=-f(d-(len(ms)>1)-(i>5 and d>3 and not m[1]),-a-1 if i and d>1 else-b,-a,ply+1)
  if i and d>1 and not ABORT and a<sc<b:sc=-f(d-1,-b,-a,ply+1)
  um()
  if ABORT:return 0
  if sc>best:best,bm=sc,m
  if sc>a:a=sc
  if a>=b:ht[m[4]]+=d*d*(not m[1]);break
 tt[key]=(d,(best<=a0)*2+(best>=b),best,bm)
 return best
def choose(pos,legal,plies):
 global NODES,LIM,ABORT
 if len(legal)==1:return legal[0]
 parse(pos,plies);TT.clear();HT[:]=[0]*1024;NODES=0;ms=gen()
 for d in range(1,41):
  LIM=1<<60 if d==1 else BUDGET;ABORT=0;a=-100001;res=[];bm=ms[0]
  for m in ms:
   make(m);sc=-nm(d-1,-100001,-a,1);unmake()
   if ABORT:break
   res.append((sc,m))
   if sc>a:a=sc;bm=m
  if ABORT:break
  res.sort(key=lambda x:-x[0]);best,ms=bm,[m for sc,m in res]
  if a>99000:break
 return"".join(NM[s]for s in best[0])
post=lambda p,b:json.load(U.urlopen(U.Request(E+p,data=json.dumps(b).encode())))
if __name__=="__main__":
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   L=g["legal_moves"];mv=choose(g["position"],L,g["plies"])
   if mv not in L:mv=min(L)
   g=post("/move",{"game":g["game"],"move":mv})

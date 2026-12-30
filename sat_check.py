"""Second check of the nine computer facts, with a SAT solver. It needs `pip install python-sat` and is not needed for check.py.

    python sat_check.py 1 4        fact 1 with 4 processor cores (facts 1 to 9, see FACTS below)

Every fact says that no family of sets of size <= 5 on the points 0..v-1 covers all pairs with total size <= T.
In facts 6 to 9 there are also outside points. Outside point j lies on at most caps[j] of the sets and takes one of the 5 places there.
For every listed pair (a, b) each of the v points must share a set with a or with b.
UNSAT in every case means that no such family exists. Then the program ends with PROVED, otherwise with an error.

Method: some point has the least possible number R of sets. Call it 0. Its sets are listed up to symmetry (stars), and so is
the choice of the at most T - R*v points that may lie in more than R sets (split). Each case is one question to the solver.
"""
import sys,time,itertools
from multiprocessing import Pool
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool
FACTS=[(12,42,[],[]),(13,47,[],[]),(15,63,[],[]),(16,70,[],[]),(17,77,[],[]),
       (14,56,[4,4],[(0,1)]),(14,57,[4,3],[(0,1)]),(15,64,[3,3],[(0,1)]),(14,58,[3,3,3,3],[(0,1),(2,3)])]
CASES=[25,4,113,52,7,25,95,187,251]   # how many questions each fact leads to
if len(sys.argv)<2 or sys.argv[1] not in list('123456789'):sys.exit(__doc__)
v,T,caps,edges=FACTS[int(sys.argv[1])-1];W=int(sys.argv[2]) if len(sys.argv)>2 else 1
h=len(caps);R=-(-(v-1)//4);G=T-R*v;need=v*(v-1)//2
if not 0<=G<v:sys.exit('the method needs 0 <= T-R*v < v')   # otherwise there may be no point with exactly R sets
def stars():
    # labels = nonempty subsets of the R blocks; count per label; every other point needs >=1 label; block load<=4
    subs=[c for r in range(1,R+1) for c in itertools.combinations(range(R),r)]
    seen=set();out=[]
    perms=list(itertools.permutations(range(R)))
    waste=4*R-(v-1)
    subs2=[c for c in subs if len(c)>1]
    def rec(i,cur,w):
        if i==len(subs2):
            m=sum(cur.values());load=[sum(k for c,k in cur.items() if r in c) for r in range(R)]
            if max(load)>4:return
            singles=v-1-m
            for f in itertools.product(*[range(5-l) for l in load]):
                if sum(f)!=singles:continue
                key=min(tuple(sorted([(tuple(sorted(p[r] for r in c)),k) for c,k in cur.items() if k]+[((p[r],),f[r]) for r in range(R) if f[r]])) for p in perms)
                if key not in seen:seen.add(key);out.append(key)
            return
        for k in range(w//(len(subs2[i])-1)+1):
            if k:cur[subs2[i]]=k
            rec(i+1,cur,w-k*(len(subs2[i])-1))
            cur.pop(subs2[i],None)
    rec(0,{},waste);return out
def maxB():   # most sets with at least two points: fix the numbers of 5s, 4s, 3s and fill up with 2s
    best=0
    for n5 in range(T//5+1):
        for n4 in range((T-5*n5)//4+1):
            for n3 in range((T-5*n5-4*n4)//3+1):
                n2=(T-5*n5-4*n4-3*n3)//2
                if 10*n5+6*n4+3*n3+n2>=need:best=max(best,n5+n4+n3+n2)
    return best
B=maxB()+sum(caps)   # sets with one point matter only if an outside point is in them
def split(st):
    # which points may have more than R blocks: exactly min(G,v-1) of them, spread over the label classes; symmetric spreads are merged
    K=[k for _,k in st];g=min(G,v-1);out={}
    for f in itertools.product(*[range(min(k,g)+1) for k in K]):
        if sum(f)!=g:continue
        key=min(tuple(sorted((tuple(sorted(p[r] for r in c)),k,q) for (c,k),q in zip(st,f))) for p in itertools.permutations(range(R)))
        out[key]=1
    return [(st_,) for st_ in out]
def job(J):
    st0=J[0];st=[(c,k) for c,k,_ in st0];free=[]
    for c,k,q in st0:free+=[1]*q+[0]*(k-q)
    P=IDPool();cl=[];lab=[]
    for c,k in st:lab+=[c]*k
    n=v+h;x={(k,i):P.id(('x',k,i)) for k in range(B) for i in range(n)}
    enc=EncType.totalizer
    am=lambda L,b:cl.extend(CardEnc.atmost(L,b,vpool=P,encoding=enc).clauses)
    al=lambda L,b:cl.extend(CardEnc.atleast(L,b,vpool=P,encoding=enc).clauses)
    for k in range(B):
        am([x[k,i] for i in range(n)],5)
        cl.append([x[k,0]] if k<R else [-x[k,0]])
    for k in range(R):
        for i,c in enumerate(lab,1):cl.append([x[k,i]] if k in c else [-x[k,i]])
    # r_i >= R, and excess of r_i counted by o[i][q] (r_i >= R+q forces o)
    O=[]
    for i in range(1,v):
        L=[x[k,i] for k in range(R,B)];got=len(lab[i-1]);al(L,R-got) if R>got else None
        # sequential counter by hand: c[k][q] = at least q of the first k+1 literals
        mx=(R+G if free[i-1] else R)-got
        cur={}
        for k,l in enumerate(L):
            new={}
            for q in range(1,min(k+1,mx+1)+1):
                y=P.id(('c',i,k,q));new[q]=y
                if q in cur:cl.append([-cur[q],y])
                if q==1:cl.append([-l,y])
                elif q-1 in cur:cl.append([-l,-cur[q-1],y])
            cur=new
        for q in range(R-got+1,mx+1):
            if q>=1 and q in cur:O.append(cur[q])
        if mx+1 in cur:cl.append([-cur[mx+1]])
    if G==0:
        for o in O:cl.append([-o])
    else:am(O,G)
    for j in range(h):am([x[k,v+j] for k in range(B)],caps[j])
    # a point on exactly R blocks has w = 4R-(v-1) spare places. If w = 1 all its blocks have >= 4 points and at most one has exactly 4.
    if 4*R-(v-1)==1 and h==0:
        ex=[i for i in range(1,v) if not free[i-1]]
        for k in range(R,B):
            row=[x[k,i] for i in range(v)]
            for name,m in (('s4',4),('s5',5)):
                y=P.id((name,k))
                for q in CardEnc.atleast(row,m,vpool=P,encoding=enc).clauses:cl.append([-y]+q)
        for k in range(R):
            m=1+sum(1 for c in lab if k in c);cl.append([P.id(('s5',k))] if m==5 else [-P.id(('s5',k))])
        for i in ex:
            for k in range(R,B):cl.append([-x[k,i],P.id(('s4',k))])
            for k,k2 in itertools.combinations(range(B),2):cl.append([-x[k,i],-x[k2,i],P.id(('s5',k)),P.id(('s5',k2))])
    pr={}
    def pair(i,j):
        if (i,j) not in pr:
            L=[]
            for k in range(B):
                a=P.id(('a',k,i,j));cl.append([-a,x[k,i]]);cl.append([-a,x[k,j]]);L.append(a)
            pr[i,j]=L
        return pr[i,j]
    for i,j in itertools.combinations(range(1,v),2):
        if not set(lab[i-1])&set(lab[j-1]):cl.append(pair(i,j)[R:])
    for a,b in edges:
        for z in range(v):cl.append(pair(z,v+a)+pair(z,v+b))
    # rows R.. : lexicographic order (row k >= row k+1), reading the points in the order 1, 2, ...
    def lex(X,Y,tag):
        pre=[]
        for q,(s,u) in enumerate(zip(X,Y)):
            cl.append(pre+[s,-u])
            e=P.id(('e',tag,q));cl.append(pre+[-s,-u,e]);cl.append(pre+[s,u,e]);pre=[-e]
    od=list(range(1,n))
    for k in range(R,B-1):lex([x[k,i] for i in od],[x[k+1,i] for i in od],k)
    for i in range(1,v-1):
        if lab[i-1]==lab[i] and free[i-1]==free[i]:lex([x[k,i] for k in range(R,B)],[x[k,i+1] for k in range(R,B)],('p',i))
    s=Solver(name='cadical153',bootstrap_with=cl);r=s.solve();s.delete();return r
if __name__=='__main__':
    S=[y for s in stars() for y in split(s)];t=time.time();n={}
    print('fact',sys.argv[1],': v =',v,' T =',T,' caps',caps,' pairs',edges,' cases',len(S),flush=True)
    with Pool(W) as p:
        for r in p.imap_unordered(job,S):n[r]=n.get(r,0)+1
    print('   ',{('SAT' if k else 'UNSAT'):c for k,c in n.items()},round(time.time()-t),'s',flush=True)
    if len(S)!=CASES[int(sys.argv[1])-1] or n!={False:len(S)}:sys.exit('NOT PROVED')
    print('PROVED')

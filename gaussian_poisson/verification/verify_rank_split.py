"""Independent numerical checks of rank-splitting ingredients, not the asymptotic theorem."""
import numpy as np
from scipy.linalg import eigh, expm
from itertools import combinations, permutations, product
from math import factorial, prod, sqrt, exp, log
from collections import Counter
rng=np.random.default_rng(20261207)

def parts(n,r,cap=None):
    if r==0:
        if n==0: yield ()
        return
    for k in range(min(n, n if cap is None else cap),-1,-1):
        if n-k <= (r-1)*k:
            for tail in parts(n-k,r-1,k): yield (k,)+tail

def fdim(lam):
    r=len(lam); l=[a+r-i-1 for i,a in enumerate(lam)]
    return factorial(sum(lam))*prod(l[i]-l[j] for i in range(r) for j in range(i+1,r))//prod(factorial(i) for i in l)

def bottom(lam):
    r=len(lam)
    return prod((a+r-i-1)/(a+r-i) for i,a in enumerate(lam))

def rsk(word):
    rows=[]
    for a in word:
        for row in rows:
            j=next((j for j,b in enumerate(row) if b>a),len(row))
            if j==len(row): row.append(a); break
            a,row[j]=row[j],a
        else: rows.append([a])
    return tuple(map(len,rows))

def sign(p): return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))

def direct_bad(r,m):
    # One outlier type r. Antisymmetrizers over r+1 sites have joint kernel
    # exactly the rank <= r Schur sectors. Their sum's support is the bad projector.
    words=[]
    for pos in range(m):
        for w in product(range(r),repeat=m-1): words.append(w[:pos]+(r,)+w[pos:])
    lookup={w:i for i,w in enumerate(words)}; n=len(words)
    H=np.zeros((n,n))
    ps=list(permutations(range(r+1)))
    for sub in combinations(range(m),r+1):
        for p in ps:
            s=sign(p)/factorial(r+1)
            for j,w in enumerate(words):
                z=list(w)
                for i,k in enumerate(sub): z[k]=w[sub[p[i]]]
                H[lookup[tuple(z)],j]+=s
    ev,V=eigh(H); bad=V[:,ev>1e-9]@V[:,ev>1e-9].T
    return words,bad

max_ratio=0; count=0
for r in range(1,5):
    for m in range(r+1,30):
        for l in parts(m-1,r):
            if l[-1]>0:
                actual=fdim(l+(1,))/(m*fdim(l))
            else: actual=0.
            max_ratio=max(max_ratio,abs(bottom(l)-actual)); count+=1
assert max_ratio<1e-14
print('Hook/branching ratios:',count,'max residual',max_ratio,flush=True)
err=0; ntest=0
for r,m in [(1,2),(1,5),(2,3),(2,4),(2,5),(2,6),(3,4),(3,5)]:
    words,bad=direct_bad(r,m)
    for i in range(4):
        p=rng.dirichlet(np.ones(r)*3)
        weights=np.array([prod(p[a] for a in w if a<r)/m for w in words]);
        direct=np.dot(bad.diagonal(),weights)
        predicted=0.
        for w in product(range(r),repeat=m-1):
            l=rsk(w); l=l+(0,)*(r-len(l))
            predicted+=prod(p[a] for a in w)*bottom(l)
        err=max(err,abs(direct-predicted));ntest+=1
        assert abs(direct-predicted)<1e-11
print('Direct antisymmetrizer rank-projector comparisons:',ntest,'max residual',err,flush=True)

# A direct finite-dimensional mark extraction check with noncommuting marks:
# projectors on the one-outlier subspace are identity on the internal mark.
r=2;m=4;q=2
words,bad=direct_bad(r,m)
for i in range(40):
    p=rng.dirichlet([3,3]); weights=np.array([prod(p[a] for a in w if a<r)/m for w in words])
    Z=rng.normal(size=(q,3))+1j*rng.normal(size=(q,3)); mark=Z@Z.conj().T;mark/=np.trace(mark)
    source=np.kron(np.diag(weights),mark); proj=np.kron(bad,np.eye(q)); post=proj@source@proj
    out=np.einsum('iaib->ab',post.reshape(len(words),q,len(words),q))
    assert np.linalg.norm(out-np.trace(post)*mark)<1e-12
print('Complex internal-mark preservation:',40,'passed',flush=True)

# Exact finite-rank failure probabilities for r=2. The two-row Schur polynomial
# is evaluated stably using a geometric sum, also at degenerate p=1/2.
def failure_two(m,p):
    n=m-1;p1=max(p,1-p);p2=1-p1
    ans=mass=0.
    for b in range(n//2+1):
        a=n-b;delta=a-b; f=fdim((a,b));
        logbase=a*log(p1)+b*log(p2)
        if p1==p2: geom=delta+1
        else: geom=-np.expm1((delta+1)*log(p2/p1))/(1-p2/p1)
        pr=exp(log(f)+logbase)*geom
        mass+=pr;ans+=pr*(1-bottom((a,b)))
    assert abs(mass-1)<1e-10
    return ans
for p in [.5,.7,.9]:
    for m in [8,16,32,64,128,256,512,1024]:
        v=failure_two(m,p)
        print(f'failure r=2 p={p:.1f} m={m:4d} {v:.12g} m*failure={m*v:.9g}')

# Generic Schur-complement jets: compare exact small eigenvalue block after
# regular polar transport, for mixtures with independently rotated supports.
from scipy.linalg import polar
max_err=0.;num=0
for i in range(50):
    d=5;r=2; q=d-r
    A=np.diag(rng.dirichlet([3,3]));Z=(rng.normal(size=(q,r))+1j*rng.normal(size=(q,r)))*.2
    K=np.block([[np.zeros((r,r)), -Z.conj().T],[Z,np.zeros((q,q))]])
    V=rng.normal(size=(q,2))+1j*rng.normal(size=(q,2)); E=V@V.conj().T*.04
    b=np.trace(E).real
    D0=np.block([[A,np.zeros((r,q))],[np.zeros((q,r)),np.zeros((q,q))]])
    P=np.diag([1.]*r+[0.]*q);I=np.eye(d)
    for h in [1e-2,3e-3,1e-3]:
        U=expm(h*K);rho=U@np.block([[(1-h*h*b)*A,np.zeros((r,q))],[np.zeros((q,r)),h*h*E]])@U.conj().T
        val,vec=eigh(rho);PP=vec[:,-r:]@vec[:,-r:].conj().T
        W,_=polar(PP@P+(I-PP)@(I-P));S=(W.conj().T@rho@W)[r:,r:]
        max_err=max(max_err,np.linalg.norm(S/h**2-E));num+=1
        assert np.linalg.norm(S/h**2-E)<1e-9
print('Rotating mixed support normal forms:',num,'max scaled residual',max_err)
# Binary mark discrimination example lambda=2, overlap squared=1/2
lam=2.;ov2=.5;D=sum(exp(-lam)*lam**k/factorial(k)*sqrt(1-ov2**k) for k in range(50))
print('Noncommuting mark discrimination lambda=2, overlap^2=1/2: distance',D,'success',(1+D)/2)
print('ALL CHECKS PASSED')

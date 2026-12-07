"""Fresh audit of exact quantum Lebesgue decomposition and tensor mass.
Uses only NumPy/SciPy. No numerical verification of asymptotic channels claimed.
"""
import numpy as np
from scipy.linalg import sqrtm
rng=np.random.default_rng(2026120706)
def adj(a): return a.conj().T
def kron_power(a,n):
    b=np.ones((1,1),dtype=complex)
    for _ in range(n): b=np.kron(b,a)
    return b
def psqrt(a):
    v,u=np.linalg.eigh(a)
    assert min(v)>-1e-10
    return (u*np.sqrt(np.maximum(v,0)))@adj(u)
def norm(a):return np.linalg.norm(a,'fro')
def split(s,idx):
    jdx=np.setdiff1d(np.arange(len(s)),idx)
    a=s[np.ix_(idx,idx)];b=s[np.ix_(jdx,idx)];c=s[np.ix_(jdx,jdx)]
    q=c-b@np.linalg.solve(a,adj(b));sing=np.zeros_like(s);sing[np.ix_(jdx,jdx)]=q
    return s-sing,sing
res=0.; mass=0.;pos=0.;sqrt_res=0.;max_curv=0.;slopes=[]
for case in range(100):
    n=int(rng.integers(2,5));r=int(rng.integers(1,n));q=n-r
    p=rng.uniform(.3,1,r);p/=p.sum();a0=np.diag(p).astype(complex)
    h=rng.normal(size=(r,r))+1j*rng.normal(size=(r,r));h=(h+adj(h))/2;h-=np.trace(h)*np.eye(r)/r
    z=rng.normal(size=(q,r))+1j*rng.normal(size=(q,r));z*=.15
    w=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q));e=w@adj(w);e*=.1/(1+np.trace(e).real)
    # exact analytic model with Schur complement x^2 E and normalization.
    def state(t):
        a=a0+t*.02*h; b=t*z; c=b@np.linalg.solve(a,adj(b))+t*t*e
        return np.block([[a,adj(b)],[b,c]])/(np.trace(a)+np.trace(c))
    t=.05; s=state(t);idx=np.arange(r); ac,sg=split(s,idx)
    a=s[:r,:r];b=s[r:,:r];c=s[r:,r:];root=psqrt(a0);ri=np.linalg.inv(root)
    r0=ri@psqrt(root@a@root)@ri
    l=np.vstack([np.eye(r),b@np.linalg.inv(a)])
    R=l@r0@adj(l);R[r:,r:]+=np.eye(q)
    base=np.zeros_like(s);base[:r,:r]=a0
    sqrt_res=max(sqrt_res,norm(R@base@R-ac));assert min(np.linalg.eigvalsh(R))>0
    assert np.linalg.matrix_rank(ac,tol=1e-10)==r
    for N in (2,3):
        sN=kron_power(s,N);refidx=np.array([i for i in range(n**N) if all(int(v)<r for v in np.base_repr(i,base=n).zfill(N))])
        acN,sgN=split(sN,refidx)
        res=max(res,norm(acN-kron_power(ac,N)))
        mass=max(mass,abs(np.trace(sgN).real-(1-np.trace(ac).real**N)))
        pos=min(pos,min(np.linalg.eigvalsh(sgN)))
    for t in (.01,.005):
        _,sg=split(state(t),idx); err=norm(sg[r:,r:]/t**2-e)
        if t==.01: er1=err
        else: slopes.append(er1/max(err,1e-15))
        max_curv=max(max_curv,err)
assert res<1e-12 and mass<1e-12 and pos>-1e-12 and sqrt_res<1e-12
assert min(slopes)>3.8
print('100 random analytic models, ranks 1 through n-1; 200 exact tensor-split comparisons (N=2,3)')
print('max tensor AC Frobenius residual:',res)
print('max singular mass residual:',mass)
print('minimum singular eigenvalue (roundoff):',pos)
print('max likelihood-ratio reconstruction residual:',sqrt_res)
print('min reduction in curvature residual on halving t:',min(slopes))
print('max scaled curvature residual at tested t:',max_curv)
print('PASS (floating-point); not interval certified')

"""Numerical checks for the spectral regularization bridge and Gaussian limit.
Not a test of the strong LAN channels themselves or a proof of convergence."""
import numpy as np
from scipy.linalg import expm, eigvalsh
from scipy.integrate import quad
from math import sqrt, log, exp
rng=np.random.default_rng(20261207)
def herm(n):
    h=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); return (h+h.conj().T)/2

def psqrt(a):
    v,u=np.linalg.eigh((a+a.conj().T)/2); return (u*np.sqrt(np.maximum(v,0)))@u.conj().T

def rootfid(a,b):
    # singular-value expression avoids spurious sqrt(eps) eigenvalues in rank-deficient cases
    return min(1.,np.linalg.svd(psqrt(a)@psqrt(b),compute_uv=False).sum())

def purif_bures(a,b):
    return np.sqrt(max(0.,2*(1-rootfid(a,b))))

def bd_bound(N,b): return min(1.,sqrt(N)*b)
def gaussian_tv_var(v,w):
    # exact total variation for circular complex Gaussian laws of same mean
    if v==w:return 0.
    v,w=sorted([v,w]); r2=v*w*log(w/v)/(w-v)
    return exp(-r2/w)-exp(-r2/v)

def embed(a,n):
    z=np.zeros((n,n),complex); z[:a.shape[0],:a.shape[1]]=a;return z

max_ratio=0.; maxbase=0.; count=0; maxfid_deficit=0.; max_reverse_tau=0
for i in range(120):
    r=int(rng.integers(2,6)); n=r+int(rng.integers(0,4)); p=rng.uniform(.5,1.5,r); p[:2]=p[0]; p/=p.sum();p=np.sort(p)[::-1]
    A=np.diag(p); pmin=min(p); D=np.linspace(1,-1,r)*pmin/4; V=np.diag(D)
    H=herm(r); H-=np.trace(H)/r*np.eye(r);H*=pmin/(8*max(1.,np.linalg.norm(H,2)))
    Z=rng.normal(size=(n-r,r))+1j*rng.normal(size=(n-r,r));Z*=.35/max(1.,np.linalg.norm(Z,2)) if n>r else 0
    K=np.zeros((n,n),complex); K[r:,:r]=Z; K[:r,r:]=-Z.conj().T
    kh=np.linalg.norm(K,2); hh=np.linalg.norm(H,'fro'); floor=pmin/2
    for eps in [.2,.05,.01,.002]:
        Ae=A+eps*V; taup=A+V; taum=A-(1-eps)*V
        assert min(eigvalsh(taup))>0 and min(eigvalsh(taum))>0
        maxbase=max(maxbase,np.linalg.norm((1-eps)*A+eps*taup-Ae),np.linalg.norm((1-eps)*Ae+eps*taum-A))
        for N in [1,16,256,4096]:
            x=1/sqrt(N); U=expm(x*K)
            s=U@embed(A+x*H,n)@U.conj().T; se=U@embed(Ae+x*H,n)@U.conj().T
            # exact one-copy Bures bound from joint flagged purifications, followed by square-root Lipschitz
            bnd=x*(sqrt(eps)*kh+eps*hh/(2*sqrt(floor)))
            for ss,target,tau in [(s,se,taup),(se,s,taum)]:
                out=(1-eps)*ss+eps*embed(tau,n)
                # numerical error on very small Bures distances: allow 2e-7 absolute
                bb=purif_bures(out,target)
                assert bb<=bnd+2e-7,(bb,bnd)
                if bnd>1e-10: max_ratio=max(max_ratio,bb/bnd)
                count+=1
print('Spectral bridge directional checks:',count)
print('Max baseline mapping Frobenius residual:',maxbase)
print('Max observed Bures error / analytic bound:',max_ratio)
# Verify the exact circular Gaussian TV formula independently by integrating radial densities.
maxerr=0
for _ in range(300):
    v,w=np.exp(rng.uniform(-3,2,2)); exact=gaussian_tv_var(v,w)
    vv,ww=sorted([v,w]); t=vv*ww*log(ww/vv)/(ww-vv)
    numeric=quad(lambda s:.5*abs(exp(-s/v)/v-exp(-s/w)/w),0,t,epsabs=1e-11)[0]+quad(lambda s:.5*abs(exp(-s/v)/v-exp(-s/w)/w),t,np.inf,epsabs=1e-11)[0]
    maxerr=max(maxerr,abs(exact-numeric)); assert abs(exact-numeric)<1e-9
print('Gaussian TV identities: 300; max residual:',maxerr)
# Degenerate pair limit: heterodyne outputs p_i; prepare from p; target P variance p_j.
print('Closing-gap pair, p=1/3, p_i=p+eps/2, p_j=p-eps/2:')
print('eps, thermal_mean, forward_TV, reverse_TV_bound')
for eps in [.1,.03,.01,.003,.001,.0001]:
    p=1/3; pi=p+eps/2; pj=p-eps/2
    print(f'{eps:g} {pj/eps:.8g} {gaussian_tv_var(pi,p):.12g} {gaussian_tv_var(p,pj):.12g}')
# Mode-count and SLD fidelity consistency, including equal eigenvalues and kernel.
maxmetric=0; maxdims=0
for _ in range(500):
    n=int(rng.integers(2,10));r=int(rng.integers(1,n+1));p=rng.uniform(.3,1.4,r);p[:min(3,r)]=p[0];p/=sum(p);p=np.r_[np.sort(p)[::-1],np.zeros(n-r)]
    H=herm(n);H[r:,r:]=0;H[:r,:r]-=np.trace(H)/r*np.eye(r)
    J=sum(2*abs(H[i,j])**2/(p[i]+p[j]) for i in range(n) for j in range(n) if p[i]+p[j]>0)
    diag=sum(H[i,i].real**2/(8*p[i]) for i in range(r)); off=0.; nc=r-1;nth=ncoh=0
    for i in range(r):
        for j in range(i+1,n):
            if j>=r:
                off+=abs(H[j,i])**2/(2*p[i]);ncoh+=1
            elif p[i]==p[j]:
                off+=abs(H[j,i])**2/(4*p[i]);nc+=2
            else:
                off+=abs(H[j,i])**2/(2*(p[i]+p[j]));nth+=1
    maxmetric=max(maxmetric,abs(diag+off-J/8)/max(1,J/8));assert abs(diag+off-J/8)<1e-10*max(1,J)
    assert nc+2*nth+2*ncoh==2*n*r-r*r-1
print('Mode counts and SLD fidelity exponents: 500; max relative residual:',maxmetric)
print('ALL CHECKS PASSED')

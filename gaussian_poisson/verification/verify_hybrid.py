"""Small exact-sector numerical checks, not a proof of asymptotic equivalence.
Uses dense finite Fock sectors with no particle truncation of the rare input.
Fidelity tests evaluate products analytically via tensor multiplicativity.
"""
import itertools as it
import math
import numpy as np
from scipy.linalg import expm, eigvalsh, svdvals
from scipy.stats import binom, poisson

rng = np.random.default_rng(20261207)

def td(a,b):
    return .5*np.sum(np.abs(eigvalsh((a-b+(a-b).conj().T)/2)))

def psd(d):
    a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    b=a@a.conj().T
    return b/np.trace(b).real*rng.uniform(.15,1.8)

def sqrt_psd(a):
    l,v=np.linalg.eigh(a)
    return (v*np.sqrt(np.maximum(l,0)))@v.conj().T

def occupations(m,k):
    if m==1:
        return [(k,)]
    return [(i,)+v for i in range(k+1) for v in occupations(m-1,k-i)]

def hc_basis(n,d,k):
    subs=list(it.combinations(range(n),k))
    marks=list(it.product(range(d),repeat=k))
    cols=[]
    for sub in subs:
        for mark in marks:
            modes=tuple(i*d+j for i,j in zip(sub,mark))
            cols.append(modes)
    return subs,marks,cols

def householder(n):
    a=np.ones(n)/np.sqrt(n); b=np.eye(n)[0]; v=a-b
    return np.eye(n)-2*np.outer(v,v)/np.dot(v,v)

def transform_hc(n,d,k):
    """Second quantization columns for distinct-site input particles."""
    m=n*d; U=np.kron(householder(n),np.eye(d))
    occ=occupations(m,k); lookup={o:i for i,o in enumerate(occ)}
    subs,marks,cols=hc_basis(n,d,k)
    W=np.zeros((len(occ),len(cols)))
    for j,modes in enumerate(cols):
        amp={(0,)*m:1.}
        for c in modes:
            out={}
            for state,v in amp.items():
                for i in range(m):
                    if U[i,c]==0: continue
                    new=list(state); new[i]+=1; new=tuple(new)
                    out[new]=out.get(new,0)+v*U[i,c]*np.sqrt(new[i])
            amp=out
        for state,v in amp.items(): W[lookup[state],j]=v
    assert np.max(np.abs(W.T@W-np.eye(W.shape[1])))<1e-12
    return occ,W,subs,len(marks)

def tensorpow(a,k):
    out=np.array([[1.+0j]])
    for _ in range(k): out=np.kron(out,a)
    return out

def test_rare(n,d,E):
    lam=np.trace(E).real; q=lam/n
    assert q<1
    blocks={}; perp={}; p=mean=0.; norm=0.; maxmark=0.
    resocc={k:occupations((n-1)*d,k) for k in range(n+1)}
    reslookup={k:{o:i for i,o in enumerate(resocc[k])} for k in resocc}
    for k in range(n+1): perp[k]=np.zeros((len(resocc[k]),)*2,complex)
    for k in range(n+1):
        occ,W,subs,md=transform_hc(n,d,k)
        e=tensorpow(E/n,k)*(1-q)**(n-k)
        inp=np.kron(np.eye(len(subs)),e)
        omega=W@inp@W.T
        blocks[k]=(occ,W,omega,e,subs,md)
        diag=omega.diagonal().real
        num=np.array([sum(o[:d]) for o in occ])
        p+=diag[num>0].sum(); mean+=diag@num;norm+=diag.sum()
        for a in set(o[:d] for o in occ):
            ii=[i for i,o in enumerate(occ) if o[:d]==a]
            j=k-sum(a)
            jj=[reslookup[j][occ[i][d:]] for i in ii]
            perp[j][np.ix_(jj,jj)]+=omega[np.ix_(ii,ii)]
        # Exact roundtrip of the original hard-core input.
        maxmark=max(maxmark,np.max(np.abs(W.T@omega@W-inp)))
    assert abs(norm-1)<1e-12
    assert abs(mean-lam/n)<1e-12
    assert p<=mean+1e-12
    distance=mark_error=0.; accepted=0.; mark_blocks=[]
    for k,(occ,W,omega,e,subs,md) in blocks.items():
        reset=np.zeros_like(omega)
        ii=[i for i,o in enumerate(occ) if not any(o[:d])]
        jj=[reslookup[k][occ[i][d:]] for i in ii]
        reset[np.ix_(ii,ii)]=perp[k][np.ix_(jj,jj)]
        distance+=td(reset,omega)
        # Inverse Fourier, hard-core decoding, project site occupancy, keep marks.
        back=W.T@reset@W
        mark=sum(back[i*md:(i+1)*md,i*md:(i+1)*md] for i in range(len(subs)))
        accepted+=np.trace(mark).real
        mark_blocks.append((mark,len(subs)*e))
    # Fallback sends any non-hard-core event to zero mark.
    mark_blocks[0][0][0,0]+=max(0.,1-accepted)
    mark_error=sum(td(a,b) for a,b in mark_blocks)
    assert distance<=2*np.sqrt(q)+1e-12
    assert mark_error<=distance+1e-12
    # Independent binomial–Poisson exact count TV (tail included).
    kk=np.arange(n+1); tv=.5*(np.sum(np.abs(binom.pmf(kk,n,q)-poisson.pmf(kk,lam)))+poisson.sf(n,lam))
    assert tv<=lam*lam/n+1e-12
    return np.array([abs(mean-q),maxmark,distance,mark_error,tv])

out=[]
for n in (2,3,4):
    for j in range(4):
        E=psd(2)
        if j==0: E=np.outer(np.array([1.,1.j]),np.array([1.,1.j]).conj())*.25
        out.append(test_rare(n,2,E))
print('Rare Fock sector checks:',len(out))
print('Max mean occupation residual, hard-core transform recovery residual, actual reset distance, mark-decoding distance, count TV:')
print(np.max(out,axis=0))

# Stronger optional decoupling via independent thermal geometric occupations:
# site TV to vacuum-plus-one state is bounded by 2(tr E/N)^2.
mx=0.
for _ in range(1000):
    q=rng.dirichlet(np.ones(5))*rng.uniform(0,1)
    p0=np.prod(1/(1+q)); one=p0*q/(1+q)
    tv=np.sum(q-one)
    assert tv<=2*np.sum(q)**2+1e-12
    mx=max(mx,tv/(np.sum(q)**2))
print('Thermal comparison tests: 1000, max TV/(total mean)^2 =',mx)

# Fidelity of products using exact finite-state factors and analytic limit.
def factor(N,z,E):
    a=np.zeros((len(z)+1,len(z)+1),complex)
    a[1:,0]=z/np.sqrt(N); a[0,1:]=-z.conj()/np.sqrt(N)
    b=np.zeros_like(a); b[0,0]=np.sqrt(1-np.trace(E).real/N)
    b[1:,1:]=sqrt_psd(E)/np.sqrt(N)
    return expm(a)@b

errs=[]
Ns=[100,1000,10000,100000]
for _ in range(60):
    d=3; z=(rng.normal(size=d)+1j*rng.normal(size=d))*.35
    w=(rng.normal(size=d)+1j*rng.normal(size=d))*.35
    E=psd(d); F=psd(d)
    if _%5==0: E=np.zeros_like(E)
    if _%7==0: F=np.outer(w,w.conj())
    loglim=-.5*np.vdot(z-w,z-w).real-.5*(np.trace(E).real+np.trace(F).real)+svdvals(sqrt_psd(E)@sqrt_psd(F)).sum()
    vals=[]
    for N in Ns:
        f=svdvals(factor(N,z,E).conj().T@factor(N,w,F)).sum()
        vals.append(abs(np.exp(N*np.log(f))-np.exp(loglim)))
    errs.append(vals)
print('Pair fidelity tests:',len(errs),'pairs x',len(Ns),'N values')
print('N, max absolute error, median absolute error')
for i,N in enumerate(Ns): print(N,format(np.max(errs,axis=0)[i],'.10g'),format(np.median(errs,axis=0)[i],'.10g'))
assert np.max(errs,axis=0)[-1]<1e-4
# Exact Helstrom baseline split formula via 2D pure-state vacuum block.
mx=0
for _ in range(1000):
    a,b=rng.uniform(0,4,2); p=np.exp(-b); v=np.array([np.exp(-a/2),np.sqrt(-np.expm1(-a))]); w=np.diag([1.,0.]); mat=w-p*np.outer(v,v)
    obs=.5*(1-p+sum(abs(eigvalsh(mat))))
    theory=.5*(1-p+np.sqrt((1+p)**2-4*p*np.exp(-a)))
    mx=max(mx,abs(obs-theory))
assert mx<1e-12
print('Helstrom reference split tests: 1000, max residual',mx)
print('ALL CHECKS PASSED')

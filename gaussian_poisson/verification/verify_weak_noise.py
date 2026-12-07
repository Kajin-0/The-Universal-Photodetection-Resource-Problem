import math
import numpy as np
from scipy.stats import poisson
from scipy.linalg import polar
rng=np.random.default_rng(49128)

def haar(d):
    q,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
    return q*(np.diag(r)/np.abs(np.diag(r))).conj() # phases do not change projectors

def c(d,k): return (d*d-d/k)/(d*d-1)

def norm_choi(K):
    V=np.array([a.reshape(-1) for a in K]).T
    return V@V.conj().T/K[0].shape[0]

def kraus(d,p):
    # Random near-unitary channel, not necessarily unital. p is a construction scale, not spectral leakage.
    ks=[rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)) for _ in range(3)]
    a=sum(x.conj().T@x for x in ks)
    scale=np.sqrt(p/np.linalg.norm(a,2))
    ks=[x*scale for x in ks]
    ev,U=np.linalg.eigh(np.eye(d)-sum(x.conj().T@x for x in ks))
    return [haar(d)@((U*np.sqrt(ev))@U.conj().T)]+ks

def output(K, v, d,k):
    V=np.array([(a@v).reshape(d*k) for a in K]).T
    return V@V.conj().T

def purity(A): return np.trace(A@A).real

def H(m,p):
    # two-point spectrum, exact sum stable at small p
    return sum((1-p)**(m-j)*p**j for j in range(m+1))

# Depolarizing operator inequality, arbitrary Schmidt coefficients and reference bases.
min_eig=1.; flat_error=0.; tests=0
for d in range(2,9):
    for k in range(1,d+1):
        for rep in range(10):
            w=rng.dirichlet(np.ones(k)) if rep else np.ones(k)/k
            v=haar(d)[:,:k]*np.sqrt(w)
            v=v@haar(k)
            psi=np.outer(v.ravel(),v.ravel().conj())
            tau=v.T@v.conj() # reference reduced state with row-major system x ref convention
            delta=np.kron(np.eye(d)/d,tau)-psi/(d*k)
            ev=np.linalg.eigvalsh(delta)
            min_eig=min(min_eig,ev[0]); tests+=1
            assert ev[0]>-1e-12
            if not rep:
                p=.021
                out=(1-d*d*p/(d*d-1))*psi+d*d*p/(d*d-1)*np.kron(np.eye(d)/d,tau)
                flat_error=max(flat_error,abs(1-np.linalg.eigvalsh(out)[-1]-c(d,k)*p))
assert flat_error<1e-12
print('Schmidt-limited depolarizing PSD tests:',tests,'min eigenvalue:',min_eig,'flat-probe leakage residual:',flat_error)

# Exact twirl via analytical two-copy coefficients, independently evaluated Kraus contractions.
# For qubits test the exact 6-state octahedral projective 2-design (k=1), and k=2.
max_id=0.; bound_count=0; exact_count=0; polar_count=0; polar_scaled=0.
vec=[np.array([1,0]),np.array([0,1]),np.array([1,1])/np.sqrt(2),np.array([1,-1])/np.sqrt(2),np.array([1,1j])/np.sqrt(2),np.array([1,-1j])/np.sqrt(2)]
for d in range(2,7):
 for ps in [.0001,.001,.01,.05]:
  for rep in range(12):
   K=kraus(d,ps); J=norm_choi(K); p=1-np.linalg.eigvalsh(J)[-1]
   # Polar unitary of the dominant canonical Kraus operator, independent of original Kraus gauge.
   ev,vecs=np.linalg.eigh(J)
   L0=(np.sqrt(d*ev[-1])*vecs[:,-1]).reshape(d,d)
   U,_=polar(L0)
   uv=U.reshape(-1)/np.sqrt(d)
   fit=(uv.conj()@J@uv).real
   gap=ev[-1]-fit
   assert -1e-12<=gap<=d*p*p+1e-12
   polar_count+=1; polar_scaled=max(polar_scaled,gap/(d*p*p))
   X=sum(a@a.conj().T for a in K)
   assert np.linalg.norm(X-np.eye(d),'fro')**2 <= 2*d*d*p*p+1e-12
   for k in range(1,d+1):
    f=c(d,k)
    a=(d-1/k)/(d*(d*d-1)); b=(d/k-1)/(d*(d*d-1))
    via=sum(a*abs(np.trace(x.conj().T@y))**2+b*np.linalg.norm(x.conj().T@y,'fro')**2 for x in K for y in K)
    expected=f*purity(J)+(1-f)*purity(X)/d
    max_id=max(max_id,abs(via-expected)); assert abs(via-expected)<1e-12
    for i in range(4):
     out=output(K,haar(d)[:,:k]/np.sqrt(k),d,k)
     q=1-np.linalg.eigvalsh(out)[-1]
     assert q<=d*p+1e-12; bound_count+=1
    if d==2:
     outs=[output(K,v[:,None],2,1) for v in vec] if k==1 else [output(K,np.eye(2)/np.sqrt(2),2,2)]
     exact=np.mean([purity(x) for x in outs]); assert abs(exact-expected)<1e-12
     max_id=max(max_id,abs(exact-expected)); exact_count+=1
     eq=np.mean([1-np.linalg.eigvalsh(x)[-1] for x in outs]); C=f+(1-f)*d
     assert f*p-C*p*p-1e-12<=eq<=f*p+d*d*p*p+1e-12
print('Polar nearest-unitary infidelity bounds:',polar_count,'max gap/(d p^2):',polar_scaled)
print('Twirl / exact design identities:',exact_count,'max residual:',max_id,'individual output leakage bounds:',bound_count)

# Direct symmetric-space acceptance for small spectra via recursion h_m, and analytic bounds.
checks=0
for d in range(2,9):
 for m in [2,3,5,10,30]:
  for i in range(60):
   q=rng.uniform(0,min(.1,1/d)); ev=np.r_[1-q,q*rng.dirichlet(np.ones(d-1))]
   h=np.zeros(m+1);h[0]=1
   for lam in ev:
    for j in range(1,m+1): h[j]+=lam*h[j-1]
   f=1-h[m]; single=(m-1)*q*(1-q)**(m-1)
   assert single-1e-12<=f<=single+math.comb(m,2)*q*q+1e-12
   assert abs(f-(m-1)*q)<=1.5*m*(m-1)*q*q+1e-12
   checks+=1
print('Symmetric-test probability checks:',checks)

# Exact depolarizing block benchmark, no MC. Rank-flat output spectrum is one major + dk-1 equal minors.
# Evaluate h_m by binomial coefficient recurrence (may use large m, fixed dimension).
def flat_sym_pass(d,k,m,p):
 q=c(d,k)*p; n=d*k-1
 w=(1-q)**m; total=w
 for j in range(1,m+1):
  w*= (n+j-1)/j * (q/n)/(1-q)
  total+=w
  if w<1e-22 and j>10:break
 return total
print('Benchmark d=2, b=3, alpha=.05, m=floor(sqrt(N)); power vs minimax limit')
for N in [100,1000,10000,100000,1000000]:
 m=math.isqrt(N); L=N//m
 print(N,m,*[f'{1-.95*flat_sym_pass(2,k,m,3/N)**L:.9f}' for k in [1,2]])
print('limiting powers:',*[1-.95*math.exp(-3*c(2,k)) for k in [1,2]])
print('95% power required b:',*[math.log(19)/c(2,k) for k in [1,2]])
for d in [2,3,4,8,16]:
 print('efficiency d=',d,[(k,c(d,k)) for k in sorted(set([1,2,d])) if k<=d])
print('All checks passed (floating-point).')

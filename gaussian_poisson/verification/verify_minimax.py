"""Component checks for the scalar Gaussian-Poisson minimax theorem."""
import numpy as np
from scipy.stats import poisson
from scipy.special import gammaln
rng=np.random.default_rng(20261207)
# Verify exact risk identity with explicit finite coherent vectors (tail negligible).
n=np.arange(100)
def ket(x):
    return np.exp(-x*x/2)*x**n*np.exp(-gammaln(n+1)/2)
def op(a,r):
    v,w=ket(np.sqrt(a)*r),ket(-np.sqrt(a)*r)
    return r*(np.outer(v,v)-np.outer(w,w))
maxid=maxbound=0.
for _ in range(1000):
    a=rng.uniform(.05,2); T=rng.uniform(.1,2); r,s=rng.uniform(0,T,2)
    v,w=ket(np.sqrt(a)*r),ket(-np.sqrt(a)*r); X,Y=op(a,r),op(a,s)
    rho=(np.outer(v,v)+np.outer(w,w))/2
    risk=np.linalg.norm(Y@v-r*v)**2
    floor=r*r*np.exp(-4*a*r*r)
    excess=(np.linalg.norm((Y-X)@v)**2+np.linalg.norm((Y-X)@w)**2)/2
    maxid=max(maxid,abs(risk-floor-excess))
    bound=(1+2*T*np.sqrt(a))**2*(s-r)**2
    maxbound=max(maxbound,excess/max(bound,1e-300))
    assert abs(risk-floor-excess)<1e-10 and excess<=bound+1e-10
print('1000 explicit coherent-matrix risk identities and excess bounds: PASS')
print('Maximum absolute identity residual:',maxid)
print('Maximum observed excess / Lipschitz bound:',maxbound)
# count-conditioned sign estimator, all k>=ceil(bT²) aggregated at s=T.
def grid_risk(a,b,T,step=0.0002):
    r=np.linspace(0,T,round(T/step)+1)[:,None]; K=int(np.ceil(b*T*T)); k=np.arange(K)[None,:]
    s=np.minimum(np.sqrt(k/b),T); ss=np.concatenate([s,[[T]]],axis=1)
    p=np.concatenate([poisson.pmf(k,b*r*r),poisson.sf(K-1,b*r*r)],axis=1)
    P=np.exp(-a*(r-ss)**2/2); M=np.exp(-a*(r+ss)**2/2); c=np.exp(-2*a*ss*ss)
    # X_s = s(P_s-P_-s), expectation s(P²-M²); second moment s²(P²+M²-2c P M).
    risk=r*r+ss*ss*(P*P+M*M-2*c*P*M)-2*r*ss*(P*P-M*M)
    y=np.sum(p*risk,axis=1)
    mass=np.max(abs(p.sum(axis=1)-1)); idx=np.argmax(y)
    L=4*T+4*T*T*np.sqrt(a+b); envelope=y[idx]+L*step/2
    return float(r[idx,0]),float(y[idx]),float(envelope),mass
for b in (1,5,25,100):
    r,v,upper,mass=grid_risk(1,b,2)
    print(f'b={b}, max grid risk={v:.10f} at r={r:.4f}; analytic mesh envelope={upper:.10f}; max mass residual={mass:.3g}')
    assert v>=1/(4*np.e)-1e-8
print('At a=1,T=2, Gaussian-only van Trees lower bound:',1/(4+np.pi**2/4))
print('Exact strong-leakage floor:',1/(4*np.e))
print('Finite b=1000 analytical upper bound:',1/(4*np.e)+25/1000)
print('All checks passed; floating-point grid envelope is not interval-certified.')

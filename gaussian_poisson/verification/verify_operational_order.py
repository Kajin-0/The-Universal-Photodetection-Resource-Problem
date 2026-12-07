"""Check scalar hybrid testing formulas against direct matrix effects.
Floating-point regression, not a proof of asymptotic equivalence.
"""
import numpy as np
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(20261207)
def roc(p,c,alpha):
    return 1.0 if alpha>c else 1-p+p*(np.sqrt(c*alpha)+np.sqrt((1-c)*(1-alpha)))**2
max_roc=max_sign=0.
for i in range(1000):
    a,b,t=rng.uniform(0,3),rng.uniform(0,3),rng.uniform(.05,2)
    p,c=np.exp(-b*t*t),np.exp(-a*t*t)
    alpha=rng.uniform(0,1)
    v=np.array([np.sqrt(c),np.sqrt(1-c)])
    def power(theta):
        w=np.array([np.cos(theta),np.sin(theta)])
        q=min(1.,alpha/max(w[0]**2,1e-300))
        return 1-p+p*q*abs(w@v)**2
    res=minimize_scalar(lambda theta:-power(theta),bounds=(0,np.pi/2),method='bounded',options={'xatol':1e-14})
    direct=max(-res.fun,power(0),power(np.pi/2),power(np.arccos(np.sqrt(alpha))),power(np.arccos(np.sqrt(c))))
    max_roc=max(max_roc,abs(direct-roc(p,c,alpha)))
    overlap=np.exp(-2*a*t*t)
    x=np.array([1.,0.]); y=np.array([overlap,np.sqrt(1-overlap**2)])
    success=.5+.25*np.linalg.norm(np.outer(x,x)-np.outer(y,y),ord='nuc')
    max_sign=max(max_sign,abs(success-(.5+.5*np.sqrt(1-overlap**2))))
    ap,bp=rng.uniform(0,3,2)
    # Compare complementary probabilities, since success can round to one.
    miss=lambda x:np.exp(-4*x*t*t)/(2*(1+np.sqrt(-np.expm1(-4*x*t*t))))
    assert (miss(ap)>=miss(a) and np.exp(-(ap+bp)*t*t)>=np.exp(-(a+b)*t*t))==(ap<=a and ap+bp<=a+b)
assert max_roc<1e-9 and max_sign<1e-12,(max_roc,max_sign)
print('1000 randomized ROC optimizations; maximum residual',max_roc)
print('1000 Helstrom matrix comparisons; maximum residual',max_sign)
print('1000 scalar order comparisons; PASS')
print('Unit strength sign success',.5+.5*np.sqrt(-np.expm1(-4)))
print('Unit strength zero-false-alarm detection power',-np.expm1(-1))
print('Leakage-to-coherence error lower bound',.5*np.sqrt(-np.expm1(-4)))
for n in (10,100,1000,10000):
    coh=.5+.5*np.sqrt(-np.expm1(2*n*np.log(abs(np.cos(2/np.sqrt(n))))))
    detect=-np.expm1(2*n*np.log(abs(np.cos(1/np.sqrt(n)))))
    print(f'N={n:5d} coherent sign={coh:.12f} leakage sign=0.5 shared detection={detect:.12f}')
print('PASS')

"""WP04 reproducible preprint benchmark, not independent experimental validation."""
import numpy as np
from itertools import product

nu=np.array([743.55,692.44,572.53,432.56,356.81,279.15,262.38,213.79])
p=np.array([256.45,426.87,820.36,792.85,358.37,161.7,485.67,520.75])
angle=np.deg2rad([48.7,5.4,106.,21.,144.,0.,158.5,80.9])
E=np.diag([3.89,2.90]); U=p[:,None]*np.c_[np.cos(angle),np.sin(angle)]
a=U[:,0]**2; b=U[:,1]**2; c=U[:,0]*U[:,1]; m=np.sqrt(a*b)
active=m>1e-10
S=np.ones((2**(active.sum()-1),8))
S[:,np.where(active)[0][1:]]=np.array(list(product([-1,1],repeat=active.sum()-1)))
S[:,~active]=0
truth=np.sign(c)
def LO(s, eps=E, A=a, B=b):
    V=np.c_[np.sqrt(A),s*np.sqrt(B)]
    return np.sqrt(np.linalg.eigvalsh(np.diag(nu**2)+V@np.linalg.solve(eps,V.T)))
ls=np.array([LO(s) for s in S]); true=LO(truth)
published=np.array([271.2,286.5,307.5,391.8,579.3,719.1,778.1,817.0])
d=np.max(abs(ls-true),axis=1); ids=np.argsort(d)
print('static tensor',E+U.T@(U/nu[:,None]**2)); print('model LO',true)
print('reference table LO maximum discrepancy',max(abs(true-published)))
print('number of reflection-inequivalent configurations',len(S))
print('nearest alternative L_inf gap',d[ids[1]],S[ids[1]])
e=np.max(abs(ls-published),axis=1)
print('nearest table sign',S[np.argmin(e)])
print('nearest table error',np.min(e),'second nearest table error',np.sort(e)[1])
assert np.array_equal(S[np.argmin(e)],truth)
assert len(S)==64 and d[ids[1]]>5.2
stat=S@(m/nu**2); sm=np.sum(c/nu**2)
for tol in [.01,.03,.05,.1,.2]: print('static tol',tol,'count',sum(abs(stat-sm)<=tol))
for tol in [.5,1,2,3,5,10]: print('model LO radius',tol,'count',sum(d<=tol))
rng=np.random.default_rng(20261207); worst=0; worst_ref=0
for _ in range(500):
    n=int(rng.integers(1,15)); t=np.sort(rng.uniform(.1,5,n)); V=rng.normal(size=(n,2))
    H=rng.normal(size=(2,2)); H=H.T@H+np.eye(2)
    L=np.linalg.eigvalsh(np.diag(t)+V@np.linalg.solve(H,V.T)); x=-rng.uniform(.1,10)
    G=H+V.T@(V/(t-x)[:,None]); factor=np.linalg.det(H)*np.prod((L-x)/(t-x))
    err=abs(np.linalg.det(G)-factor)/np.linalg.det(G); worst=max(worst,err)
    assert np.isclose(G[0,0]*G[1,1]-factor,G[0,1]**2,rtol=1e-8,atol=1e-9)
    R=np.diag([1,-1]); L2=np.linalg.eigvalsh(np.diag(t)+(V@R)@np.linalg.solve(R@H@R,(V@R).T))
    worst_ref=max(worst_ref,np.max(abs(L-L2)))
    assert err<1e-10
print('random determinant 500/500 worst relative error',worst,'reflection max',worst_ref)

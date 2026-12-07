"""Finite component checks for the mixed-scale limit and compression proof."""
import numpy as np
from scipy.linalg import expm
from scipy.stats import poisson
rng=np.random.default_rng(20261207)

def sqrtm(a):
    p,v=np.linalg.eigh(a)
    return (v*np.sqrt(np.maximum(p,0)))@v.conj().T

def factors(rho,r):
    A=rho[:r,:r];B=rho[r:,:r];L=np.vstack([np.eye(r),np.linalg.solve(A,B.conj().T).conj().T]);W=rho[r:,r:]-B@np.linalg.solve(A,B.conj().T)
    return A,B,W,L@sqrtm(A)/np.sqrt(1-np.trace(W).real)

def cmat(shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
max_curv=max_amp=max_a=max_b=0.
ratios=[]
for _ in range(200):
    n=int(rng.integers(2,6));r=int(rng.integers(1,n));q=n-r
    p=rng.uniform(.3,1,r);p/=p.sum();A=np.diag(p);H=cmat((r,r));H=(H+H.conj().T)/2;H-=np.trace(H).real*np.eye(r)/r;H*=.07/max(1,np.linalg.norm(H));Y=cmat((r,r));Y=(Y+Y.conj().T)/2;Y-=np.trace(Y).real*np.eye(r)/r;Y*=.05/max(1,np.linalg.norm(Y))
    B=cmat((q,r));B*=.08/max(1,np.linalg.norm(B));Z=B@np.linalg.inv(A);K=np.block([[np.zeros((r,r)),-Z.conj().T],[Z,np.zeros((q,q))]])
    M=cmat((q,q));E=M@M.conj().T;E*=.2/np.trace(E).real;M=cmat((q,q));J=M@M.conj().T;J*=.3/np.trace(J).real;F=E+J
    def emb(a):return np.block([[a,np.zeros((r,q))],[np.zeros((q,r)),np.zeros((q,q))]])
    def ker(a):return np.block([[np.zeros((r,r)),np.zeros((r,q))],[np.zeros((q,r)),a]])
    last=None
    for N in (100,400,1600,6400):
        x=N**-.5;y=N**-1;U=expm(x*K)
        rho=(1-y*np.trace(F).real)*U@emb(A+x*H+y*Y)@U.conj().T+y*U@ker(E)@U.conj().T+y*ker(J)
        aux=(1-y*np.trace(F).real)*U@emb(A+x*H)@U.conj().T+y*ker(F)
        an,bn,w,amp=factors(rho,r);_,_,wa,aa=factors(aux,r)
        assert np.linalg.eigvalsh(rho).min()>-1e-13 and abs(np.trace(rho)-1)<1e-12
        assert np.linalg.norm(wa-y*F)<1e-12
        err=np.linalg.norm(N*w-F);erramp=np.sqrt(N)*np.linalg.norm(amp-aa)
        if N==6400:
            max_curv=max(max_curv,err);max_amp=max(max_amp,erramp);max_a=max(max_a,np.linalg.norm(np.sqrt(N)*(an-A)-H));max_b=max(max_b,np.linalg.norm(np.sqrt(N)*bn-B));ratios.append(last[0]/err if err>1e-12 else np.inf)
        last=(err,erramp)
assert max_curv<.02 and max_amp<.01 and max_a<.02 and max_b<.02
print('200 complex mixed-scale families x 4 sample sizes: PASS')
print('At N=6400, max ||N W-F||_F:',max_curv)
print('At N=6400, max sqrt(N)||W_amp-W_aux_amp||_F:',max_amp)
print('At N=6400, max support and offblock tangent residuals:',max_a,max_b)
maxratio=0;maxcubic=0
for _ in range(1000):
    h,l=rng.uniform(0,4,2);t=10**rng.uniform(-4,-1);mu=t*t*h;nu=t*t*l
    w0=np.exp(-nu);w1=w0*nu;w2=poisson.sf(1,nu);r0=poisson.sf(2,mu);r1=-np.expm1(-mu);q0=np.exp(-mu);q12=q0*(mu+mu*mu/2)
    v=np.sqrt([q0,q12,r0]);keep=v.copy();keep[2]=0;z=np.sqrt([1-r1,r1]);zk=z.copy();zk[1]=0
    discard=w0*r0+w1*r1+w2
    dif0=w0*(np.outer(v,v)-np.outer(keep,keep));dif0[0,0]-=discard
    dif1=w1*(np.outer(z,z)-np.outer(zk,zk));direct=np.linalg.norm(dif0,ord='nuc')+np.linalg.norm(dif1,ord='nuc')+w2
    bound=2*w0*np.sqrt(r0)+2*w1*np.sqrt(r1)+w2+discard
    assert direct<=bound+1e-12
    maxratio=max(maxratio,direct/bound);maxcubic=max(maxcubic,direct/t**3)
print('1000 direct block compression checks: PASS')
print('Maximum observed trace-norm error / analytical bound:',maxratio)
print('Maximum observed trace-norm error / |t|^3 (h,l <=4):',maxcubic)
for n in [10,100,1000,10000]:
    u=.8;v=.6;x=u/np.sqrt(n);y=v/n
    rho=(1-y)*np.outer([np.cos(x),np.sin(x)],[np.cos(x),np.sin(x)])+np.diag([0,y]);_,_,w,_=factors(rho,1)
    assert abs(n*w[0,0]-v)<1e-12
    print(f'N={n:5d} raw mean {n*rho[1,1]:.9f}, singular mean {n*w[0,0]:.9f}; predicted raw {u*u+v:.9f}')
print('PASS')

"""Independent finite-dimensional component tests; no numerical SDP solver."""
import itertools, math
import numpy as np
rng = np.random.default_rng(20261207)

def randc(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)
def psd(n,trace):
    a=randc((n,n)); b=a@a.conj().T
    return b*(trace/np.trace(b).real)
def kronlist(xs):
    out=np.ones((1,1),complex)
    for x in xs: out=np.kron(out,x)
    return out

def cp_from_b(b,x,outdim):
    a=(b@x@b.conj().T).reshape(outdim,-1,outdim,b.shape[0]//outdim)
    return np.einsum('iaja->ij',a)

# Test the exact Taylor-jet extraction on arbitrary, not necessarily Gaussian,
# vacuum-preserving Stinespring isometries. Input: vacuum, 2 coherent 1-particle,
# 2 single marks, 3 coherent 2-particle. Output: vacuum, 2 coherent, 2 marks,
# 1 extra; environment dim 3. Exact retained input blocks, lost mass to vacuum.
max_budget=0.; max_first=0.; max_second=0.; max_tp=0.
for _ in range(200):
    w=np.zeros((18,8),complex); w[0,0]=1
    q,_=np.linalg.qr(randc((17,7)));w[1:,1:]=q
    a=w[[3,6],1:3]; b=w[9:15,1:3]; d=w[9:15,3:5]
    z=randc((2,))*.25; e=psd(2,.5)
    zz=np.outer(z,z.conj()); expect=cp_from_b(b,zz,2)+cp_from_b(d,e,2)
    max_budget=max(max_budget,np.linalg.eigvalsh(a.conj().T@a+b.conj().T@b-np.eye(2)).max(),np.linalg.eigvalsh(d.conj().T@d-np.eye(2)).max())
    def out(t):
        c=np.zeros(8,complex); c[0]=1;c[1:3]=t*z
        c[5:]=t*t*np.array([z[0]**2/np.sqrt(2),z[0]*z[1],z[1]**2/np.sqrt(2)])
        rho=np.outer(c,c.conj());rho[3:5,3:5]+=t*t*e
        rho*=np.exp(-t*t*(np.vdot(z,z).real+np.trace(e).real))
        rho[0,0]+=1-np.trace(rho)
        o=(w@rho@w.conj().T).reshape(6,3,6,3)
        return np.einsum('iaja->ij',o)
    h=1e-4;p=out(h);m=out(-h)
    first=(p[1:3,0]-m[1:3,0])/(2*h)
    second=(p[3:5,3:5]+m[3:5,3:5])/(2*h*h)
    max_first=max(max_first,np.max(np.abs(first-a@z)))
    max_second=max(max_second,np.max(np.abs(second-expect)))
    max_tp=max(max_tp,abs(np.trace(p)-1))
assert max_budget<1e-12 and max_first<2e-8 and max_second<2e-8 and max_tp<1e-12
print('Arbitrary vacuum-preserving Stinespring derivative tests: 200/200')
print(f'  maximum first-order extraction residual at h=1e-4: {max_first:.6e}')
print(f'  maximum second-order extraction residual at h=1e-4: {max_second:.6e}')
print(f'  maximum positive budget violation: {max_budget:.6e}')
print(f'  maximum trace residual: {max_tp:.6e}')

# Test quantum Poisson superposition for noncommuting positive marks using
# direct count-conditioned random interleaving, with factorials included.
max_merge=0.; max_noncomm=0.
for _ in range(35):
    f=psd(2,.3);g=psd(2,.5);l=np.trace(f+g).real
    max_noncomm=max(max_noncomm,np.linalg.norm(f@g-g@f))
    for k in range(6):
        actual=np.zeros((2**k,2**k),complex)
        for j in range(k+1):
            for subset in itertools.combinations(range(k),j):
                ss=set(subset)
                weight=np.exp(-l)/(math.factorial(j)*math.factorial(k-j)*math.comb(k,j))
                actual+=weight*kronlist([f if i in ss else g for i in range(k)])
        expected=np.exp(-l)/math.factorial(k)*kronlist([f+g]*k)
        max_merge=max(max_merge,np.max(np.abs(actual-expected)))
assert max_merge<1e-12
print('Noncommuting marked-Poisson superposition sector tests: 210/210')
print(f'  maximum sector residual: {max_merge:.6e}')
print(f'  maximum input commutator norm: {max_noncomm:.6e}')

# Test thinning using random CP-TNI maps, sum input sectors through 18;
# truncation error bounded by scalar Poisson tail (mean 0.8).
max_thin=0.
for _ in range(70):
    e=psd(2,.8); d=randc((6,2));d*=.85/np.linalg.norm(d,2)
    f=cp_from_b(d,e,2);l=np.trace(e).real;lf=np.trace(f).real;lost=l-lf
    for j in range(5):
        actual=sum(np.exp(-l)*math.comb(k,j)*lost**(k-j)/math.factorial(k) for k in range(j,19))*kronlist([f]*j)
        expected=np.exp(-lf)/math.factorial(j)*kronlist([f]*j)
        max_thin=max(max_thin,np.max(np.abs(actual-expected)))
assert max_thin<1e-12
print('Quantum mark thinning sector tests: 350/350')
print(f'  maximum sector residual: {max_thin:.6e}')

# Random coherent amplitude split: isometry and count-dephased B sector,
# explicit environment trace in k-particle sectors.
max_split=0.;max_iso=0.;max_power=0.
for _ in range(60):
    v=randc((8,2));v*=.8/np.linalg.norm(v,2)
    a=v[:2];b=v[2:];l=np.eye(2)-v.conj().T@v
    eig,U=np.linalg.eigh(l);loss=(U*np.sqrt(eig))@U.conj().T
    iso=np.vstack((a,b,loss));max_iso=max(max_iso,np.linalg.norm(iso.conj().T@iso-np.eye(2)))
    z=randc((2,))*.25;az=a@z;bz=b@z;lz=loss@z
    max_power=max(max_power,abs(np.vdot(z,z).real-sum(np.vdot(x,x).real for x in [az,bz,lz])))
    f=cp_from_b(b,np.outer(z,z.conj()),2)
    for k in range(4):
        vec=np.ones(1,complex)
        for _ in range(k):vec=np.kron(vec,bz)
        if k:
            # Each particle's target/environment indices are interleaved.
            vmat=vec.reshape([2,3]*k).transpose(list(range(0,2*k,2))+list(range(1,2*k,2))).reshape(2**k,3**k)
            direct=vmat@vmat.conj().T
        else:direct=np.ones((1,1),complex)
        actual=np.exp(-np.vdot(bz,bz).real)*direct/math.factorial(k)
        expected=np.exp(-np.trace(f).real)*kronlist([f]*k)/math.factorial(k)
        max_split=max(max_split,np.max(np.abs(actual-expected)))
assert max_iso<1e-12 and max_split<1e-12
print('Coherent splitting and environment-traced mark sectors: 240/240')
print(f'  maximum one-particle isometry residual: {max_iso:.6e}')
print(f'  maximum coherent power budget residual: {max_power:.6e}')
print(f'  maximum mark-sector residual: {max_split:.6e}')

# Scalar resource criterion: direct constructive witness, verify against
# inequalities on random inputs/outputs (including source with zero coherence).
accepted=0
for i in range(1000):
    a,b,ap,bp=rng.uniform(0,4,4)
    if i%10==0:a=0;ap=0
    if i%13==0:b=0
    feasible=ap<=a and ap+bp<=a+b
    if feasible:
        f=min(b,bp);psi=bp-f
        assert f<=b+1e-12 and psi<=a-ap+1e-12
        if a>0:
            assert ap/a+psi/a<=1+1e-12
        else: assert psi==0 and ap==0
        accepted+=1
print(f'Scalar budget cases: 1000/1000 ({accepted} feasible constructive cases)')

# Conjugation obstruction and Choi example.
flip=np.array([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])
assert np.array_equal(np.linalg.eigvalsh(flip),[-1.,1.,1.,1.])
print('Transpose Choi eigenvalues:',np.linalg.eigvalsh(flip))
for _ in range(100):
    u,v=randc((2,)),randc((2,))
    assert abs(np.linalg.norm(u-v)-np.linalg.norm(u.conj()-v.conj()))<1e-12
print('Conjugate coherent pair-fidelity tests: 100/100')
print('PASS. Component tests only, not interval-certified or numerical generic SDP.')

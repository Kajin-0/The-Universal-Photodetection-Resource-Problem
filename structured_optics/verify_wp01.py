"""WP01 finite-dimensional sanity tests. NumPy only; no physical Maxwell validation."""
import numpy as np

def main():
    rng = np.random.default_rng(20261207)
    max_excess = -np.inf
    for _ in range(2000):
        d = int(rng.integers(2, 9))
        n = int(rng.integers(2, 20))
        v = rng.normal(size=(n,d)) + 1j*rng.normal(size=(n,d))
        v /= np.linalg.norm(v, axis=1)[:,None]
        P = v[:,:,None]*v[:,None,:].conj()
        A = rng.normal(size=(n,d,d)) + 1j*rng.normal(size=(n,d,d))
        A = A @ A.conj().transpose(0,2,1)
        s,U = np.linalg.eigh(A.sum(axis=0))
        B = (U/s**.5) @ U.conj().T
        M = B @ A @ B
        assert np.linalg.norm(M.sum(axis=0)-np.eye(d)) < 1e-10
        upper = 1 + np.sqrt(np.maximum(0,1-abs(np.sum(v[1:].conj()*v[:-1],axis=1))**2)).sum()
        score = np.einsum('nij,nji->',P,M).real
        max_excess = max(max_excess,score-upper)
        assert score <= upper+1e-10
    max_defect = 0.
    min_slack = np.inf
    for alpha in np.linspace(0,np.pi,501):
        theta = np.linspace(-alpha/2,alpha/2,1001)
        v = np.stack([np.cos(theta),np.sin(theta)],axis=1)
        P = v[:,:,None]*v[:,None,:]
        if alpha <= np.pi/2:
            Y = (np.eye(2)*(1+np.sin(alpha))+np.diag([np.cos(alpha),-np.cos(alpha)]))/2
            D = P[-1]-P[0]
            w,U = np.linalg.eigh(D)
            M = U[:,1:2] @ U[:,1:2].T
            score = np.trace(M@P[-1]+(np.eye(2)-M)@P[0])
        else:
            Y = np.eye(2)
            # Explicit orthogonal witness at two admissible angles.
            a = np.array([np.cos(-np.pi/4),np.sin(-np.pi/4)])
            b = np.array([np.cos(np.pi/4),np.sin(np.pi/4)])
            Pa,Pb = np.outer(a,a),np.outer(b,b)
            assert np.linalg.norm(Pa+Pb-np.eye(2)) < 1e-12
            score = np.trace(Pa@Pa+Pb@Pb)
        min_slack = min(min_slack,np.linalg.eigvalsh(Y-P).min())
        max_defect = max(max_defect,abs(score-np.trace(Y)))
    assert min_slack >= -1e-12
    assert max_defect < 1e-12
    print("Random POVMs 2000/2000; max excess",max_excess,
          "; arc samples 501x1001; minimum dual slack",min_slack,
          "; max witness defect",max_defect)

if __name__ == "__main__":
    main()

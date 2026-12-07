"""WP02: LP duality, four-line exact benchmark, causal finite-width witness.
Requires NumPy/SciPy. All frequencies dimensionless (omega / omega_ref).
"""
import numpy as np
from scipy.optimize import linprog
from scipy.integrate import quad

def check_lp():
    rng = np.random.default_rng(20261207)
    gap = 0.
    for _ in range(300):
        n = int(rng.integers(3, 30))
        t = rng.uniform(.1, 5, n)
        w = rng.uniform(-1, 1, n)
        m = rng.uniform(.01, 2, n)
        A = np.stack([np.ones(n), t])
        p = linprog(-w, A_eq=A, b_eq=[0, 0], bounds=list(zip(-m, m)), method='highs')
        d = linprog(np.r_[0., 0., m], A_ub=np.block([[-A.T, -np.eye(n)], [A.T, -np.eye(n)]]),
                    b_ub=np.r_[-w, w], bounds=[(None,None)]*2+[(0,None)]*n, method='highs')
        assert p.success and d.success
        assert np.max(abs(A@p.x)) < 1e-8
        gap = max(gap,abs(-p.fun-d.fun))
        assert abs(-p.fun-d.fun) < 1e-8
    print('LP 300/300, maximum primal-dual gap:', gap)

def kernel(x, r, gamma):
    return (2/np.pi)*gamma*x*x/((r*r-x*x)**2+gamma*gamma*x*x)

def main():
    check_lp()
    t=np.arange(1.,5.)
    w=np.array([1.,1.,-1.,-1.])
    c=np.array([-1/3,1,-1,1/3])
    assert np.allclose([c.sum(),t@c],[0,0])
    assert np.isclose(w@c,4/3)
    assert np.isclose(np.abs(w-(5/3-2*t/3)).sum(),4/3)
    assert np.min(np.linalg.eigvalsh(np.array([[[1,z],[z,1]] for z in c])))>=0
    r=1/np.sqrt(t)
    cut=1/np.sqrt(2.5)
    for g in [.1,.03,.01,.003,.001]:
        areas=[]; stat=[]; scores=[]
        for ri in r:
            def f(x): return kernel(x,ri,g*ri)
            def integ(fn):
                return sum(quad(fn,a,b,epsabs=1e-10,epsrel=1e-10,limit=400)[0] for a,b in [(0,min(cut,ri)),(min(cut,ri),max(cut,ri)),(max(cut,ri),np.inf)])
            areas.append(integ(f))
            stat.append(integ(lambda x: f(x)/x**2))
            scores.append(1-2*quad(f,0,cut,points=[ri] if ri<cut else None,epsabs=1e-10,limit=400)[0])
        assert np.max(abs(np.array(areas)-1))<1e-8
        assert np.max(abs(np.array(stat)-t))<1e-8
        score=np.dot(scores,c)
        print(f'gamma/omega={g:.3g}, baseline=4, cross={score:.9f}, ratio={1+score/4:.9f}')
    assert abs(score-4/3)<.01

if __name__=='__main__': main()

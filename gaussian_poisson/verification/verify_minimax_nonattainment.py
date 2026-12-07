import numpy as np
from scipy.special import gammaln
from scipy.stats import poisson
rng=np.random.default_rng(20261207)
n=np.arange(100)
def ket(z): return np.exp(-z*z/2)*z**n*np.exp(-gammaln(n+1)/2)
def cats(a,r):
    v,w=ket(np.sqrt(a)*r),ket(-np.sqrt(a)*r); c=np.exp(-2*a*r*r)
    e=(v+w)/np.sqrt(2*(1+c));o=(v-w)/np.sqrt(2*(1-c))
    x=r*np.sqrt(-np.expm1(-4*a*r*r));weights=np.array([(1+c)/2,(1-c)/2]);X=r*(np.outer(v,v)-np.outer(w,w))
    return e,o,x,weights,X
mx=0.;ratio=0.
for _ in range(1000):
    a=rng.uniform(.1,3);s=1/(2*np.sqrt(a));r=s*rng.uniform(.4,.999);e,o,x,ws,X=cats(a,s);ee,oo,xx,wr,XX=cats(a,r)
    A=x*(e@ee)-xx*(o@oo);B=x*(o@oo)-xx*(e@ee);G=wr@np.array([A*A,B*B]);C=max(wr[0]/ws[1],wr[1]/ws[0]);
    # arbitrary Hermitian observable on span plus extra directions
    Z=rng.normal(size=(100,4));Y=(Z@Z.T)/(100*4)-.25*np.eye(100)
    ds=ws@np.array([np.linalg.norm((Y-X)@e)**2,np.linalg.norm((Y-X)@o)**2]);dr=wr@np.array([np.linalg.norm((Y-XX)@ee)**2,np.linalg.norm((Y-XX)@oo)**2]);rhs=np.sqrt(C*ds)+np.sqrt(dr)
    assert np.sqrt(G)<=rhs+1e-12;ratio=max(ratio,np.sqrt(G)/rhs)
print('1000 arbitrary-observable overlap inequalities PASS; max lhs/rhs',ratio)
C0=(1+np.exp(-.5))/(1-np.exp(-.5));c0=(np.sqrt(.75*np.e/(np.e-1))-np.sqrt(2/np.e))**2/(16*(1+np.sqrt(C0))**2)
print('Universal asymptotic lower coefficient',c0)
for b in (10,100,1000,10000,100000):
    a=1.;s=.5;h=.25/np.sqrt(b);r=s-h;e,o,x,ws,X=cats(a,s);ee,oo,xx,wr,XX=cats(a,r);A=x*(e@ee)-xx*(o@oo);B=x*(o@oo)-xx*(e@ee);G=wr@np.array([A*A,B*B]);C=max(wr[0]/ws[1],wr[1]/ws[0]);gap=s*s*np.exp(-4*a*s*s)-r*r*np.exp(-4*a*r*r);q=1-np.sqrt(-np.expm1(-b*h*h));lower=max(0,np.sqrt(q*G)-np.sqrt(gap))**2/(1+np.sqrt(C))**2
    print(f'b={b:6d} lower excess={lower:.12g}, b*lower={b*lower:.12g}, G/h²={G/h**2:.9f}, gap/h²={gap/h**2:.9f}')
    assert lower>0
# Check finite N squared root fidelities via qubit eigenvalues/determinants.
err=0.
for _ in range(1000):
    a,b=rng.uniform(0,5,2);u=rng.uniform(-2,2);N=int(rng.integers(30,1000));w=b*u*u/N;theta=np.sqrt(a)*u/np.sqrt(N);v=np.array([np.cos(theta),np.sin(theta)]);vm=v*np.array([1,-1]);p=(1-w)*np.outer(v,v)+np.diag([0,w]);q=(1-w)*np.outer(vm,vm)+np.diag([0,w]);f2=np.trace(p@q)+2*np.sqrt(max(0,np.linalg.det(p)*np.linalg.det(q)));expect=1-(1-w)**2*np.sin(2*theta)**2;err=max(err,abs(f2-expect),abs(p[0,0]-(1-w)*np.cos(theta)**2));assert abs(f2-expect)<1e-12
print('1000 qubit fidelity identities PASS; max squared-fidelity residual',err)

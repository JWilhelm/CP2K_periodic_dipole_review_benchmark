import numpy as np
rng=np.random.default_rng(7460); tp=2*np.pi
def pbc(r,h): s=np.linalg.solve(h,r); return h@(s-np.rint(s))
def old(r,v,q,h,rc,vc):
    hi=np.linalg.inv(h); rc=pbc(rc,h); Q=q.sum(); a=tp*hi@rc; da=tp*hi@vc
    zp=np.exp(1j*a)**Q; dzp=Q*(1j*np.exp(1j*a))**(Q-1)*da
    g=np.ones(3,complex); d=np.zeros(3,complex)
    for ri,vi,qi in zip(r,v,q):
        t=tp*hi@pbc(ri,h); dt=tp*hi@vi
        z=np.exp(1j*t)**(-qi); dz=-qi*(1j*np.exp(1j*t))**(-qi-1)*dt
        d=d*z+g*dz; g=g*z
    d=d*zp+g*dzp; g=g*zp; t=g.imag/g.real
    return h@(-np.arctan(t))/tp, h@(-(1/(1+t*t))*(d.imag*g.real-g.imag*d.real)/g.real**2)/tp
def new(r,v,q,h,rc,vc,wrap=False):
    hi=np.linalg.inv(h); rc=pbc(rc,h); Q=q.sum(); a=tp*hi@rc; da=tp*hi@vc
    zp=np.exp(-1j*Q*a); dzp=-Q*(np.sin(Q*a)+1j*np.cos(Q*a))*da
    g=np.ones(3,complex); d=np.zeros(3,complex)
    for ri,vi,qi in zip(r,v,q):
        t=tp*hi@(pbc(ri,h) if wrap else ri); dt=tp*hi@vi
        z=np.exp(1j*qi*t); dz=qi*(-np.sin(qi*t)+1j*np.cos(qi*t))*dt
        d=d*z+g*dz; g=g*z
    d=d*zp+g*dzp; g=g*zp
    return h@np.arctan2(g.imag,g.real)/tp, h@((g.real*d.imag-g.imag*d.real)/abs(g)**2)/tp
def ref(r,v,q,rc,vc): return (q[:,None]*(r-rc)).sum(0),(q[:,None]*(v-vc)).sum(0)
N=2000; bad={k:0 for k in("old mu","old dmu","new mu","new dmu","new dmu vs finite diff","new with atoms wrapped")}
for k in range(N):
    n=rng.integers(2,30); h=np.diag(rng.uniform(8,25,3))+(k%2)*np.triu(rng.uniform(-4,4,(3,3)),1)
    r=rng.uniform(-1.5,1.5,(n,3))@h.T; v=rng.normal(0,1e-3,(n,3)); q=rng.normal(0,.5,n); Q=rng.integers(-2,3); q+=(Q-q.sum())/n
    rc=rng.uniform(-20,20,3); vc=rng.normal(0,1e-3,3); m,dm=ref(r,v,q,rc,vc)
    with np.errstate(all='ignore'): o=old(r,v,q,h,rc,vc)
    w=new(r,v,q,h,rc,vc); ww=new(r,v,q,h,rc,vc,True)
    e=lambda x:np.abs(pbc(x-m,h)).max()>1e-7
    dt=1e-3; fd=pbc(new(r+dt*v,v,q,h,rc+dt*vc,vc)[0]-new(r-dt*v,v,q,h,rc-dt*vc,vc)[0],h)/(2*dt)
    bad["old mu"]+=e(o[0]); bad["old dmu"]+=not np.allclose(o[1],dm,rtol=0,atol=1e-9)
    bad["new mu"]+=e(w[0]); bad["new dmu"]+=not np.allclose(w[1],dm,rtol=0,atol=1e-9)
    bad["new dmu vs finite diff"]+=not np.allclose(w[1],fd,rtol=0,atol=1e-7); bad["new with atoms wrapped"]+=e(ww[0])
print("random cells, wrong modulo lattice vectors, of",N,bad)
b=1/0.529177210544; L=8*b; h=np.eye(3)*L
r=np.array([[6*b,0,0],[3*b,0,0]]); v=np.array([[2e-4,0,0],[0,0,0]]); z=np.zeros(3)
q0=4.39154176/(3*b); q=np.array([q0,-q0]); print("NaCl q from ref",q0,"-> dmu",q0*2e-4)
for f in(old,new): print(f.__name__,[x[0] for x in f(r,v,q,h,z,z)])
print("new, Na wrapped",new(r,v,q,h,z,z,True)[0][0])
# COM reference, ion: OH- (Q=-1), one H crosses cell boundary at +L/2
def com(r,m,fold): 
    x=np.array([pbc(a,h) for a in r]) if fold else r; return (m[:,None]*x).sum(0)/m.sum()
m=np.array([15.999,1.008]); q=np.array([-1.2,.2])
for x in (L/2-.01,L/2+.01):
    r=np.array([[x-1.8,0,0],[x,0,0]]); v0=np.zeros((2,3))
    print("OH- H at L/2%+.2f"%(x-L/2),"atoms folded in COM:",new(r,v0,q,h,com(r,m,True),z)[0][0]," whole COM, then wrapped:",new(r,v0,q,h,com(r,m,False),z)[0][0])
# efield_tb_berry: (exp(i t))**q  versus exp(i q t)
for x in (L/2-.01,L/2+.01):
    t=tp*x/L; print("field energy phase*L/2pi, q=.4:", np.angle(np.exp(1j*t)**.4)*L/tp, np.angle(np.exp(.4j*t))*L/tp)

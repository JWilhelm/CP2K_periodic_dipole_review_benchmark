import re,numpy as np
def rd(t,p):
    s=open(f"runs_{t}/water_{p}/water_{p}.out").read(); g=lambda k:np.array([[float(x) for x in l.split()] for l in re.findall(r"TB_DIPOLE\| "+k+r" \[a.u.\](.*)",s)])
    return g("Moment"),g("Derivative")
L=12.4138/0.529177210544; w=lambda x:x-L*np.rint(x/L)
r,dr=rd("before","F"); r2,_=rd("after","F"); print("steps",len(r),"F before=after",abs(r-r2).max()," max |dipole| ref",abs(r).max(),"L/2",L/2)
for t in("before","after"):
    m,d=rd(t,"T"); e=abs(w(m-r)).max(1); j=abs(np.diff(m,axis=0)).max(1); jw=abs(w(np.diff(m,axis=0))).max(1)
    print(t,"wrong steps",(e>1e-4).sum(),"max err",e.max(),"jumps>1",(j>1).sum(),"not lattice:",(jw>1).sum(),"max deriv err",abs(d-dr).max(),"max deriv",abs(dr).max())
dt=0.5/0.02418884326; fd=(r[2:]-r[:-2])/(2*dt)
print("rms finite difference of ref dipole",np.sqrt((fd**2).mean()),"rms printed derivative",np.sqrt((dr[1:-1]**2).mean()),"rms difference",np.sqrt(((fd-dr[1:-1])**2).mean()), "corr",np.corrcoef(fd.ravel(),dr[1:-1].ravel())[0,1])

# all-trans alkanes along x, centred at the origin of a 16 Angstrom cell, non-periodic molecular dipole, reference zero
import math
s=open("inp/mol_decane_ZERO_F.inp").read(); a,b=s.index("    &COORD"),s.index("    &END COORD")
cc=1.53; th=math.radians(56.0); dx=cc*math.sin(th); dy=cc*math.cos(th)
for n in (2,4,6,8,10):
    al=[]
    for i in range(n):
        x=(i-(n-1)/2)*dx; y=(dy/2 if i%2 else -dy/2); sg=1 if i%2 else -1
        al.append(("C",x,y,0.0)); al+=[("H",x,y+sg*.63,.89),("H",x,y+sg*.63,-.89)]
        if i in (0,n-1): al.append(("H",x+(-1 if i==0 else 1)*.90,y-sg*.62,0.0))
    xs=[t[1] for t in al]; print("C%d"%n,"length %.2f"%(max(xs)-min(xs)),"farthest atom from first atom %.2f"%max(abs(x-xs[0]) for x in xs))
    t=s[:a]+"    &COORD\n"+"".join("      %s %.6f %.6f %.6f MOL\n"%q for q in al)+s[b:]
    open(f"alkanes/c{n}.inp","w").write(t.replace("mol_decane_ZERO_F",f"c{n}"))

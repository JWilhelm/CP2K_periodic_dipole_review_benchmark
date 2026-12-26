import math
s=open("0000_build/source/tests/QS/regtest-gpw-4/H2O-debug-6.inp").read()
w1=[("O",0,0,0),("H",0,0,1.0),("H",0.942809,0,-0.333333)]
def w(name,atoms,lsd,per,ref,q=0,cell=8.0):
    t=s.replace("PROJECT H2O-debug-6","PROJECT "+name)
    if not lsd: t=t.replace("    LSD\n","")
    t=t.replace("  &DFT\n",f"  &DFT\n    CHARGE {q}\n",1)
    t=t.replace("PERIODIC T",f"PERIODIC {per}\n          REFERENCE {ref}")
    t=t.replace("      &PRINT\n","      &PRINT\n        &TOTAL_DIPOLE\n          PERIODIC %s\n          REFERENCE %s\n        &END TOTAL_DIPOLE\n"%(per,ref),1)
    t=t.replace("ABC 8.0 8.0 8.0",f"ABC {cell} {cell} {cell}")
    a,b=t.index("    &COORD"),t.index("    &END COORD")
    t=t[:a]+"    &COORD\n"+"".join("      %s %.6f %.6f %.6f %s\n"%x for x in atoms)+t[b:]
    c=t.index("    &KIND H"); t=t[:c]+"    &KIND C\n      BASIS_SET SZV-GTH-PADE\n      POTENTIAL GTH-PADE-q4\n    &END KIND\n"+t[c:]
    open("inp/"+name+".inp","w").write(t)
sh=lambda at,d,m:[(e,x+d[0],y+d[1],z+d[2],m) for e,x,y,z in at]
w2=[("O",-1.617979,-0.948062,-2.341650,"H2O2"),("H",-2.529195,-1.296822,-2.122437,"H2O2"),("H",-1.534288,-0.833088,-3.331486,"H2O2")]
# all-trans decane along x, centred at the origin, in a 16 Angstrom cell: longer than half of the cell, but not cut
n=10; al=[]; cc=1.53; th=math.radians(56.0); dx=cc*math.sin(th); dy=cc*math.cos(th)
for i in range(n):
    x=(i-(n-1)/2)*dx; y=(dy/2 if i%2 else -dy/2); sg=1 if i%2 else -1
    al.append(("C",x,y,0.0)); al+= [("H",x,y+sg*.63,.89),("H",x,y+sg*.63,-.89)]
    if i in(0,n-1): al.append(("H",x+(-1 if i==0 else 1)*.90,y-sg*.62,0.0))
for per in "TF":
    for ref in("ZERO","COM"):
        for lsd in(0,1): w(f"mol_wat_{'uks' if lsd else 'rks'}_{ref}_{per}",sh(w1,(0,0,0),"H2O1")+w2,lsd,per,ref)
        w(f"mol_cut_{ref}_{per}",sh(w1,(3.6,0,0),"H2O1"),0,per,ref)
        w(f"mol_oh_{ref}_{per}",[("O",1,.5,0,"OH"),("H",1.97,.5,0,"OH")],0,per,ref,q=-1)
        w(f"mol_decane_{ref}_{per}",[(*a,"DEC") for a in al],0,per,ref,cell=16.0)

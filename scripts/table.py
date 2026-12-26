# writes the tables of the README from the CP2K outputs
import re,glob,os
def mol(f):
    l=open(f,errors="replace").read().split("# molecule nr,")[1].splitlines()[1:]
    out=[]
    for x in l:
        w=x.split()
        if len(w)!=6 or not w[0].isdigit(): break
        out.append((float(w[1]),float(w[5])))
    return out
fm=lambda m:"; ".join("%.2f"%d for _,d in m); fq=lambda m:"; ".join("%+.0f"%q if abs(q)>.5 else "0" for q,_ in m)
print("### Alkanes (non-periodic, reference zero, 16 Å cell)\n\n| molecule | before (D) | after (D) |\n|---|---|---|")
for n,na in((2,"C₂H₆"),(4,"C₄H₁₀"),(6,"C₆H₁₄"),(8,"C₈H₁₈"),(10,"C₁₀H₂₂")):
    print("| %s | %s | %s |"%(na,*[fm(mol(f"alkanes/{t}/c{n}/c{n}.out")) for t in("before","after")]))
sysn={"wat_rks":"water dimer, closed shell","wat_uks":"water dimer, open shell (LSD)","cut":"water, cut by the cell boundary","oh":"OH⁻","decane":"decane, 16 Å cell"}
print("\n### Molecules (|dipole| in D, one value per molecule; charge in e)\n\n| system | reference | dipole | before | after | charge before | charge after |\n|---|---|---|---|---|---|---|")
for k,v in sysn.items():
    for r in("ZERO","COM"):
        for p,pn in(("F","non-periodic"),("T","periodic")):
            a,b=[mol(f"runs_{t}/mol_{k}_{r}_{p}/mol_{k}_{r}_{p}.out") for t in("before","after")]
            print(f"| {v} | {r} | {pn} | {fm(a)} | {fm(b)} | {fq(a)} | {fq(b)} |")
print("\n### xTB (x component in a.u.)\n\n| system | reference | dipole | before | after |\n|---|---|---|---|---|")
g=lambda t,n:"%.4f"%float(re.search(r"TB_DIPOLE\| Moment \[a.u.\]\s+(\S+)",open(f"runs_{t}/{n}/{n}.out",errors="replace").read()).group(1))
L=[("NaCl, input of the new regtest","ZERO","nacl_%s")]+[(f"OH⁻, H at {x} Å",r,f"oh_{r}_{i}_%s") for r in("ZERO","COM") for i,x in(("in",3.98),("out",4.02))]
for a,r,n in L:
    for p,pn in(("F","non-periodic"),("T","periodic")): print(f"| {a} | {r} | {pn} | {g('before',n%p)} | {g('after',n%p)} |")

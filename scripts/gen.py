import re
src=open("0000_build/source/benchmarks/QS/H2O-64.inp").read()
co=re.search(r"&COORD(.*?)&END COORD",src,re.S).group(1)
def inp(name,cell,coord,per,q=0,ref="ZERO",steps=0,vel="",dt=0.5):
    open(f"inp/{name}.inp","w").write(f"""&GLOBAL
  PROJECT {name}
  RUN_TYPE MD
  PRINT_LEVEL LOW
&END GLOBAL
&MOTION
  &MD
    ENSEMBLE NVE
    STEPS {steps}
    TIMESTEP {dt}
    TEMPERATURE 300
  &END MD
&END MOTION
&FORCE_EVAL
  METHOD Quickstep
  &DFT
    CHARGE {q}
    &PRINT
      &MOMENTS ON
        PERIODIC {per}
        REFERENCE {ref}
        FILENAME __STD_OUT__
      &END MOMENTS
    &END PRINT
    &QS
      METHOD xTB
      &XTB
        DO_EWALD T
      &END XTB
    &END QS
    &SCF
      EPS_SCF 1.E-8
      MAX_SCF 200
      SCF_GUESS MOPAC
    &END SCF
  &END DFT
  &SUBSYS
    &CELL
      ABC {cell}
    &END CELL
    &COORD
{coord}
    &END COORD
{vel}
  &END SUBSYS
&END FORCE_EVAL
""")
nv="    &VELOCITY\n      0.0002 0.0 0.0\n      0.0 0.0 0.0\n    &END VELOCITY"
for per in "TF":
    inp("nacl_"+per,"8.0 8.0 8.0","Na 6.0 0.0 0.0\nCl 3.0 0.0 0.0",per,vel=nv)
    inp("water_"+per,"12.4138 12.4138 12.4138",co.strip("\n"),per,steps=60)
    for ref in("ZERO","COM"):
        for t,x in(("in",3.98),("out",4.02)):
            inp(f"oh_{ref}_{t}_{per}","8.0 8.0 8.0",f"O {x-0.97} 0.0 0.0\nH {x} 0.0 0.0",per,q=-1,ref=ref,vel="    &VELOCITY\n      0.0 0.0 0.0\n      0.0 0.0 0.0\n    &END VELOCITY")

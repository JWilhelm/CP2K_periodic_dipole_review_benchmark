#!/bin/bash
# run.sh <before|after>: all inputs, 6 at a time with 2 ranks x 1 thread; water MD with 4 ranks
N=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/78_review_pr7460_dipole; B=$N/0000_build; R=$B/runtime_$1
L=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/54_Claude/gw_p43_rpa_rirs_small_cell_full_kp/0000_build_noctua_f2/libint_l7/install
module --force purge >/dev/null 2>&1; module load DefaultModules toolchain foss/2025b >/dev/null 2>&1
export LD_LIBRARY_PATH=$R:$L/lib:$LD_LIBRARY_PATH CP2K_DATA_DIR=$B/source/data OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
W=$N/runs_$1; mkdir -p $W; cd $W; export R N W
one(){ f=$1; n=2; [[ $f == water* ]] && n=4; mkdir -p $W/$f; cd $W/$f; nice -n 10 mpirun --bind-to none -n $n $R/cp2k.psmp -i $N/inp/$f.inp -o $f.out > err 2>&1; echo "$f exit $?"; }
export -f one; ls $N/inp | sed 's/.inp$//' | xargs -P 6 -I{} bash -c 'one {}' > $W/summary.txt; echo ALLDONE >> $W/summary.txt

#!/bin/bash
# Noctua 2 login node: CP2K psmp with foss/2025b (GCC 14.3), own fresh clone. Usage: COMMIT=<sha> R=runtime_<tag> NJ=32 ./build_gcc.sh
set -uo pipefail
D=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/78_review_pr7460_dipole/0000_build
S=/opt/software/pc2/SPACK/spack/opt/spack/linux-zen3
R=${R:-runtime_master}; NJ=${NJ:-32}; COMMIT=${COMMIT:-HEAD}
module --force purge >/dev/null 2>&1; module load DefaultModules toolchain foss/2025b >/dev/null 2>&1
export TMPDIR=$D/tmp; mkdir -p $TMPDIR; cd $D
CM=/opt/software/pc2/EB-SW/software/CMake/3.31.8-GCCcore-14.3.0/bin/cmake
W=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/30_cp2k_magnetic_scf/0000_build_noctua_merge8/deps/libwignernj-0.8.0
date; hostname; gfortran --version | head -1
[ -d $D/source ] || git clone -q https://github.com/cp2k/cp2k.git $D/source || exit 1

git -C $D/source log --oneline -1
[ -f $D/build/CMakeCache.txt ] || $CM -S $D/source -B $D/build \
  -DBUILD_SHARED_LIBS=ON -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_COMPILER=$(which gcc) -DCMAKE_CXX_COMPILER=$(which g++) -DCMAKE_Fortran_COMPILER=$(which gfortran) \
  -DCP2K_BLAS_INTERFACE=32bits -DCP2K_BLAS_THREADING=gnu-thread -DCP2K_BLAS_VENDOR=OpenBLAS \
  -DCP2K_SCALAPACK_VENDOR=GENERIC -DCP2K_USE_ACCEL=NONE -DCP2K_WITH_GPU=NONE -DCP2K_USE_MPI=ON \
  -DCP2K_USE_LIBINT2=ON -DCP2K_USE_LIBXC=ON -DCP2K_USE_DBCSR_CONFIG=ON -DCP2K_USE_SPGLIB=OFF \
  -DCP2K_USE_GREENX=OFF -DCP2K_USE_COSMA=OFF -DCP2K_USE_ELPA=OFF -DCP2K_USE_DLAF=OFF \
  -DCP2K_ENABLE_FFTW3_OPENMP_SUPPORT=ON -DCP2K_ENABLE_FFTW3_THREADS_SUPPORT=OFF \
  -DCP2K_LIBINT2_MOD_FILE=$S/libint-2.11.2-b4mcu5v75eqfqvckv2n3k3zgke7ex3tm/include/libint_f.mod \
  -DDBCSR_DIR=$S/dbcsr-2.10.0-pccg3sb2vobymsktjlzkq4xs6afvmstw/lib64/cmake/dbcsr \
  -DLibint2_DIR=$S/libint-2.11.2-b4mcu5v75eqfqvckv2n3k3zgke7ex3tm/lib/cmake/libint2 \
  -DLibxc_DIR=$S/libxc-7.1.2-blvek6q64thlh334bczaedil5wqw22ki/lib64/cmake/Libxc \
  -Dwignernj_DIR=$W/lib/cmake/wignernj \
  -DBoost_INCLUDE_DIR=/opt/software/pc2/EB-SW/software/Boost/1.88.0-GCC-14.3.0/include > $D/configure.log 2>&1 || { tail -40 $D/configure.log; echo CLAUDE_CONFIGURE_FAIL; exit 1; }
nice -n 15 $CM --build $D/build --target cp2k-bin -j $NJ > $D/build_$R.log 2>&1 || { grep -B2 -A12 "Error" $D/build_$R.log | head -80; echo CLAUDE_BUILD_FAIL; exit 1; }
rm -rf $D/$R; mkdir -p $D/$R; cp $D/build/bin/cp2k.psmp $D/build/src/libcp2k.so* $D/$R/
date; echo CLAUDE_BUILD_OK $R

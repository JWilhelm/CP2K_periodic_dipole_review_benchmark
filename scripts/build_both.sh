#!/bin/bash
# before = current CP2K master both pull requests start from; after = the same + pull requests 7460 and 7459
N=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/78_review_pr7460_dipole
mkdir -p $N/0000_build; B=8bd457c029beb182b6704533ac025ee04c121805
NJ=24 COMMIT=$B R=runtime_before bash $N/build_gcc.sh || exit 1
cd $N/0000_build/source && git fetch -q origin pull/7460/head:pr7460 pull/7459/head:pr7459 || exit 1
for p in 7460 7459; do git diff $B...pr$p | git apply || exit 1; done
git diff --stat; sed -i 's/^git -C $D\/source fetch.*$//' $N/build_gcc.sh
NJ=24 R=runtime_after bash $N/build_gcc.sh

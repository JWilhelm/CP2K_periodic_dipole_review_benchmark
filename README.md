# Dipoles in CP2K: check of the pull requests cp2k/cp2k#7460 and cp2k/cp2k#7459

"before" is the CP2K master both pull requests start from (8bd457c029), "after" is the same source with both pull requests (9d2e704388 and 3e54e32f22). They change different source files. All inputs are in `inp` and `alkanes`, all outputs in `runs_before`, `runs_after` and `alkanes/before`, `alkanes/after`.

## 7460: periodic dipole of xTB and DFTB

- **64 water molecules, GFN1-xTB, 61 MD steps** (`water_T`, `water_F`), against the non-periodic dipole, modulo the cell: steps with a wrong dipole 61 -> 0, jumps larger than 1 a.u. 8 -> 0.
- **2000 random sets of charges** (`scripts/check.py`, fixed seed; half of the cells triclinic, total charge -2 to 2): the formula before is wrong in 1999, the formula after in none; its derivative agrees with finite differences at fixed charges in all 2000.
- **OH⁻ with the center of mass as reference** still jumps when H crosses the cell boundary, as the pull request says, also for the non-periodic dipole.

## 7459: molecular dipoles after localization

The four errors described in the pull request are fixed. The non-periodic dipole is newly wrong for a molecule with an atom more than half a cell away from its first atom. The alkanes are centered in the cell and not cut by its boundary; their dipole is zero by symmetry.

## All test cases

Molecular dipoles: GPW, LDA (Pade), SZV-GTH, 8 Å cell unless noted. The cell of the xTB cases is 8 Å.

### Alkanes (non-periodic, reference zero, 16 Å cell)

| molecule | before (D) | after (D) |
|---|---|---|
| C₂H₆ | 0.00 | 0.00 |
| C₄H₁₀ | 0.00 | 0.00 |
| C₆H₁₄ | 0.00 | 0.00 |
| C₈H₁₈ | 0.00 | 76.85 |
| C₁₀H₂₂ | 0.00 | 76.85 |

### Molecules (|dipole| in D, one value per molecule; charge in e)

| system | reference | dipole | before | after | charge before | charge after |
|---|---|---|---|---|---|---|
| water dimer, closed shell | ZERO | non-periodic | 2.23; 2.26 | 2.23; 2.26 | 0; 0 | 0; 0 |
| water dimer, closed shell | ZERO | periodic | 2.23; 2.26 | 2.23; 2.26 | 0; 0 | 0; 0 |
| water dimer, closed shell | COM | non-periodic | 0.27; 115.50 | 2.23; 2.26 | 0; 0 | 0; 0 |
| water dimer, closed shell | COM | periodic | 2.23; 2.26 | 2.23; 2.26 | 0; 0 | 0; 0 |
| water dimer, open shell (LSD) | ZERO | non-periodic | 2.23; 2.26 | 2.23; 2.26 | 0; 0 | 0; 0 |
| water dimer, open shell (LSD) | ZERO | periodic | 2.23; 2.26 | 2.23; 2.26 | +8; +8 | 0; 0 |
| water dimer, open shell (LSD) | COM | non-periodic | 0.27; 115.50 | 2.23; 2.26 | 0; 0 | 0; 0 |
| water dimer, open shell (LSD) | COM | periodic | 5.95; 34.31 | 2.23; 2.26 | +8; +8 | 0; 0 |
| water, cut by the cell boundary | ZERO | non-periodic | 40.34 | 2.30 | 0 | 0 |
| water, cut by the cell boundary | ZERO | periodic | 2.30 | 2.30 | 0 | 0 |
| water, cut by the cell boundary | COM | non-periodic | 100.04 | 2.30 | 0 | 0 |
| water, cut by the cell boundary | COM | periodic | 2.30 | 2.30 | 0 | 0 |
| OH⁻ | ZERO | non-periodic | 5.13 | 5.13 | -1 | -1 |
| OH⁻ | ZERO | periodic | 5.13 | 5.13 | -1 | -1 |
| OH⁻ | COM | non-periodic | 38.84 | 0.54 | -1 | -1 |
| OH⁻ | COM | periodic | 10.75 | 0.54 | -1 | -1 |
| decane, 16 Å cell | ZERO | non-periodic | 0.00 | 76.85 | 0 | 0 |
| decane, 16 Å cell | ZERO | periodic | 0.00 | 0.00 | 0 | 0 |
| decane, 16 Å cell | COM | non-periodic | 1442.94 | 76.85 | 0 | 0 |
| decane, 16 Å cell | COM | periodic | 0.00 | 0.00 | 0 | 0 |

### xTB (x component in a.u.)

| system | reference | dipole | before | after |
|---|---|---|---|---|
| NaCl, input of the new regtest | ZERO | non-periodic | 4.3915 | 4.3915 |
| NaCl, input of the new regtest | ZERO | periodic | 0.2397 | 4.3915 |
| OH⁻, H at 3.98 Å | ZERO | non-periodic | -5.4495 | -5.4495 |
| OH⁻, H at 3.98 Å | ZERO | periodic | 2.1094 | -5.4495 |
| OH⁻, H at 4.02 Å | ZERO | non-periodic | -5.5251 | -5.5251 |
| OH⁻, H at 4.02 Å | ZERO | periodic | 0.0664 | -5.5251 |
| OH⁻, H at 3.98 Å | COM | non-periodic | 0.3472 | 0.3472 |
| OH⁻, H at 3.98 Å | COM | periodic | 0.3472 | 0.3472 |
| OH⁻, H at 4.02 Å | COM | non-periodic | -0.5488 | -0.5488 |
| OH⁻, H at 4.02 Å | COM | periodic | -2.5162 | -0.5488 |

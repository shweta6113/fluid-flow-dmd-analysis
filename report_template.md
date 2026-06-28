# Report: Dynamic Mode Decomposition Project

## 1. Introduction
Dynamic Mode Decomposition, or DMD, is a data-driven method used to find dominant patterns in time-dependent data.

## 2. Aim
To apply DMD on a synthetic time-varying 2D field and identify its dominant modes.

## 3. Theory
DMD assumes that two consecutive snapshot matrices are related by a linear operator:

X2 = A X1

Instead of finding A directly, DMD uses Singular Value Decomposition to find a low-dimensional approximation.

## 4. Methodology
1. Generate a synthetic 2D field.
2. Store each time step as a snapshot.
3. Build X1 and X2 snapshot matrices.
4. Apply SVD.
5. Compute reduced operator A_tilde.
6. Compute eigenvalues and DMD modes.
7. Reconstruct the original data.
8. Compare original and reconstructed snapshots.

## 5. Results
The DMD reconstruction is compared with the original data. The eigenvalues show whether modes grow, decay, or oscillate. The modes show the dominant spatial patterns.

## 6. Conclusion
DMD successfully decomposes time-dependent data into dominant modes and temporal dynamics.

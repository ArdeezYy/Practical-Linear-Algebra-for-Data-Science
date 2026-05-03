# Practical Linear Algebra for Data Science

This repository is structured as an assignment submission for **Practical Linear Algebra for Data Science** by **Mike X Cohen**. The goal is to reproduce the official code notebooks, explain the underlying theory in clear English, and summarize the main lesson from each chapter in a way that is easy to review for class.

The repository follows the assignment style used in the sample submission repo: each notebook combines code reproduction, theory notes, interpretation, and a short reflective summary.

## References

- Book: *Practical Linear Algebra for Data Science* by Mike X Cohen
- Official repository: [mikexcohen/LinAlg4DataScience](https://github.com/mikexcohen/LinAlg4DataScience)
- Assignment example repository: [farrelrassya/PracticalLinearAlgebra](https://github.com/farrelrassya/PracticalLinearAlgebra)

## Current Delivery Scope

This local build now covers the full planned notebook set:

- `01-introduction.ipynb`
- `02-vectors-part-1.ipynb`
- `03-vectors-part-2.ipynb`
- `04-vector-applications.ipynb`
- `05-matrices-part-1.ipynb`
- `06-matrices-part-2.ipynb`
- `07-matrix-applications.ipynb`
- `08-matrix-inverse.ipynb`
- `09-orthogonal-matrices-and-qr-decomposition.ipynb`
- `10-row-reduction-and-lu-decomposition.ipynb`
- `11-general-linear-models-and-least-squares.ipynb`
- `12-least-squares-applications.ipynb`
- `13-eigendecomposition.ipynb`
- `14-singular-value-decomposition.ipynb`
- `15-eigendecomposition-and-svd-applications.ipynb`
- `16-python-tutorial.ipynb`

## Repository Structure

```text
Practical-Linear-Algebra-for-Data-Science/
|-- README.md
|-- requirements.txt
|-- .gitignore
|-- notebooks/
|   |-- 01-introduction.ipynb
|   |-- 02-vectors-part-1.ipynb
|   |-- 03-vectors-part-2.ipynb
|   |-- 04-vector-applications.ipynb
|   |-- 05-matrices-part-1.ipynb
|   |-- 06-matrices-part-2.ipynb
|   |-- 07-matrix-applications.ipynb
|   |-- 08-matrix-inverse.ipynb
|   |-- 09-orthogonal-matrices-and-qr-decomposition.ipynb
|   |-- 10-row-reduction-and-lu-decomposition.ipynb
|   |-- 11-general-linear-models-and-least-squares.ipynb
|   |-- 12-least-squares-applications.ipynb
|   |-- 13-eigendecomposition.ipynb
|   |-- 14-singular-value-decomposition.ipynb
|   |-- 15-eigendecomposition-and-svd-applications.ipynb
|   `-- 16-python-tutorial.ipynb
`-- scripts/
    |-- build_submission_notebooks.py
    `-- verify_submission_notebooks.py
```

## Chapter Overview

1. `01-introduction.ipynb`  
   Explains what linear algebra is, why it matters for data science, how the book is organized, and how coding intuition complements formal mathematics.

2. `02-vectors-part-1.ipynb`  
   Reproduces the first vector chapter and explains vector creation, geometry, scalar operations, transpose, and dot-product intuition.

3. `03-vectors-part-2.ipynb`  
   Focuses on vector sets, linear combinations, span, basis, and linear independence.

4. `04-vector-applications.ipynb`  
   Applies vector concepts to correlation, cosine similarity, time-series filtering, feature detection, and k-means style intuition.

5. `05-matrices-part-1.ipynb`  
   Covers matrix construction, slicing, special matrices, matrix arithmetic, and the logic behind matrix multiplication.

6. `06-matrices-part-2.ipynb`  
   Develops matrix norms, trace, rank, column space, row space, and null space.

7. `07-matrix-applications.ipynb`  
   Shows how matrices become practical tools through covariance, linear transformations, animation, and image convolution.

8. `08-matrix-inverse.ipynb`  
   Explains invertibility, diagonal inverses, left-inverses, and the Moore-Penrose pseudoinverse.

9. `09-orthogonal-matrices-and-qr-decomposition.ipynb`  
   Explains orthogonality, orthonormal matrices, and QR decomposition as a numerically stable factorization.

10. `10-row-reduction-and-lu-decomposition.ipynb`  
    Covers elimination workflows, reduced row echelon form, and LU factorization for solving systems efficiently.

11. `11-general-linear-models-and-least-squares.ipynb`  
    Connects matrix algebra directly to regression, projection, and least-squares fitting.

12. `12-least-squares-applications.ipynb`  
    Extends least-squares ideas to real regression tasks, multicollinearity, regularization, and polynomial modeling.

13. `13-eigendecomposition.ipynb`  
    Explains eigenvalues, eigenvectors, diagonalization, quadratic forms, and spectral structure.

14. `14-singular-value-decomposition.ipynb`  
    Summarizes SVD and shows why it is one of the most useful factorizations in data science.

15. `15-eigendecomposition-and-svd-applications.ipynb`  
    Shows how eigendecomposition and SVD support PCA, compression, denoising, and modeling workflows.

16. `16-python-tutorial.ipynb`  
    Acts as an explanation-focused notebook for the appendix-style Python tutorial and NumPy workflow basics.

## Notebook Contract

Each notebook is designed to contain:

1. Chapter title and source reference
2. Learning objectives
3. Setup notes
4. Code reproduction from the official source when code exists
5. Interleaved theory explanations before major sections
6. Observations and interpretation
7. Chapter summary
8. What I learned / key takeaways
9. References

For non-code chapters such as Chapter 1, the notebook is explanation-heavy instead of artificially padded with unnecessary code.

## Running the Project

This assignment should be run with the required environment:

```powershell
conda activate deeplearning
```

The exact interpreter used for generation and verification is:

```text
C:\Users\ardik\.conda\envs\deeplearning\python.exe
```

Install or refresh the dependencies with:

```powershell
pip install -r requirements.txt
```

Generate the notebooks:

```powershell
& C:\Users\ardik\.conda\envs\deeplearning\python.exe .\scripts\build_submission_notebooks.py --phase phase1
```

Verify the generated notebooks:

```powershell
& C:\Users\ardik\.conda\envs\deeplearning\python.exe .\scripts\build_submission_notebooks.py --phase all
```

Verify the generated notebooks:

```powershell
& C:\Users\ardik\.conda\envs\deeplearning\python.exe .\scripts\verify_submission_notebooks.py --phase all --execute
```

## Notes

- The official source repository provides code notebooks for Chapters 2-15.
- Chapter 1 and Chapter 16 are handled as explanation-oriented notebooks so the repository still reflects the book structure more completely.
- The explanatory text in this repository is intentionally original and separate from the official source notebook wording.

import argparse
import json
import textwrap
from pathlib import Path
from uuid import uuid4

import requests


BOOK_TITLE = "Practical Linear Algebra for Data Science"
BOOK_AUTHOR = "Mike X Cohen"
BOOK_URL = "https://www.oreilly.com/library/view/practical-linear-algebra/9781098120603/"
OFFICIAL_REPO = "https://github.com/mikexcohen/LinAlg4DataScience"
RAW_BASE = "https://raw.githubusercontent.com/mikexcohen/LinAlg4DataScience/main"

REPO_ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_DIR = REPO_ROOT / "notebooks"

PHASE1_CHAPTERS = list(range(1, 9))
PHASE2_CHAPTERS = list(range(9, 17))


CHAPTERS = {
    1: {
        "title": "Introduction",
        "filename": "01-introduction.ipynb",
        "source_notebook": None,
        "objectives": [
            "Understand what linear algebra is and why it matters for data science.",
            "Clarify how the book combines mathematical ideas with coding intuition.",
            "Identify the background knowledge and study habits needed for the later chapters.",
        ],
        "summary": (
            "The opening chapter frames linear algebra as the language that describes vectors, matrices, "
            "transformations, projections, and many optimization problems used in data science. "
            "Its main job is not to prove heavy theorems, but to prepare the reader for a practical, code-driven way of learning the subject."
        ),
        "observations": [
            "Linear algebra becomes easier to retain when every new object is connected to geometry, computation, and application.",
            "The book explicitly values intuition from coding, which fits well with reproducible notebook-based study.",
            "A strong start in notation and mindset prevents confusion in later chapters on decomposition and least squares.",
        ],
        "learned": (
            "I learned that this book is not only about manipulating symbols. It is about building a practical way to think about "
            "vectors and matrices so they become useful tools for modeling, visualization, and machine learning."
        ),
        "takeaways": [
            "Linear algebra is foundational for modern data science workflows.",
            "Coding can make abstract math more concrete and testable.",
            "Understanding notation early reduces friction in later chapters.",
        ],
        "theory_sections": [
            (
                "Why Linear Algebra Matters",
                "Linear algebra provides a common language for representing structured data. Vectors capture ordered quantities, matrices organize collections of vectors, and matrix operations describe transformations that appear in regression, dimensionality reduction, optimization, computer vision, and neural networks."
            ),
            (
                "How This Book Teaches",
                "A practical notebook workflow is useful because it lets us move back and forth between equations, geometric intuition, and numerical verification. That approach is especially effective in data science, where intuition often needs to be tested on real arrays rather than memorized as isolated formulas."
            ),
            (
                "What Background Is Needed",
                "The book assumes comfort with algebra, basic functions, and elementary Python. It does not require the reader to begin with advanced proof skills, but it does expect patience with notation and a willingness to experiment with code until the patterns become clear."
            ),
            (
                "Proofs Versus Computational Intuition",
                "Formal proofs establish why a statement is true for all valid inputs. Computational experiments serve a different purpose: they help build intuition, reveal edge cases, and make abstract identities easier to interpret. A strong study habit uses both, without confusing one for the other."
            ),
        ],
    },
    2: {
        "title": "Vectors, Part 1",
        "filename": "02-vectors-part-1.ipynb",
        "source_notebook": "LA4DS_ch02.ipynb",
        "objectives": [
            "Represent vectors in NumPy and distinguish row and column orientation.",
            "Build intuition for geometry, addition, subtraction, scaling, transpose, and the dot product.",
            "Use code exercises to connect symbolic operations to numerical results.",
        ],
        "summary": (
            "This chapter introduces vectors as the basic building block of linear algebra. It connects algebraic operations such as addition, scaling, "
            "transpose, and the dot product to geometric pictures that later become important for projections, orthogonality, and matrix multiplication."
        ),
        "observations": [
            "The same numeric entries can represent very different mathematical objects depending on their orientation and interpretation.",
            "Dot products become much easier to understand when seen both as multiplication-and-sum and as an angle-sensitive similarity measure.",
            "Early plotting examples are valuable because they make abstraction visual instead of purely symbolic.",
        ],
        "learned": (
            "I learned that vector operations are simple only on the surface. Their real value comes from the interpretation they provide about direction, length, orientation, and similarity."
        ),
        "takeaways": [
            "Vector orientation matters.",
            "Scaling changes magnitude, not direction, when the scalar is positive.",
            "The dot product links algebra to geometry.",
        ],
        "theory_map": {
            "Creating vectors": "This section establishes the difference between a plain Python list, an orientation-free NumPy array, and a row or column vector. That distinction matters because many later operations depend on compatible shapes, not only on the visible numbers.",
            "Geometry of vectors": "A vector can be interpreted as a directed quantity with both magnitude and direction. Plotting vectors in standard position helps connect symbolic coordinates to geometric movement in space.",
            "Adding vectors": "Vector addition combines displacement effects. Geometrically, it can be understood through head-to-tail composition, while algebraically it is performed elementwise when shapes are compatible.",
            "Subtracting vectors": "Subtraction measures the difference between two displacements. It is useful for describing offsets, errors, residuals, and how far one point or direction is from another.",
            "Vector-scalar multiplication": "Scalar multiplication rescales the length of a vector and may reverse its direction when the scalar is negative. This is a core idea behind normalization, projection, and basis expansion.",
            "Vector transpose": "Transpose changes orientation between row and column form. It does not change the values themselves, but it changes which operations become valid.",
            "The dot product is distributive": "The distributive property shows that the dot product behaves consistently with addition. This is one reason it becomes a reliable building block for more advanced derivations.",
            "Solutions to code exercises": "The exercise solutions reinforce that linear algebra fluency grows through repeated small calculations and shape checks, not by memorizing final formulas in isolation.",
        },
    },
    3: {
        "title": "Vectors, Part 2",
        "filename": "03-vectors-part-2.ipynb",
        "source_notebook": "LA4DS_ch03.ipynb",
        "objectives": [
            "Understand vector sets, linear combinations, span, basis, and linear independence.",
            "Use geometry and numerical experiments to decide whether vectors are redundant or informative.",
            "Prepare for matrix spaces by understanding how vectors form subspaces.",
        ],
        "summary": (
            "The second vector chapter shifts from individual vectors to relationships among sets of vectors. "
            "It explains how vectors can combine to form new vectors and how ideas such as span, basis, and independence determine whether a set captures unique information."
        ),
        "observations": [
            "Linear independence is best understood as a question about redundancy rather than as a purely formal definition.",
            "Basis vectors are valuable because they describe a space with the smallest informative set.",
            "Visualizing weighted combinations makes span easier to interpret than reading its definition alone.",
        ],
        "learned": (
            "I learned that a vector set is useful not because it is large, but because it contributes new directions that cannot already be built from the others."
        ),
        "takeaways": [
            "Span describes what can be constructed from a set of vectors.",
            "Independence means no vector is redundant.",
            "A basis is both spanning and independent.",
        ],
        "theory_map": {
            "Linear weighted combinations": "A linear combination uses scalar weights to build a new vector from existing vectors. This idea is central because many later topics, including basis, projection, and decomposition, are really controlled ways of forming linear combinations.",
            "Basis vectors and points": "A basis gives a coordinate system for a space. Once a basis is chosen, any point in the span can be represented by weights relative to those basis vectors.",
            "Exercises": "These exercises test whether the abstract definitions of span, basis, and independence can be applied to concrete numeric cases.",
        },
    },
    4: {
        "title": "Vector Applications",
        "filename": "04-vector-applications.ipynb",
        "source_notebook": "LA4DS_ch04.ipynb",
        "objectives": [
            "Apply vector ideas to correlation, cosine similarity, filtering, and simple clustering logic.",
            "Interpret vector operations as useful tools for pattern comparison and signal analysis.",
            "See how abstract concepts become practical data science operations.",
        ],
        "summary": (
            "This chapter moves from core definitions to practical applications. It shows how vector operations support similarity measurement, signal filtering, and clustering intuition, which helps bridge mathematics and data analysis."
        ),
        "observations": [
            "Correlation and cosine similarity reveal that vector geometry can measure relational structure, not only shape compatibility.",
            "Filtering examples show that linear algebra can describe local pattern detection in time series and signals.",
            "Application chapters make it clear why vector intuition matters beyond classroom exercises.",
        ],
        "learned": (
            "I learned that vector operations are not separate from data science practice. They directly power tasks such as similarity analysis, pattern detection, and grouping."
        ),
        "takeaways": [
            "Similarity measures rely on vector structure.",
            "Filtering can be written as simple linear operations.",
            "Applications make the theory easier to remember.",
        ],
        "theory_map": {
            "Exercise 1": "The first application problem connects vector ideas to measurable similarity. It is useful for seeing how seemingly abstract operations turn into interpretable statistics.",
            "Exercise 5": "This section emphasizes pattern extraction. In data science, vector-based filtering is valuable because it can highlight local structure hidden inside noisy observations.",
        },
    },
    5: {
        "title": "Matrices, Part 1",
        "filename": "05-matrices-part-1.ipynb",
        "source_notebook": "LA4DS_ch05.ipynb",
        "objectives": [
            "Construct and visualize matrices in NumPy.",
            "Understand matrix arithmetic, transpose, and matrix multiplication.",
            "Interpret matrix-vector multiplication as a transformation rather than just a rule for numbers.",
        ],
        "summary": (
            "This chapter introduces matrices as organized collections of numbers that encode relationships across rows and columns. "
            "It explains how matrices are indexed, visualized, combined, transposed, and multiplied, while also building intuition for what these operations mean geometrically."
        ),
        "observations": [
            "Matrix multiplication feels less mysterious once it is framed as combining rows, columns, and transformations.",
            "Special matrices provide clean examples for testing identities and building intuition.",
            "Visualization helps explain why matrix structure matters as much as matrix size.",
        ],
        "learned": (
            "I learned that matrix multiplication is not just a bigger version of vector operations. It encodes structured interactions between rows and columns and often represents a transformation."
        ),
        "takeaways": [
            "Matrix shape controls which operations are valid.",
            "Special matrices are useful intuition anchors.",
            "Matrix-vector multiplication has geometric meaning.",
        ],
        "theory_map": {
            "Visualizing matrices as images": "Viewing matrices as images makes structure easier to detect. Patterns such as symmetry, sparsity, diagonals, or block structure become visually obvious before they are formally analyzed.",
            "Slicing out rows and columns": "Row and column access matters because many matrix properties are defined through those substructures. It also connects linear algebra to practical array manipulation in Python.",
            "Some special matrices": "Special matrices such as diagonal, identity, and triangular matrices are useful because they simplify algebra and reveal how structure changes computation.",
            "Some more details about special matrices": "This continuation highlights that matrix classes are not arbitrary labels. Each class carries predictable algebraic behavior that will matter in inversion and decomposition topics.",
            "Matrix addition": "Matrix addition is elementwise and therefore requires identical shapes. Conceptually, it combines two aligned structures into a new one without mixing row-column interactions.",
            "Shifting a matrix": "Adding constants can be interpreted as shifting the matrix values. This is a simple but useful reminder that some operations affect numerical scale without changing the underlying layout.",
            "Scalar multiplication": "Scalar multiplication rescales every entry in the matrix. In transformation terms, this often changes strength while preserving structural pattern.",
            "Hadamard multiplication": "Hadamard multiplication is elementwise and different from standard matrix multiplication. It is useful when positionwise interactions are intended instead of row-by-column composition.",
            "\"Standard\" matrix multiplication": "Standard multiplication combines rows and columns through weighted summation. This is one of the most important operations in all of linear algebra because it represents composition of transformations.",
            "Geometry of matrix-vector multiplication": "Multiplying a matrix by a vector can stretch, rotate, reflect, shear, or project the vector. That geometric perspective is essential for understanding eigendecomposition and singular value decomposition later.",
            "Transpose": "Transpose swaps rows and columns. It often reveals symmetry, changes multiplication validity, and appears constantly in projection and least-squares formulas.",
        },
    },
    6: {
        "title": "Matrices, Part 2",
        "filename": "06-matrices-part-2.ipynb",
        "source_notebook": "LA4DS_ch06.ipynb",
        "objectives": [
            "Study matrix norms, trace, spaces, and rank.",
            "Interpret column space, row space, and null space using code and geometry.",
            "Connect matrix structure to solvability and dimensionality.",
        ],
        "summary": (
            "The second matrix chapter focuses on structural properties rather than basic operations. "
            "It explains how norms quantify matrix size, how spaces describe what a matrix can represent, and how rank summarizes informational richness."
        ),
        "observations": [
            "Column space and null space provide different but complementary views of a matrix.",
            "Rank is easier to remember when treated as the number of independent directions preserved by the matrix.",
            "These ideas prepare the ground for inversion, least squares, and decomposition methods.",
        ],
        "learned": (
            "I learned that understanding a matrix means more than knowing its entries. The important question is what the matrix can generate, preserve, or eliminate."
        ),
        "takeaways": [
            "Rank summarizes structural richness.",
            "Null space reveals directions collapsed by the matrix.",
            "Matrix spaces are foundational for solving systems.",
        ],
        "theory_map": {
            "Column space": "The column space is the set of all vectors that can be created as linear combinations of the matrix columns. It tells us what outputs are reachable through matrix-vector multiplication.",
            "Now for R3": "Moving into three-dimensional examples helps reinforce that column-space intuition is geometric, not just symbolic. Higher dimensions keep the same logic even when direct visualization becomes harder.",
            "Null spaces": "The null space contains all vectors sent to zero by the matrix. This is crucial because it identifies information the matrix cannot preserve and helps explain non-invertibility.",
        },
    },
    7: {
        "title": "Matrix Applications",
        "filename": "07-matrix-applications.ipynb",
        "source_notebook": "LA4DS_ch07.ipynb",
        "objectives": [
            "Apply matrices to covariance analysis, transformations, animation, and image convolution.",
            "Interpret matrix multiplication as an engine for structured data manipulation.",
            "Strengthen the connection between linear algebra and real analysis workflows.",
        ],
        "summary": (
            "This chapter shows matrices in action. Covariance matrices summarize relationships among variables, transformation matrices move vectors through space, and convolution examples show how local matrix-style operations can process images."
        ),
        "observations": [
            "Applications make matrix multiplication feel concrete rather than procedural.",
            "Transformation examples clarify why preserving orientation and scale matters.",
            "Image convolution is a strong reminder that linear algebra appears in everyday computational pipelines.",
        ],
        "learned": (
            "I learned that matrices are one of the most practical objects in data science because they can encode relationships, transformations, and filters in a single reusable form."
        ),
        "takeaways": [
            "Covariance matrices summarize variable relationships.",
            "Transformations are easier to understand visually.",
            "Convolution links linear algebra to image processing.",
        ],
        "theory_map": {
            "Covariance matrix": "A covariance matrix organizes pairwise variability and co-variability among variables. It is especially important because principal component analysis and many statistical models start from this structure.",
            "Transformation matrices": "Transformation matrices provide a compact way to describe how vectors are rotated, stretched, reflected, or sheared. This section is a bridge from arithmetic to geometric action.",
            "Animating transformations": "Animation helps show that a transformation is not a single output but a rule applied consistently across many inputs. That consistency is the heart of linear mappings.",
            "Image convolution": "Convolution applies a local weighted pattern across an image. Even though it is often introduced in signal processing, it is deeply connected to linear algebra because it systematically combines neighboring values.",
        },
    },
    8: {
        "title": "Matrix Inverse",
        "filename": "08-matrix-inverse.ipynb",
        "source_notebook": "LA4DS_ch08.ipynb",
        "objectives": [
            "Understand what it means for a matrix to be invertible.",
            "Distinguish exact inverses, one-sided inverses, and pseudoinverses.",
            "Connect inversion to solvability and information recovery.",
        ],
        "summary": (
            "This chapter explains when a matrix transformation can be reversed and what to do when it cannot. "
            "It moves from exact inverse intuition to one-sided inverses and the Moore-Penrose pseudoinverse, which is especially important for data science."
        ),
        "observations": [
            "Invertibility is really about whether information is preserved well enough to recover the input.",
            "Diagonal examples are useful because they isolate the core logic of inversion without extra algebraic clutter.",
            "The pseudoinverse becomes a practical compromise when exact inversion is impossible.",
        ],
        "learned": (
            "I learned that matrix inversion is not a routine trick to apply blindly. It is a statement about reversibility, rank, and whether the matrix destroys information."
        ),
        "takeaways": [
            "Only information-preserving square matrices have true inverses.",
            "One-sided inverses arise when dimensions are unbalanced.",
            "The pseudoinverse is central for approximate solutions.",
        ],
        "theory_map": {
            "The matrix inverse": "An inverse matrix undoes the effect of the original matrix. This is only possible when the original transformation preserves enough independent information to reconstruct the input uniquely.",
            "Inverse of a diagonal matrix": "Diagonal matrices are the cleanest place to study inversion because each dimension behaves independently. If a diagonal entry is zero, its information is lost and the inverse does not exist.",
            "The left-inverse": "A left-inverse appears when a matrix has enough independent columns to recover certain inputs, even if the matrix is not square. This idea becomes useful in least-squares settings.",
            "MP pseudoinverse": "The Moore-Penrose pseudoinverse generalizes inversion to matrices that are not invertible in the strict sense. It is especially valuable for solving overdetermined or underdetermined systems in a principled way.",
        },
    },
    9: {
        "title": "Orthogonal Matrices and QR Decomposition",
        "filename": "09-orthogonal-matrices-and-qr-decomposition.ipynb",
        "source_notebook": "LA4DS_ch09.ipynb",
        "objectives": [
            "Understand orthogonality, orthonormality, and why orthogonal matrices are numerically convenient.",
            "Interpret QR decomposition as a structured factorization into rotation-like and triangular components.",
            "Connect orthogonality to inversion, projections, and stable computation.",
        ],
        "summary": (
            "This chapter studies orthogonal matrices and QR decomposition. Orthogonal matrices preserve lengths and angles, "
            "which makes them especially useful in numerical linear algebra. QR decomposition then turns a general matrix into an orthogonal factor and an upper-triangular factor."
        ),
        "observations": [
            "Orthogonal matrices are powerful because their inverse is just their transpose.",
            "QR decomposition rewrites a difficult matrix problem into pieces with cleaner structure.",
            "The numerical stability benefits of orthogonality become clearer as matrix problems grow larger.",
        ],
        "learned": (
            "I learned that orthogonality is more than a geometric convenience. It is a practical source of numerical stability, cleaner formulas, and easier inversion logic."
        ),
        "takeaways": [
            "Orthogonal matrices preserve geometry.",
            "Transpose replaces inverse for orthogonal matrices.",
            "QR decomposition is foundational for least-squares methods.",
        ],
        "theory_map": {
            "Orthogonal matrices": "Orthogonal matrices preserve inner products, which means they preserve angles and lengths. This makes them ideal for representing rotations, reflections, and numerically stable coordinate changes.",
            "QR decomposition": "QR decomposition factors a matrix into an orthogonal matrix Q and an upper-triangular matrix R. This is valuable because Q is easy to invert and R is easy to solve with using back-substitution.",
        },
    },
    10: {
        "title": "Row Reduction and LU Decomposition",
        "filename": "10-row-reduction-and-lu-decomposition.ipynb",
        "source_notebook": "LA4DS_ch10.ipynb",
        "objectives": [
            "Solve matrix equations using elimination logic instead of memorized formulas only.",
            "Understand reduced row echelon form and how it exposes pivot structure.",
            "Interpret LU decomposition as a reusable factorization for solving systems.",
        ],
        "summary": (
            "This chapter turns matrix equations into procedural workflows. Row reduction reveals the logical structure of linear systems, "
            "while LU decomposition separates elimination into lower- and upper-triangular factors that can be reused efficiently."
        ),
        "observations": [
            "Row reduction is one of the clearest ways to see when a system is solvable and where the pivots live.",
            "LU decomposition packages repeated elimination work into a reusable factorization.",
            "Symbolic and numeric tools complement each other well in this chapter.",
        ],
        "learned": (
            "I learned that solving linear systems is less about a single formula and more about exposing structure. Row reduction and LU both do that in different but compatible ways."
        ),
        "takeaways": [
            "RREF exposes pivot structure clearly.",
            "LU decomposition turns elimination into reusable matrix factors.",
            "Triangular systems are easier to solve than general dense systems.",
        ],
        "theory_map": {
            "Working with matrix equations": "A matrix equation should be interpreted as a structured system, not just a syntax pattern. The main goal is to isolate the unknown while respecting matrix multiplication order and dimensionality.",
            "RREF": "Reduced row echelon form is useful because it reveals pivots, free variables, and whether a system is inconsistent or underdetermined.",
            "LU": "LU decomposition expresses a matrix as a product of lower- and upper-triangular matrices. This is efficient for repeated solves because the expensive elimination step is done once.",
        },
    },
    11: {
        "title": "General Linear Models and Least Squares",
        "filename": "11-general-linear-models-and-least-squares.ipynb",
        "source_notebook": "LA4DS_ch11.ipynb",
        "objectives": [
            "Connect linear algebra to regression and general linear modeling.",
            "Derive least-squares solutions through projection and left-inverse logic.",
            "Compare equivalent computational routes such as normal equations and QR-based solving.",
        ],
        "summary": (
            "This chapter makes one of the book's most important connections: linear algebra is not only abstract structure, "
            "but also the engine behind regression and least-squares fitting. The design matrix becomes the bridge between data and model parameters."
        ),
        "observations": [
            "Least squares is easiest to understand as a projection problem.",
            "The design matrix viewpoint makes regression formulas feel much less mysterious.",
            "Equivalent solutions can differ in numerical stability even when the algebra matches on paper.",
        ],
        "learned": (
            "I learned that linear regression is a direct application of matrix projection and inverse-like operators. The model coefficients are not magic outputs; they are algebraic solutions to a structured approximation problem."
        ),
        "takeaways": [
            "Least squares finds the best approximation in a subspace.",
            "The design matrix is central to general linear models.",
            "QR-based solving can be preferable to direct normal-equation inversion.",
        ],
        "theory_map": {
            "Example in fake data": "A small synthetic example is helpful because it isolates the least-squares idea without the distractions of complicated real-world preprocessing.",
        },
    },
    12: {
        "title": "Least Squares Applications",
        "filename": "12-least-squares-applications.ipynb",
        "source_notebook": "LA4DS_ch12.ipynb",
        "objectives": [
            "Apply least-squares methods to practical regression settings.",
            "Understand multicollinearity, regularization, polynomial regression, and model evaluation trade-offs.",
            "See how data preparation choices affect matrix conditioning and fit quality.",
        ],
        "summary": (
            "This chapter extends least-squares ideas into more realistic regression tasks. It connects algebraic fitting to real datasets, "
            "then shows how multicollinearity, regularization, and nonlinear feature expansions affect both interpretation and performance."
        ),
        "observations": [
            "Least-squares fitting is powerful, but it becomes fragile when predictors are strongly correlated.",
            "Regularization improves stability by trading a small amount of bias for lower variance.",
            "Applications make it obvious that evaluation metrics must match the actual modeling goal.",
        ],
        "learned": (
            "I learned that applied least squares is really about balancing fit, stability, and interpretability. The matrix formulas matter, but so do the properties of the design matrix they operate on."
        ),
        "takeaways": [
            "Real data exposes conditioning problems quickly.",
            "Regularization helps tame unstable solutions.",
            "Polynomial and expanded features change the geometry of the fit.",
        ],
        "theory_map": {
            "Korean bike rental regression": "This section turns least squares into a realistic predictive workflow. The key idea is that every feature engineering or scaling decision changes the geometry of the design matrix.",
            "Using statsmodels": "Statsmodels complements the linear algebra view by exposing familiar regression summaries. It helps connect matrix derivations to standard statistical reporting.",
            "Polynomial regression": "Polynomial regression is still linear in the coefficients even when it is nonlinear in the original input variable. That distinction is important for understanding what 'linear model' really means.",
        },
    },
    13: {
        "title": "Eigendecomposition",
        "filename": "13-eigendecomposition.ipynb",
        "source_notebook": "LA4DS_ch13.ipynb",
        "objectives": [
            "Understand eigenvalues and eigenvectors as invariant directions of a transformation.",
            "Connect eigendecomposition to diagonalization, quadratic forms, and special matrix classes.",
            "Interpret how matrix action changes when viewed in its eigenbasis.",
        ],
        "summary": (
            "This chapter introduces eigendecomposition, one of the most important ideas in linear algebra. "
            "It identifies directions that a matrix transforms only by stretching or shrinking, which makes complicated transformations easier to analyze."
        ),
        "observations": [
            "Eigenvectors are useful because they simplify matrix action into scaling along special directions.",
            "Symmetric matrices have especially clean eigendecomposition behavior.",
            "Diagonalization is powerful because repeated matrix action becomes much easier in the eigenbasis.",
        ],
        "learned": (
            "I learned that eigendecomposition is really a change-of-basis story. In the right basis, a complicated matrix can behave like a simple diagonal scaling operator."
        ),
        "takeaways": [
            "Eigenvectors are invariant directions.",
            "Eigenvalues measure stretch or shrink along those directions.",
            "Symmetry gives cleaner spectral structure.",
        ],
        "theory_map": {
            "Geometry of eigenvectors": "The geometric idea is that some directions keep their line of action after transformation. Those directions are the eigenvectors, and the corresponding scaling factors are the eigenvalues.",
            "Finding eigenvalues": "Eigenvalues arise from the requirement that a nonzero vector remain parallel to its transformed version. This turns into a characteristic equation whose roots are the eigenvalues.",
            "Finding eigenvectors": "Once an eigenvalue is known, the associated eigenvectors come from the null space of A minus lambda times the identity.",
            "Diagonalizing a matrix": "Diagonalization rewrites a matrix in a basis of eigenvectors. In that basis, matrix powers and repeated transformations become far easier to compute and interpret.",
            "Special properties of symmetric matrices": "Symmetric matrices have real eigenvalues and orthogonal eigenvectors, which is why they appear constantly in covariance analysis, PCA, and optimization.",
            "Eigendecomposition of singular matrices": "Singular matrices can still have meaningful eigendecompositions, but zero eigenvalues signal lost dimensions and non-invertibility.",
            "Quadratic form": "Quadratic forms reveal how a matrix shapes curvature, energy, and distance-like quantities. In the eigenbasis, the role of each direction becomes clearer.",
            "Generalized eigendecomposition": "Generalized eigendecomposition compares two matrices at once and appears in optimization, statistical modeling, and discriminant methods.",
        },
    },
    14: {
        "title": "Singular Value Decomposition",
        "filename": "14-singular-value-decomposition.ipynb",
        "source_notebook": "LA4DS_ch14.ipynb",
        "objectives": [
            "Understand SVD as a universal factorization for rectangular matrices.",
            "Connect singular values to matrix rank, conditioning, and energy distribution.",
            "Relate SVD to eigendecomposition in the symmetric case and to pseudoinverse construction more generally.",
        ],
        "summary": (
            "This chapter introduces singular value decomposition, a factorization that works for any matrix shape. "
            "SVD explains a matrix as a sequence of orthogonal rotations plus axis-specific scaling, which makes it central to compression, denoising, pseudoinverses, and dimensionality reduction."
        ),
        "observations": [
            "SVD generalizes many ideas that looked separate earlier in the book.",
            "Singular values reveal both effective rank and numerical sensitivity.",
            "The connection between SVD and pseudoinverse is one of the chapter's most practical outcomes.",
        ],
        "learned": (
            "I learned that SVD is one of the most versatile tools in linear algebra because it works beyond square matrices and exposes both geometry and numerical behavior in a single decomposition."
        ),
        "takeaways": [
            "SVD works for any matrix shape.",
            "Singular values measure directional strength.",
            "Pseudoinverse construction becomes natural in the SVD basis.",
        ],
        "theory_map": {
            "The SVD": "SVD factorizes a matrix into left singular vectors, singular values, and right singular vectors. Conceptually, this is a rotation or reflection, followed by axis-wise scaling, followed by another rotation or reflection.",
            "Symmetric matrix": "For symmetric positive semidefinite matrices, the singular values line up closely with eigenvalues, which helps connect SVD back to eigendecomposition.",
        },
    },
    15: {
        "title": "Eigendecomposition and SVD Applications",
        "filename": "15-eigendecomposition-and-svd-applications.ipynb",
        "source_notebook": "LA4DS_ch15.ipynb",
        "objectives": [
            "Apply eigendecomposition and SVD to dimensionality reduction, discriminant analysis, and image compression.",
            "Connect covariance-based thinking to PCA and related spectral methods.",
            "Interpret low-rank approximations as structured simplifications of data.",
        ],
        "summary": (
            "This chapter brings the decomposition tools into practical application. It shows how eigendecomposition and SVD support PCA, discriminant analysis, denoising, and image compression by reorganizing data into informative low-rank structure."
        ),
        "observations": [
            "Decomposition methods are easiest to trust when their geometric meaning stays visible.",
            "PCA is fundamentally a variance-organization problem expressed through eigendecomposition or SVD.",
            "Low-rank image approximations make abstract compression ideas immediately tangible.",
        ],
        "learned": (
            "I learned that decomposition methods are not just advanced matrix tricks. They are practical ways to summarize, compress, and interpret real datasets by identifying the strongest directions of structure."
        ),
        "takeaways": [
            "PCA reorganizes data by variance.",
            "SVD enables controllable low-rank approximation.",
            "Applications make spectral methods much more intuitive.",
        ],
        "theory_map": {
            "Creating Figure 1": "This opening section helps anchor the application chapter visually before moving into the more formal PCA and compression workflows.",
            "Exercise 1 (PCA of Instanbul stock exchange)": "PCA is a variance-based change of basis. The main goal is to capture the dominant co-movement structure of the variables with fewer components.",
        },
    },
    16: {
        "title": "Python Tutorial",
        "filename": "16-python-tutorial.ipynb",
        "source_notebook": None,
        "objectives": [
            "Summarize the Python skills that support the code notebooks in the book.",
            "Explain the role of NumPy arrays, indexing, plotting, and basic matrix-friendly coding habits.",
            "Provide a lightweight conceptual appendix for readers who need extra coding context.",
        ],
        "summary": (
            "This appendix-style notebook summarizes the Python habits that make the rest of the repository runnable and understandable. "
            "It focuses on practical array thinking, plotting, indexing, and debugging habits rather than trying to replace a full programming course."
        ),
        "observations": [
            "Most of the book's code relies on a small set of core scientific Python patterns repeated consistently.",
            "Good array-shape awareness prevents many linear algebra coding errors before they happen.",
            "A short Python appendix helps bridge the gap between mathematical notation and notebook execution.",
        ],
        "learned": (
            "I learned that the most important Python skill for this book is not advanced syntax. It is the ability to think clearly about arrays, shapes, indexing, broadcasting, and visual debugging."
        ),
        "takeaways": [
            "NumPy is the main computational language of the book.",
            "Shape awareness is essential.",
            "Small plotting and inspection habits make debugging much easier.",
        ],
        "theory_sections": [
            (
                "Arrays Versus Lists",
                "Python lists can store sequences of values, but NumPy arrays are the real workhorse for linear algebra because they support vectorized arithmetic, shape inspection, broadcasting, and matrix operations."
            ),
            (
                "Indexing and Slicing",
                "Indexing and slicing are essential because most linear algebra workflows involve selecting rows, columns, subvectors, or blocks. Clear indexing habits make formulas easier to translate into code."
            ),
            (
                "Broadcasting and Shape Awareness",
                "Broadcasting lets NumPy apply operations across compatible shapes without writing explicit loops. This is powerful, but it also means that shape mismatches are one of the most common sources of bugs in notebook-based linear algebra."
            ),
            (
                "Plotting for Intuition",
                "Matplotlib is repeatedly used throughout the book to show vectors, matrices, decompositions, and model behavior. Plotting is not decoration here; it is part of the reasoning process."
            ),
            (
                "Practical Debugging Habits",
                "Good debugging in numerical code starts with checking shapes, printing small intermediate results, verifying ranks or determinants when needed, and comparing outputs against known identities such as orthogonality or reconstruction error."
            ),
        ],
    },
}


def md_cell(source):
    return {
        "cell_type": "markdown",
        "id": uuid4().hex,
        "metadata": {},
        "source": [line if line.endswith("\n") else f"{line}\n" for line in source.splitlines()],
    }


def code_cell(source):
    return {
        "cell_type": "code",
        "id": uuid4().hex,
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line if line.endswith("\n") else f"{line}\n" for line in source.splitlines()],
    }


def bullet_lines(items):
    return "\n".join(f"- {item}" for item in items)


def wrap(text):
    return textwrap.dedent(text).strip()


def chapter_label(chapter_number, meta):
    return f"Chapter {chapter_number} - {meta['title']}"


def fetch_official_notebook(name):
    response = requests.get(f"{RAW_BASE}/{name}", timeout=60)
    response.raise_for_status()
    return response.json()


def section_intro(chapter_number, meta, heading):
    heading_clean = heading.replace("#", "").strip()
    theory_map = meta.get("theory_map", {})
    if heading_clean in theory_map:
        return theory_map[heading_clean]
    if heading_clean.lower().startswith("exercise"):
        return (
            f"This exercise section checks whether the main ideas from {meta['title']} can be applied in a concrete numerical setting. "
            "The point is not only to get an answer, but also to verify shape logic, interpretation, and mathematical intuition."
        )
    return (
        f"This section continues the chapter on {meta['title']} by focusing on **{heading_clean}**. "
        "Pay attention to how the code demonstrates the definition, what mathematical pattern it confirms, and why that pattern matters for later chapters."
    )


def build_front_matter(chapter_number, meta):
    source_name = meta.get("source_notebook")
    source_line = (
        f"**Official source notebook:** [{source_name}]({RAW_BASE}/{source_name})"
        if source_name
        else f"**Source scope:** Theory-focused notes prepared from the book introduction and repository context."
    )
    setup_text = wrap(
        f"""
        ## Setup Notes

        - Required environment: `conda activate deeplearning`
        - Verified interpreter: `C:\\Users\\ardik\\.conda\\envs\\deeplearning\\python.exe`
        - Official repository reference: [{OFFICIAL_REPO}]({OFFICIAL_REPO})
        - Book page: [{BOOK_URL}]({BOOK_URL})
        """
    )
    objectives = bullet_lines(meta.get("objectives", []))
    preview = meta.get("summary", "This notebook follows the chapter structure and adds explanatory notes for assignment submission.")

    return [
        md_cell(
            wrap(
                f"""
                # {chapter_label(chapter_number, meta)}

                **Book:** {BOOK_TITLE}  
                **Author:** {BOOK_AUTHOR}  
                {source_line}
                """
            )
        ),
        md_cell(
            wrap(
                f"""
                ## Learning Objectives

                {objectives}
                """
            )
        ),
        md_cell(setup_text),
        md_cell(
            wrap(
                f"""
                ## Chapter Preview

                {preview}
                """
            )
        ),
    ]


def build_end_matter(meta):
    observations = bullet_lines(meta.get("observations", ["The reproduced code and explanations reinforce the central ideas from the chapter."]))
    takeaways = bullet_lines(meta.get("takeaways", ["The chapter connects a core linear algebra concept to practical computational reasoning."]))
    source_name = meta.get("source_notebook")
    extra_ref = (
        f"- Official notebook: [{source_name}]({RAW_BASE}/{source_name})\n"
        if source_name
        else ""
    )

    return [
        md_cell(
            wrap(
                f"""
                ## Results and Observations

                {observations}
                """
            )
        ),
        md_cell(
            wrap(
                f"""
                ## Chapter Summary

                {meta.get('summary', 'This chapter builds practical understanding of the main topic through code and explanation.')}
                """
            )
        ),
        md_cell(
            wrap(
                f"""
                ## What I Learned

                {meta.get('learned', 'I learned how the chapter concepts connect mathematical structure to practical computation.')}
                """
            )
        ),
        md_cell(
            wrap(
                f"""
                ## Key Takeaways

                {takeaways}
                """
            )
        ),
        md_cell(
            wrap(
                f"""
                ## References

                - Book: *{BOOK_TITLE}* by {BOOK_AUTHOR}
                - Official repository: [{OFFICIAL_REPO}]({OFFICIAL_REPO})
                {extra_ref}- O'Reilly book page: [{BOOK_URL}]({BOOK_URL})
                """
            )
        ),
    ]


def build_theory_only_notebook(chapter_number, meta):
    cells = build_front_matter(chapter_number, meta)
    cells.append(
        md_cell(
            wrap(
                """
                ## Why This Notebook Is Theory-Focused

                The official source repository starts its executable notebooks at Chapter 2. For assignment completeness, this notebook summarizes the conceptual foundation that should be understood before reproducing the code-heavy chapters.
                """
            )
        )
    )

    for title, body in meta.get("theory_sections", []):
        cells.append(md_cell(f"## {title}\n\n{body}"))

    cells.extend(build_end_matter(meta))

    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
                "version": "3.x",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def build_from_official(chapter_number, meta):
    source_name = meta["source_notebook"]
    source_nb = fetch_official_notebook(source_name)
    new_cells = build_front_matter(chapter_number, meta)
    new_cells.append(
        md_cell(
            wrap(
                """
                ## Code Reproduction and Theory Notes

                The next cells reproduce the official source notebook structure while adding short theory notes before major sections. The goal is to keep the original computational flow while making the reasoning easier to review.
                """
            )
        )
    )

    skip_title = True

    for cell in source_nb["cells"]:
        cell_type = cell.get("cell_type")
        source = "".join(cell.get("source", []))

        if skip_title and cell_type == "markdown" and "Practical Linear Algebra for Data Science" in source:
            skip_title = False
            continue

        copied = {
            "cell_type": cell_type,
            "id": cell.get("id", uuid4().hex),
            "metadata": cell.get("metadata", {}),
            "source": cell.get("source", []),
        }

        if cell_type == "markdown":
            new_cells.append(copied)
            stripped = source.lstrip()
            if stripped.startswith("#"):
                heading = stripped.splitlines()[0]
                new_cells.append(
                    md_cell(
                        wrap(
                            f"""
                            **Theory note.** {section_intro(chapter_number, meta, heading)}
                            """
                        )
                    )
                )
        elif cell_type == "code":
            copied["execution_count"] = None
            copied["outputs"] = []
            copied["source"] = [line if line.endswith("\n") else f"{line}\n" for line in sanitize_code_source(chapter_number, source).splitlines()]
            new_cells.append(copied)
        else:
            new_cells.append(copied)

    new_cells.extend(build_end_matter(meta))
    source_nb["cells"] = new_cells
    source_nb["nbformat_minor"] = max(source_nb.get("nbformat_minor", 5), 5)
    return source_nb


def sanitize_code_source(chapter_number, source):
    if chapter_number == 3 and "throws an error" in source and "vectors[i]" in source:
        return wrap(
            """
            # Whether it works or throws an error depends on how you set up the code.
            # Using zip() as above works, because zip() will use only the minimum-matching items.
            # Re-writing the code using indexing would normally raise an IndexError.
            # Here it is wrapped in try/except so the notebook can still run end-to-end.

            # make the scalars longer
            scalars = [ l1,l2,l3,5 ]
            vectors = [ v1,v2,v3 ]

            linCombo = np.zeros(len(v1))

            try:
              for i in range(len(scalars)):
                linCombo += scalars[i]*vectors[i]
            except IndexError as error:
              print("Expected demonstration error:", error)
            """
        )

    if chapter_number == 5 and "NOT Hadamard multiplication" in source and "A@B" in source:
        return wrap(
            """
            # two random matrices
            A = np.random.randn(3,4)
            B = np.random.randn(3,4)

            # this is Hadamard multiplication
            A*B

            # and so is this
            np.multiply(A,B)

            # this one is NOT Hadamard multiplication and would raise a shape error
            try:
              A@B
            except ValueError as error:
              print("Expected demonstration error:", error)
            """
        )

    if chapter_number == 5 and "try some multiplications" in source and "B@C" in source:
        return wrap(
            """
            # Create a few matrices
            A = np.random.randn(3,6)
            B = np.random.randn(6,4)
            C = np.random.randn(6,4)

            # try some multiplications, and print out the shape of each result
            print((A@B).shape)
            print(np.dot(A,B).shape)  # same as above

            try:
              print((B@C).shape)
            except ValueError as error:
              print("Expected demonstration error for B@C:", error)

            print((A@C).shape)
            """
        )

    if chapter_number == 7 and "De_nieuwe_vleugel_van_het_Stedelijk_Museum_Amsterdam.jpg" in source:
        return wrap(
            """
            from io import BytesIO

            import requests
            from PIL import Image


            # read a picture from the web with an explicit user agent
            image_url = "https://upload.wikimedia.org/wikipedia/commons/6/61/De_nieuwe_vleugel_van_het_Stedelijk_Museum_Amsterdam.jpg"
            response = requests.get(
              image_url,
              headers={"User-Agent": "Mozilla/5.0"},
              timeout=60,
            )
            response.raise_for_status()
            bathtub = np.array(Image.open(BytesIO(response.content)))

            # check the size
            print(bathtub.shape)

            # let's see what the famous Bathtub Museum looks like
            fig = plt.figure(figsize=(10,6))
            plt.imshow(bathtub)
            plt.savefig('Figure_07_05a.png',dpi=300)
            plt.show()

            # transform image to 2D for convenience (not necessary for convolution!)
            bathtub2d = color.rgb2gray(bathtub)

            # check the size again
            print(bathtub2d.shape)
            """
        )

    if chapter_number == 8 and "try again with a singular matrix" in source and "np.linalg.inv(A)" in source:
        return wrap(
            """
            # try again with a singular matrix
            A = np.array([ [1,4],[2,8] ])

            # its inverse would fail because the matrix is singular
            try:
              Ainv = np.linalg.inv(A)
              A@Ainv
            except np.linalg.LinAlgError as error:
              print("Expected demonstration error:", error)
            """
        )

    if chapter_number == 8 and "The answer is No, it doesn't work" in source and "np.linalg.inv(T)" in source:
        return wrap(
            """
            # create the matrices
            M,N = 14,4
            T = np.random.randn(M,N)

            # compute the first valid option
            op1 = np.linalg.inv(T.T@T)
            print("Shape of inv(T.T@T):", op1.shape)

            # demonstrate why the second option fails
            try:
              op2 = np.linalg.inv(T) @ np.linalg.inv(T.T)
              print(op2.shape)
            except np.linalg.LinAlgError as error:
              print("Expected demonstration error:", error)
            """
        )

    if chapter_number == 12 and "data.corr()" in source:
        return wrap(
            """
            # Examine the correlation matrix using numeric columns only
            data.corr(numeric_only=True)
            """
        )

    if chapter_number == 13 and "Correlation between N(A-lI) and evec" in source and "null_space(" in source:
        return wrap(
            """
            # get the null_space function from scipy
            from scipy.linalg import null_space


            # Create a symmetric matrix
            N = 3
            A = np.random.randn(N,N)
            A = A@A.T

            # eigendecompose
            evals,evecs = np.linalg.eig(A)

            # compare the eigenvectors with N(A-lI)
            for i in range(N):

              # get the null space vector of the shifted matrix
              nullV = null_space(A-evals[i]*np.eye(N))

              if nullV.size == 0:
                print(f'Null space for eigenvalue {i} is numerically empty at default tolerance.')
                continue

              # check for a match with the eigenvector via correlation (normalizes for magnitudes)
              r = np.corrcoef(nullV[:,0], evecs[:,i])[0,1]

              # and print abs(r)
              print(f'Correlation between N(A-lI) and evec {i}: {np.abs(r):.2f}')
            """
        )

    if chapter_number == 15 and "stravinsky_picasso_wikipedia.png" in source:
        return wrap(
            """
            from io import BytesIO

            import requests
            from PIL import Image


            image_url = "https://berggasse19.org/wp-content/uploads/2015/05/stravinsky_picasso_wikipedia.png"
            response = requests.get(
              image_url,
              headers={"User-Agent": "Mozilla/5.0"},
              timeout=60,
              verify=False,
            )
            response.raise_for_status()
            strav = np.array(Image.open(BytesIO(response.content))) / 255
            #strav = color.rgb2gray(strav)

            plt.figure(figsize=(8,8))
            plt.imshow(strav,cmap='gray')
            plt.title(f'Matrix size: {strav.shape}, rank: {np.linalg.matrix_rank(strav)}')
            plt.show()
            """
        )

    return source


def write_notebook(path, notebook):
    path.write_text(json.dumps(notebook, indent=2), encoding="utf-8")


def chapter_numbers_for_phase(phase):
    if phase == "phase1":
        return PHASE1_CHAPTERS
    if phase == "phase2":
        return PHASE2_CHAPTERS
    if phase == "all":
        return sorted(CHAPTERS)
    raise ValueError(f"Unsupported phase: {phase}")


def main():
    parser = argparse.ArgumentParser(description="Build assignment notebooks for Practical Linear Algebra for Data Science.")
    parser.add_argument(
        "--phase",
        choices=["phase1", "phase2", "all"],
        default="phase1",
        help="Which chapter set to build.",
    )
    args = parser.parse_args()

    NOTEBOOK_DIR.mkdir(parents=True, exist_ok=True)
    chapter_numbers = chapter_numbers_for_phase(args.phase)

    for chapter_number in chapter_numbers:
        meta = CHAPTERS[chapter_number]
        if meta.get("source_notebook") is None:
            notebook = build_theory_only_notebook(chapter_number, meta)
        else:
            notebook = build_from_official(chapter_number, meta)

        target = NOTEBOOK_DIR / meta["filename"]
        write_notebook(target, notebook)
        print(f"Built {target.name}")


if __name__ == "__main__":
    main()

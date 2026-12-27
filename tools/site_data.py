"""What tools/build_site.py needs to know that is not in the lecture files:
a sentence introducing each chapter (formulas are written as in the notes,
between $` and `$), the words of its title set in blue, which
figure opens its page, which lab belongs to it, and which statements are set off
in boxes.  The chapter titles themselves are read from the lecture files.
Edit freely; then run  python3 tools/build_site.py .
"""

REPO = 'shimmeringvoid/Linear_Algebra'    # used for "view on GitHub" and "open in Colab" links
BRANCH = 'main'
AUTHOR = 'Rafael Espericueta'
COURSE = 'Linear Algebra'
CODE = 'Math B6E'

# Link previews. When the home page is shared on a social network or in a message, the service fetches the
# page from outside and shows this picture with the page's title, so the addresses must be complete.
SITE = 'https://shimmeringvoid.github.io/Linear_Algebra/'   # where GitHub Pages serves the site (keep the final slash)
SOCIAL_CARD = 'assets/social-card.jpg'                      # 1200 x 630 pixels, the shape that link previews use
SOCIAL_CARD_ALT = ('The words LINEAR ALGEBRA and the line "Interactive Course & Visualizations" beside a glowing cube '
                   'and its image under a linear map, a grid of vectors, and the formulas Av = λv, det(A − λI) = 0 '
                   'and A = UΣVᵀ, against a galaxy.')

WORKED = 'strang_style_exam_examples.md'
WORKED_BLURB = ('Six exam-style problems, one for each chapter, worked step by step: $`PA = LU`$ with a row exchange, '
                'a complete solution, a projection matrix and $`A = QR`$, a tridiagonal determinant and a change of basis, '
                'the Fibonacci numbers by diagonalization, and a $`2 \\times 2`$ SVD by hand.')

# ---------------------------------------------------------------------------
# Chapters.  file: the lecture file.  accent: the words of the title set in blue.
# hero: the figure that opens the page.  labs: notebooks shown on this page.
# ---------------------------------------------------------------------------
CHAPTERS = [
    {'no': 1, 'slug': 'linear-systems-and-lu', 'file': 'ch01_linear_systems_elimination_lu.md', 'accent': 'Column Picture',
     'lede': 'Two ways to read $`A\\mathbf{x} = \\mathbf{b}`$, by rows and by columns; elimination; and the factorization $`A = LU`$ that elimination produces.',
     'topics': ['row & column pictures', 'elimination', 'RREF', 'A = LU'],
     'hero': 'la-column-picture', 'labs': ['lab1_elimination_lu_hilbert']},
    {'no': 2, 'slug': 'vector-spaces-and-the-four-subspaces', 'file': 'ch02_vector_spaces_four_subspaces.md', 'accent': 'Four Fundamental Subspaces',
     'lede': 'Subspaces, span, independence and basis, and the four subspaces that every matrix carries with it: row space, null space, column space and left null space.',
     'topics': ['span & independence', 'basis & dimension', 'four subspaces', 'rank–nullity'],
     'hero': 'la-four-subspaces', 'labs': ['lab2_four_fundamental_subspaces']},
    {'no': 3, 'slug': 'orthogonality-and-least-squares', 'file': 'ch03_orthogonality_projections_least_squares.md', 'accent': 'Least Squares',
     'lede': 'When $`A\\mathbf{x} = \\mathbf{b}`$ has no solution, project. Orthogonal subspaces, the normal equations and least squares, and Gram–Schmidt with its factorization $`A = QR`$.',
     'topics': ['orthogonal complements', 'projections', 'least squares', 'Gram–Schmidt'],
     'hero': 'la-projection', 'labs': ['lab3_orthogonality_least_squares_qr']},
    {'no': 4, 'slug': 'determinants-and-linear-transformations', 'file': 'ch04_determinants_linear_transformations.md', 'accent': 'Determinants',
     'lede': 'The determinant as a volume factor and a test for invertibility; linear transformations, their matrices, and what a change of basis does to them.',
     'topics': ['determinants', 'volume', 'linear maps', 'similar matrices'],
     'hero': 'la-determinant-area', 'labs': []},
    {'no': 5, 'slug': 'eigenvalues-and-markov-chains', 'file': 'ch05_eigenvalues_diagonalization_markov.md', 'accent': 'Eigenvalues',
     'lede': 'The directions a matrix does not turn: eigenvalues and eigenvectors, diagonalization, powers of a matrix, and the steady state of a Markov chain.',
     'topics': ['eigenvectors', 'diagonalization', 'matrix powers', 'Markov chains'],
     'hero': 'la-eigenvectors', 'labs': ['lab4_eigenvalues_diagonalization_markov']},
    {'no': 6, 'slug': 'symmetric-matrices-and-the-svd', 'file': 'ch06_symmetric_matrices_svd.md', 'accent': 'SVD',
     'lede': 'Symmetric matrices and their orthogonal eigenvectors, positive definiteness, and the singular value decomposition, which exists for every matrix.',
     'topics': ['spectral theorem', 'positive definite', 'SVD', 'low-rank approximation'],
     'hero': 'la-svd', 'labs': ['lab5_svd_low_rank_compression']},
]

# ---------------------------------------------------------------------------
# Callout boxes.  A blockquote in a lecture becomes a box; its bold lead-in is
# the box's label ("> **Theorem (Rank–Nullity).** ..." is labelled
# "Theorem · Rank–Nullity").  The kind of box is chosen by the first word that
# matches: 'thm' is amber, 'def' is the larger blue box, '' the plain blue one.
# ---------------------------------------------------------------------------
BOX_KINDS = [
    ('thm', ('Theorem', 'Lemma', 'Corollary', 'Factorization')),
    ('amber', ('Warning', 'Caution', 'Crucial', 'Important')),
    ('def', ('Definition',)),
    ('', ('Strategy', 'Rule of Thumb', 'Intuition', 'Note', 'Remark')),
]

# A statement that a lecture gives in running text can also be set off in a box
# from here, without touching the lecture.  Key: (lecture file, '§1.3'), the
# opening of that section.  Value: (kind, label, number of blocks to put in the
# box), a block being a paragraph, a displayed formula, a list or a table.
# Empty now: the lectures mark their own definitions and theorems.
BOXES = {}

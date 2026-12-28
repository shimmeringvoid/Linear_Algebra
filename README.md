# Open-Source Linear Algebra (Math B6E) — Strang-Aligned Edition

**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**Repository:** `shimmeringvoid/Linear_Algebra`  
**License:** CC BY 4.0 (text/curriculum) | MIT License (Python code)

An open-source Linear Algebra curriculum modeled on Gilbert Strang's classic *Introduction to Linear Algebra* sequence—progressing from the column picture and $`A = LU`$, through the **Four Fundamental Subspaces**, **Orthogonality & Least Squares**, **Determinants & Linear Transformations**, **Eigenvalues & Markov Chains**, to **Symmetric Matrices & SVD**—paired with executable Python Jupyter Notebooks (`SymPy`, `NumPy`, `SciPy`, `Matplotlib`).

It is published in two forms that are kept in step:

- **As a web site**, one page per chapter, in the same design as the [Intro to Category Theory](https://github.com/shimmeringvoid/Category_Theory_Course) and [Calculus](https://github.com/shimmeringvoid/Calculus) courses: the lectures, with boxed definitions and theorems, worked examples and figures; an exam-style problem worked step by step; exercises with hidden solutions; and collapsible Python labs showing real output. Start at [`index.html`](index.html); once GitHub Pages is switched on (see below) the site is at <https://shimmeringvoid.github.io/Linear_Algebra/>.
- **As plain files**: the lectures, exercises and solutions as GitHub-flavoured Markdown (every formula renders on github.com), and the labs as Jupyter notebooks in a student version and a solution version.

**No programming is required.** Every chapter reads from start to finish without code. Python is an optional track.

---

## Course Structure (Strang Sequence)

| Chapter | Topic (web page) | Lecture Notes | Exercises & Solutions | Python Lab |
| :-: |---|---|---|---|
| **1** | [Systems of Linear Equations, Column Picture & *A = LU*](ch01-linear-systems-and-lu.html) | [`ch01_linear_systems_elimination_lu.md`](lectures/ch01_linear_systems_elimination_lu.md) | [`ch01`](exercises/ch01_exercises.md) / [`sol`](exercises/ch01_solutions.md) | Lab 1 |
| **2** | [Vector Spaces, Basis & The Four Fundamental Subspaces](ch02-vector-spaces-and-the-four-subspaces.html) | [`ch02_vector_spaces_four_subspaces.md`](lectures/ch02_vector_spaces_four_subspaces.md) | [`ch02`](exercises/ch02_exercises.md) / [`sol`](exercises/ch02_solutions.md) | Lab 2 |
| **3** | [Orthogonality, Projections, Least Squares & *A = QR*](ch03-orthogonality-and-least-squares.html) | [`ch03_orthogonality_projections_least_squares.md`](lectures/ch03_orthogonality_projections_least_squares.md) | [`ch03`](exercises/ch03_exercises.md) / [`sol`](exercises/ch03_solutions.md) | Lab 3 |
| **4** | [Determinants & Linear Transformations](ch04-determinants-and-linear-transformations.html) | [`ch04_determinants_linear_transformations.md`](lectures/ch04_determinants_linear_transformations.md) | [`ch04`](exercises/ch04_exercises.md) / [`sol`](exercises/ch04_solutions.md) | — |
| **5** | [Eigenvalues, Eigenvectors, Diagonalization & Markov Chains](ch05-eigenvalues-and-markov-chains.html) | [`ch05_eigenvalues_diagonalization_markov.md`](lectures/ch05_eigenvalues_diagonalization_markov.md) | [`ch05`](exercises/ch05_exercises.md) / [`sol`](exercises/ch05_solutions.md) | Lab 4 |
| **6** | [Symmetric Matrices, Positive Definiteness & SVD](ch06-symmetric-matrices-and-the-svd.html) | [`ch06_symmetric_matrices_svd.md`](lectures/ch06_symmetric_matrices_svd.md) | [`ch06`](exercises/ch06_exercises.md) / [`sol`](exercises/ch06_solutions.md) | Lab 5 |
| — | [Worked Exam Examples](worked-examples.html) | [`strang_style_exam_examples.md`](worked_examples/strang_style_exam_examples.md) | six problems, one per chapter | — |

## Python Lab Suite (`labs/`)

- **Lab 1:** Gaussian Elimination, RREF, $`A = LU`$ & Hilbert Matrix Conditioning
- **Lab 2:** The Four Fundamental Subspaces, Orthogonality & Rank-Nullity
- **Lab 3:** Projections, Least-Squares Regression & $`A = QR`$ Factorization
- **Lab 4:** Eigenvalues, Diagonalization ($`A^k = PDP^{-1}`$) & Markov Chains
- **Lab 5:** Singular Value Decomposition (SVD), Eckart-Young Theorem & Image Compression

Each lab comes as a student notebook, with the code left to write, and a solution notebook. The chapter pages show every solution cell together with what it printed and plotted.

## Repository Layout

```
index.html                       the front page of the web site
chNN-<topic>.html                one page per chapter (generated; do not edit)
worked-examples.html             the exam-review page (generated)
figures.html                     every figure on one page (generated)
assets/course.css, course.js     the stylesheet and script shared by every page
assets/config.js                 site settings (the Desmos key lives here)
assets/graphs.js                 the live-graph versions of some figures
assets/katex/                    KaTeX, which typesets the formulas on the pages
assets/labs/                     what each lab's code printed and plotted
assets/social-card.jpg           the picture a link preview shows when the home page is shared
figures/*.svg                    the figures
lectures/*.md                    the lectures
exercises/*.md                   problems and worked solutions
worked_examples/*.md             exam-style problems, worked step by step
labs/*.ipynb                     the labs (student and solution notebooks)
tools/                           the scripts that build all of the above
environment.yml                  the Conda environment for the labs
```

## Local Setup (Ubuntu / Conda)

```bash
conda env create -f environment.yml
conda activate linear-algebra-env
jupyter lab
```

## Editing the Course

The Markdown files and the notebooks are the source. The web pages are built from them, so after changing a lecture, an exercise or a lab:

```bash
pip install markdown-it-py beautifulsoup4     # once

python3 tools/github_math.py     # put every formula in the form GitHub renders reliably
python3 tools/build_site.py      # rebuild index.html and the chapter pages
```

| Script | What it does |
|---|---|
| `tools/github_math.py` | Rewrites the formulas of every Markdown file into the two forms that github.com always typesets, moves matrices onto lines of their own, and adds blank lines for readability. Safe to run repeatedly; `--check` only reports. |
| `tools/make_figures.py` | Draws every figure in `figures/`. `--place` also inserts a new figure into its lecture file. |
| `tools/run_labs.py` | Runs the solution notebooks and saves what they print and plot in `assets/labs/`, so the pages show real output. Run it after changing a lab. |
| `tools/build_site.py` | Builds the web pages. `--check` builds in memory and reports broken links, missing figures or solutions, and formulas left unconverted. |
| `tools/site_data.py` | Not a script: the chapter introductions, which lab belongs to which chapter, and which statements are set off in boxes. |
| `tools/extract_math.py` | Lists every formula in the Markdown files, for checking them with a TeX engine. |

## Live Graphs

Eleven of the figures have a live version with sliders, drawn by [Desmos](https://www.desmos.com/): move the right-hand sides and watch the two lines of the row picture move, change the entries of a matrix and watch the parallelogram whose area is its determinant, turn a vector until it lines up with its image and so find an eigenvector. An "Explore this graph live" button under each of those figures swaps the drawing for the live graph, and brings the drawing back. This needs a Desmos API key, which is set in [`assets/config.js`](assets/config.js). The key there belongs to this site. If you make a copy of the site, get a key of your own at <https://www.desmos.com/my-api> and put it there instead; with no key the buttons do not appear, and the drawn figures stand by themselves. The graphs themselves are listed in [`assets/graphs.js`](assets/graphs.js) and are easy to add to.

To try another key without saving it, add `?desmos=YOUR_KEY` to the address of any page. Adding `?livecheck=1` to the address of `figures.html` opens every live graph in turn and lists, at the top of the page, any expression Desmos could not draw.

## Publishing with GitHub Pages

The site is plain static HTML at the repository root. In the repository settings choose **Pages → Deploy from a branch → main / (root)** and the course will be served at <https://shimmeringvoid.github.io/Linear_Algebra/>.

## The Link Preview

When the home page is shared on a social network or in a message, the preview shows `assets/social-card.jpg` together with the page's title and description. To change the picture, replace that file with a JPEG of 1200 × 630 pixels and run `python3 tools/build_site.py`. The address of the site, which the preview tags have to give in full, is `SITE` in `tools/site_data.py`.

Services keep a copy of the previews they have made, so an old picture can go on appearing for some days after a change.

## Author & License

Course text, figures and site © 2026 Rafael Espericueta (Professor Emeritus, Bakersfield College), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). All code (the notebooks and everything in `tools/` and `assets/`, except the bundled KaTeX library, which carries its own MIT notice) is released under the MIT License. See [LICENSE](LICENSE) for both notices.

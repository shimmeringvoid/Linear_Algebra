# Changelog

## Twenty exercises in every chapter

Each chapter had two exercises. Each now has twenty, 120 in all: the two it had and eighteen new ones. They are grouped by the sections of the lecture, and on a chapter page each group has a heading that links back to its section.

The new exercises are of many kinds, so that each chapter is practiced from several sides: computations by hand, true-or-false questions that ask for a reason or a counterexample, short proofs, questions about the geometry, problems that ask for a matrix with given properties, find-the-error problems, problems with a parameter, and applications. Among the applications are mixing two feeds, fitting a parabola, balancing a chemical equation, the average as a least-squares answer, Hooke's law, reflections and rotations in computer graphics, the area of an ellipse, a recurrence solved by eigenvalues, a bike-sharing system, a population that grows, a test for a minimum, image compression and the condition number.

Every exercise has a solution worked in full, set out like the earlier ones: one step to a paragraph, each computation on a line of its own, and a check at the end where there is one. The twelve earlier solutions are unchanged, apart from the numbers of the exercises they refer to.

The twelve earlier exercises have new numbers, because the exercises now follow the order of the sections: 2 and 15 in Chapter 1, 11 and 12 in Chapter 2, 10 and 11 in Chapter 3, 1 and 13 in Chapter 4, 14 and 15 in Chapter 5, 7 and 17 in Chapter 6. Three of them gained a few words that name the exercise they continue.

Every answer and every step was recomputed by computer algebra: 243 checks for the new exercises, besides the 71 for the earlier ones. All 724 displayed formulas of the exercises and their solutions fit a phone screen without scrolling sideways.

`tools/build_site.py` now reads `## Section 1.2: Title` headings in an exercises file and lays the exercises out in those groups. It reports an exercise without a solution, a solution without an exercise, and a number that is used twice.

## Live graphs switched on

The site now has a Desmos API key of its own, set in `assets/config.js`. An "Explore this graph live" button appears under each of the 11 figures that have a live version. Pressing it swaps the drawing for a Desmos graph with sliders; pressing it again brings the drawing back.

A Desmos key travels in the address of the Desmos script whenever a visitor opens a live graph, so anyone can read it there. It is not a password, and it is meant to sit in the page. If you copy the site, please get a key of your own at <https://www.desmos.com/my-api>.

## Exercise solutions set out in full

The solutions to the exercises were written the way a printed answer key writes them: a line or two each, with the steps packed together. They are now set out with room to read, like the solutions of the Calculus course. Each solution goes one step at a time. Every computation stands on a line of its own, each row operation is shown with the matrix it produces, and a sentence between the steps says what is being done and why. Most solutions also gained a check of the answer.

This covers all 12 solutions, two in each chapter. No answer has changed. Every step was recomputed by computer algebra, 71 checks in all.

In the solutions files each solution now starts at a heading of its own, `### Exercise 1`, in place of a numbered item. `tools/build_site.py` reads both forms.

On a phone, the panel that holds a solution has a little less padding, which leaves more room for its formulas. None of the 84 displayed formulas in the exercise solutions needs sideways scrolling on a phone.

## A formula in a table heading

On the chapter 2 web page, the table under "Four possibilities, decided by the rank" had the heading "Solutions of AX = B". The stylesheet sets table headings in capital letters, and it was capitalizing the formula along with the words. The heading now reads "Solutions of A**x** = **b**", as the lecture file has it.

The stylesheet gained the two rules that the Calculus site's stylesheet already has. A formula inside a label or a heading keeps its own letters and its normal letter spacing, and a formula in a table heading is set large enough for its lower-case letters to read easily. Formulas in section headings moved by less than three pixels. At the desktop and phone widths checked, no heading changed its line breaks, and no page other than chapter 2 changed its length.

## A picture for link previews

When the home page is shared on a social network or in a message, the preview now shows a title picture, `assets/social-card.jpg`, with the page's title and description. The picture supplied was in the 16:9 shape, and link previews are a little wider (1200 x 630 pixels), so a thin strip of sky was trimmed from its top and bottom. Nothing on the page itself has changed.

## The lectures, written out

The six lecture files were outlines, about a page for each chapter: the definitions and theorems, with little in between. They are now full lectures.

| | Before | Now |
|---|---|---|
| Length of the six lecture files | about 15 KB (some 1,700 words) | about 118 KB (some 13,000 words) |
| Worked examples inside the lectures | none | 31 |
| Formulas in the Markdown files | 351 | 1,641 |
| Figures | 15 | 18 |

Every section now introduces its ideas, states them, and works them through on examples: elimination step by step on one running matrix, the four subspaces of one matrix found by hand, projections and least-squares fits, determinants by pivots and by cofactors, diagonalization and a Markov chain, the tests for positive definiteness, and a singular value decomposition computed from scratch. The examples are new, so the exercises and the worked exam examples remain problems to be solved, not repetitions.

The statements of the original outline are still there, most of them word for word. They are now the boxed definitions and theorems of each chapter, and the section headings are unchanged.

Every number in the worked examples was recomputed with a computer algebra system.

Three figures were added: a singular system as parallel lines, projection onto a line, and why a row operation does not change a determinant.

On the web pages, a lecture's sub-headings and examples are set as they are in the Calculus course, and the boxes take their labels from the lectures themselves.

## The web edition

The course is now published as a web site as well as plain files, in the design of the Intro to Category Theory course and the Calculus course.

| | Before | Now |
|---|---|---|
| Formulas that github.com typesets correctly | about four in five; every matrix written inside a sentence was shown as raw text | all 351 |
| Figures | none | 15, in the notes and on the pages |
| Web pages | none | an index, 6 chapter pages, a page of worked exam examples and a page of figures |
| Exercises with solutions | 12, in separate files | the same 12, each with its solution folded under it |
| Worked exam examples | 6, in one file | the same 6, on their own page and each on the page of its chapter |
| Python labs | 5 notebooks, without output | the same notebooks; the pages show each lab's code with the output it produces |

### Formulas

Every formula in the Markdown files was rewritten into the two forms that github.com always typesets: an inline form, in which the formula sits between backticks inside the dollar signs, and a fenced `math` block for a displayed formula. The mathematics is unchanged.

A matrix cannot be written in the inline form, and a fenced block is only typeset at the left margin, not inside a list item. So every matrix now stands on a line of its own, and where one belonged to a numbered step the step's text stops before it and continues after it. Two short matrices joined by a single word ("and", "so") share a line. Blank lines were added around headings, lists and formulas.

`tools/github_math.py` does all of this, and can be run again after any edit.

### Figures

Fifteen figures were drawn for the notes (`figures/`, made by `tools/make_figures.py`): the row and column pictures, the shape of an LU factorization, the four fundamental subspaces, the complete solution, projection onto a column space, a least-squares line, a Gram–Schmidt step, the determinant as an area, a rotation, eigenvectors, a Markov chain converging, a quadratic form, the SVD of a 2 × 2 matrix, and a low-rank approximation. Each sits in its lecture file at the end of the section it illustrates, with a caption. Several of them use the numbers of the labs and examples: the data points of Lab 3, the Markov matrix of Lab 4, the matrix of the worked SVD example.

### Web pages

`tools/build_site.py` builds one page per chapter from the lecture files, the exercise and solution files, the worked examples and the lab notebooks: the notes section by section, the main definitions and theorems set off in boxes, the figures (which draw themselves as they scroll into view), the chapter's worked exam example and its exercises with hidden solutions, and the chapter's lab as a collapsible section with its code and real output. The formulas are typeset by KaTeX, which is included in `assets/`.

Eleven figures also have a live version with sliders (Desmos). These stay switched off until a Desmos API key is put in `assets/config.js`.

### Small corrections

- The README gave the repository as `shimmeringvoid/linear-algebra`; it is `shimmeringvoid/Linear_Algebra`.
- The README listed Plotly among the libraries the notebooks use. No lab uses it (they use SymPy, NumPy, SciPy and Matplotlib), so it is no longer listed. `environment.yml` is unchanged and still installs it.
- A `LICENSE` file was added with the two licenses the README names: CC BY 4.0 for the text and MIT for the code.

All five solution notebooks run from top to bottom without errors.

# Changelog

## The web edition

The course is now published as a web site as well as plain files, in the design of the Intro to Category Theory course and the Calculus course.

| | Before | Now |
|---|---|---|
| Formulas that github.com typesets correctly | about four in five; every matrix written inside a sentence was shown as raw text | all 353 |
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

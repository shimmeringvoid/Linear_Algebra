/* Live versions of some of the drawn figures, for the optional Desmos graphs
   (see assets/config.js).  One entry per figure, under the figure's name:

     bounds  [left, right, bottom, top] of the window
     square  true: keep circles round (bottom and top are adjusted to the shape of the graph)
     open    true: show the list of expressions, with its sliders
     expr    the expressions, in Desmos's own notation; anything Desmos accepts in
             calculator.setExpression() may be given (latex, color, sliderBounds,
             lineStyle, pointStyle, hidden, parametricDomain, ...)

   A vector is drawn as a segment from the origin, (at, bt) for 0 <= t <= 1, with a
   point at its tip.  To add a live graph to another figure, add an entry under that
   figure's file name (without ".svg").  Nothing else needs to change. */
(function () {
  var BLUE = "#2A3FA6", AMBER = "#8F5212", SOFT = "#7983C2", INK = "#33363F";
  var UNIT = { min: "0", max: "1" };
  window.COURSE_GRAPHS = {

    /* ------------------------------ Chapter 1 ------------------------------ */
    /* the two lines move with the right-hand sides; the point is the solution */
    "la-row-picture": { bounds: [-1.6, 6.2, -1.6, 5.9], open: true, expr: [
      { latex: "b_{1}=1", sliderBounds: { min: -4, max: 6, step: 0.1 } },
      { latex: "b_{2}=5", sliderBounds: { min: -1, max: 8, step: 0.1 } },
      { latex: "2x-y=b_{1}", color: BLUE },
      { latex: "x+y=b_{2}", color: AMBER },
      { latex: "(\\frac{b_{1}+b_{2}}{3},\\frac{2b_{2}-b_{1}}{3})", color: INK, showLabel: true }
    ] },
    /* how much of each column?  the open point is b = (1, 5) */
    "la-column-picture": { bounds: [-3.2, 5.4, -0.7, 5.8], square: true, open: true, expr: [
      { latex: "x_{1}=2", sliderBounds: { min: -1, max: 4, step: 0.05 } },
      { latex: "x_{2}=3", sliderBounds: { min: -1, max: 5, step: 0.05 } },
      { latex: "(2x_{1}\\cdot t,x_{1}\\cdot t)", color: BLUE, parametricDomain: UNIT },
      { latex: "(2x_{1}-x_{2}\\cdot t,x_{1}+x_{2}\\cdot t)", color: AMBER, parametricDomain: UNIT },
      { latex: "(2x_{1}-x_{2},x_{1}+x_{2})", color: INK, showLabel: true },
      { latex: "(1,5)", color: AMBER, pointStyle: "OPEN" }
    ] },

    /* ------------------------------ Chapter 2 ------------------------------ */
    /* x = x_p + c x_n, with x_p = (2, 1) and x_n = (-2, 1) */
    "la-complete-solution": { bounds: [-3.6, 5.2, -1.5, 3.6], square: true, open: true, expr: [
      { latex: "x+2y=4", color: BLUE },
      { latex: "x+2y=0", color: AMBER },
      { latex: "c=1", sliderBounds: { min: -1.5, max: 2.5, step: 0.05 } },
      { latex: "(2t,t)", color: INK, parametricDomain: UNIT },
      { latex: "(2-2c\\cdot t,1+c\\cdot t)", color: AMBER, lineStyle: "DASHED", parametricDomain: UNIT },
      { latex: "(-2c\\cdot t,c\\cdot t)", color: AMBER, parametricDomain: UNIT },
      { latex: "(2,1)", color: INK },
      { latex: "(2-2c,1+c)", color: BLUE, showLabel: true }
    ] },

    /* ------------------------------ Chapter 3 ------------------------------ */
    /* move C and D: the sum of squares E is smallest, 0.7, at C = D = 0.9 */
    "la-least-squares-line": { bounds: [-0.7, 4.1, -0.5, 4.9], open: true, expr: [
      { latex: "T=[0,1,2,3]" },
      { latex: "Y=[1,2,2,4]" },
      { latex: "C=0.9", sliderBounds: { min: -1, max: 3, step: 0.01 } },
      { latex: "D=0.9", sliderBounds: { min: -1, max: 2, step: 0.01 } },
      { latex: "y=C+D\\cdot x", color: BLUE },
      { latex: "(T,Y+t\\cdot(C+D\\cdot T-Y))", color: AMBER, parametricDomain: UNIT },
      { latex: "(T,Y)", color: INK },
      { latex: "E=\\operatorname{total}((Y-C-D\\cdot T)^{2})" }
    ] },
    /* a_1 = (3, 1) is fixed; move the tip (a, b) of a_2 */
    "la-gram-schmidt": { bounds: [-1.7, 4.3, -0.6, 3.5], square: true, open: true, expr: [
      { latex: "a=2", sliderBounds: { min: -1, max: 4, step: 0.05 } },
      { latex: "b=3", sliderBounds: { min: -0.5, max: 3.4, step: 0.05 } },
      { latex: "c=\\frac{3a+b}{10}" },
      { latex: "y=\\frac{x}{3}", color: INK, lineStyle: "DOTTED" },
      { latex: "(3t,t)", color: BLUE, parametricDomain: UNIT },
      { latex: "(a\\cdot t,b\\cdot t)", color: BLUE, parametricDomain: UNIT },
      { latex: "(3c+(a-3c)\\cdot t,c+(b-c)\\cdot t)", color: AMBER, lineStyle: "DASHED", parametricDomain: UNIT },
      { latex: "((a-3c)\\cdot t,(b-c)\\cdot t)", color: AMBER, parametricDomain: UNIT },
      { latex: "(3,1),(a,b)", color: BLUE },
      { latex: "(3c,c),(a-3c,b-c)", color: AMBER }
    ] },

    /* ------------------------------ Chapter 4 ------------------------------ */
    /* the matrix has columns (a, c) and (b, d); D is its determinant */
    "la-determinant-area": { bounds: [-0.7, 4.7, -0.5, 3.5], square: true, open: true, expr: [
      { latex: "a=3", sliderBounds: { min: -2, max: 4, step: 0.05 } },
      { latex: "b=1", sliderBounds: { min: -2, max: 4, step: 0.05 } },
      { latex: "c=1", sliderBounds: { min: -2, max: 4, step: 0.05 } },
      { latex: "d=2", sliderBounds: { min: -2, max: 4, step: 0.05 } },
      { latex: "D=a\\cdot d-b\\cdot c" },
      { latex: "\\operatorname{polygon}((0,0),(a,c),(a+b,c+d),(b,d))", color: BLUE },
      { latex: "\\operatorname{polygon}((0,0),(1,0),(1,1),(0,1))", color: AMBER },
      { latex: "(a\\cdot t,c\\cdot t)", color: BLUE, parametricDomain: UNIT },
      { latex: "(b\\cdot t,d\\cdot t)", color: BLUE, parametricDomain: UNIT },
      { latex: "(a,c),(b,d)", color: BLUE }
    ] },
    /* a is the angle of rotation, in radians */
    "la-rotation": { bounds: [-1.35, 1.9, -0.35, 1.75], square: true, open: true, expr: [
      { latex: "a=0.785", sliderBounds: { min: 0, max: 6.283, step: 0.005 } },
      { latex: "\\operatorname{polygon}((0,0),(\\cos(a),\\sin(a)),(\\cos(a)-\\sin(a),\\sin(a)+\\cos(a)),(-\\sin(a),\\cos(a)))", color: BLUE },
      { latex: "\\operatorname{polygon}((0,0),(1,0),(1,1),(0,1))", color: INK, lineStyle: "DASHED", fillOpacity: 0 },
      { latex: "(t\\cos(a),t\\sin(a))", color: BLUE, parametricDomain: UNIT },
      { latex: "(-t\\sin(a),t\\cos(a))", color: AMBER, parametricDomain: UNIT },
      { latex: "(\\cos(a),\\sin(a))", color: BLUE, showLabel: true },
      { latex: "(-\\sin(a),\\cos(a))", color: AMBER, showLabel: true }
    ] },

    /* ------------------------------ Chapter 5 ------------------------------ */
    /* turn x with the slider: x and Mx line up only along the two dotted lines */
    "la-eigenvectors": { bounds: [-0.75, 2.45, -1.35, 1.75], square: true, open: true, expr: [
      { latex: "a=1.43", sliderBounds: { min: 0, max: 6.283, step: 0.005 } },
      { latex: "p=1.46\\cos(a)" },
      { latex: "q=1.46\\sin(a)" },
      { latex: "y=\\frac{2}{3}x", color: SOFT, lineStyle: "DOTTED" },
      { latex: "y=-x", color: SOFT, lineStyle: "DOTTED" },
      { latex: "(p\\cdot t,q\\cdot t)", color: INK, parametricDomain: UNIT },
      { latex: "((0.8p+0.3q)\\cdot t,(0.2p+0.7q)\\cdot t)", color: BLUE, parametricDomain: UNIT },
      { latex: "(p,q)", color: INK },
      { latex: "(0.8p+0.3q,0.2p+0.7q)", color: BLUE }
    ] },
    /* the chain starts at (s, 1 - s); every start is drawn to (0.6, 0.4) */
    "la-markov": { bounds: [-0.14, 1.3, -0.13, 1.16], square: true, open: true, expr: [
      { latex: "s=0", sliderBounds: { min: 0, max: 1, step: 0.01 } },
      { latex: "K=[0,...,8]" },
      { latex: "y=1-x\\{0\\le x\\le1\\}", color: INK },
      { latex: "(0.6+(s-0.6)\\cdot0.5^{K},0.4-(s-0.6)\\cdot0.5^{K})", color: BLUE },
      { latex: "(0.6,0.4)", color: AMBER }
    ] },

    /* ------------------------------ Chapter 6 ------------------------------ */
    /* S has rows (a, b) and (b, c); the curve is an ellipse exactly when both eigenvalues are positive */
    "la-quadratic-form": { bounds: [-1.75, 1.75, -1.2, 1.2], square: true, open: true, expr: [
      { latex: "a=2", sliderBounds: { min: -1, max: 4, step: 0.05 } },
      { latex: "b=-1", sliderBounds: { min: -3, max: 3, step: 0.05 } },
      { latex: "c=2", sliderBounds: { min: -1, max: 4, step: 0.05 } },
      { latex: "a\\cdot x^{2}+2b\\cdot x\\cdot y+c\\cdot y^{2}=1", color: BLUE },
      { latex: "m=\\frac{a+c}{2}" },
      { latex: "d=\\sqrt{(\\frac{a-c}{2})^{2}+b^{2}}" },
      { latex: "L_{1}=m+d" },
      { latex: "L_{2}=m-d" }
    ] },
    /* the unit circle and its image; a turns a unit vector, and L is the length of its image */
    "la-svd": { bounds: [-3.6, 3.6, -2.25, 2.25], square: true, open: true, expr: [
      { latex: "x^{2}+y^{2}=1", color: INK, lineStyle: "DASHED" },
      { latex: "(2\\cos(t)+2\\sin(t),-\\cos(t)+\\sin(t))", color: BLUE, parametricDomain: { min: "0", max: "2\\pi" } },
      { latex: "a=0.785", sliderBounds: { min: 0, max: 6.283, step: 0.005 } },
      { latex: "p=2\\cos(a)+2\\sin(a)" },
      { latex: "q=-\\cos(a)+\\sin(a)" },
      { latex: "(t\\cos(a),t\\sin(a))", color: INK, parametricDomain: UNIT },
      { latex: "(p\\cdot t,q\\cdot t)", color: AMBER, parametricDomain: UNIT },
      { latex: "(\\cos(a),\\sin(a))", color: INK },
      { latex: "(p,q)", color: AMBER },
      { latex: "L=\\sqrt{p^{2}+q^{2}}" }
    ] }
  };
})();

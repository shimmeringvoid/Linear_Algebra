/* Settings for the course pages.

   Live graphs.  Some figures can be swapped for a live Desmos graph with sliders.
   That needs an API key of your own, which Desmos issues at
   https://www.desmos.com/my-api .  Paste it between the quotes below and a button
   "Explore this graph live" appears under each such figure.  With no key the
   buttons do not appear, and the drawn figures are complete without them.

   3-D figures.  If a lab draws an interactive 3-D figure, its still picture on
   the page can be turned into a live one; the library that draws it is fetched
   from plotlyUrl on request. */
window.COURSE_SITE = {
  desmosApiKey: "",
  desmosApiVersion: "v1.11",
  plotlyUrl: "https://cdn.plot.ly/plotly-4.4.0.min.js"
};

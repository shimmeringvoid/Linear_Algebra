/* Settings for the course pages.

   Live graphs.  Some figures can be swapped for a live Desmos graph with sliders:
   a button "Explore this graph live" appears under each such figure.  That needs
   a Desmos API key.  The key below belongs to this site.  If you copy the site,
   put a key of your own between the quotes; Desmos issues them at
   https://www.desmos.com/my-api .  With no key the buttons do not appear, and
   the drawn figures are complete without them.

   3-D figures.  If a lab draws an interactive 3-D figure, its still picture on
   the page can be turned into a live one; the library that draws it is fetched
   from plotlyUrl on request. */
window.COURSE_SITE = {
  desmosApiKey: "941a6ec2de1a4f69b8ec84d40c20b7f2",
  desmosApiVersion: "v1.11",
  plotlyUrl: "https://cdn.plot.ly/plotly-4.4.0.min.js"
};

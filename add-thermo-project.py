"""Adds the thermodynamics project to the home page and the Projects page.

Run from the top of the repo:  python3 add-thermo-project.py
It only inserts a new project card and one table style. Nothing else in your
pages is changed, and running it twice does nothing the second time.
"""

CARD = """
      <article class="work-item">
        <a href="{prefix}projects/refrigerant-conversion/" tabindex="-1" aria-hidden="true">
          <img src="{assets}assets/images/refrigeration-cycle.svg" alt="">
        </a>
        <div>
          <h3><a href="{prefix}projects/refrigerant-conversion/">Automotive Refrigeration System: R-134a to R-1234yf Conversion</a></h3>
          <p>Thermodynamic analysis of a vapor-compression cycle redesigned for R-1234yf at the same 6.50kW cooling capacity (MAE 2210).</p>
          <p class="tags">Thermodynamics, vapor-compression refrigeration, refrigerant properties</p>
          <a class="more" href="{prefix}projects/refrigerant-conversion/">Read the project</a>
        </div>
      </article>"""

PAGES = [
    # file, link prefix, assets prefix
    ("index.html", "", ""),
    ("projects/index.html", "", "../"),
]

for path, prefix, assets in PAGES:
    with open(path, encoding="utf-8") as f:
        html = f.read()
    if "refrigerant-conversion" in html:
        print(path + ": already has the project card")
        continue
    end = html.rfind("</article>")
    if end == -1:
        print(path + ": could not find a project card to add after, so nothing was changed")
        continue
    end += len("</article>")
    html = html[:end] + "\n" + CARD.format(prefix=prefix, assets=assets) + html[end:]
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(path + ": project card added")

css_path = "assets/css/style.css"
rule = "\n/* Wide tables (like the state table) let their column headings wrap. */\n.table-wrap.wide th { white-space: normal; }\n"
with open(css_path, encoding="utf-8") as f:
    css = f.read()
if ".table-wrap.wide th" in css:
    print(css_path + ": table style already added")
else:
    with open(css_path, "a", encoding="utf-8") as f:
        f.write(rule)
    print(css_path + ": table style added")

# Configuration file for the Sphinx documentation builder.

# -- Project information -----------------------------------------------------

project = "Cloudbrine Imagescaling · plone.pgthumbor"
html_title = project
copyright = "2026, Klein & Partner KG"  # noqa: A001
author = "Jens Klein and contributors"
release = "0.7.2"

# -- General configuration ---------------------------------------------------

extensions = [
    "myst_parser",
    "sphinxcontrib.mermaid",
    "sphinx_design",
    "sphinx_copybutton",
]

myst_enable_extensions = [
    "deflist",
    "colon_fence",
    "fieldlist",
]

myst_fence_as_directive = ["mermaid"]

templates_path = ["_templates"]
exclude_patterns = []

# mermaid options
mermaid_output_format = "raw"
mermaid_use_local = "mermaid/mermaid.esm.min.mjs"

# -- Options for HTML output -------------------------------------------------

html_theme = "shibuya"

html_theme_options = {
    "logo_target": "/",
    "show_ai_links": False,
    "og_image_url": "https://plone-pgthumbor.cloudbrine.org/_static/og-image.png",
    "accent_color": "violet",
    "color_mode": "dark",
    "dark_code": True,
    "nav_links": [
        {"title": "Cloudbrine", "url": "https://cloudbrine.org/"},
        {
            "title": "GitHub (addon)",
            "url": "https://github.com/bluedynamics/plone-pgthumbor",
        },
        {
            "title": "PyPI (addon)",
            "url": "https://pypi.org/project/plone.pgthumbor/",
        },
        {
            "title": "GitHub (loader)",
            "url": "https://github.com/bluedynamics/zodb-pgjsonb-thumborblobloader",
        },
        {
            "title": "PyPI (loader)",
            "url": "https://pypi.org/project/zodb-pgjsonb-thumborblobloader/",
        },
    ],
}

html_baseurl = "https://plone-pgthumbor.cloudbrine.org/"
html_extra_path = ["llms.txt"]
html_static_path = ["_static"]
html_logo = "_static/logo-web.png"
html_favicon = "_static/favicon.ico"

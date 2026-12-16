"""Configuration file for the Sphinx documentation builder."""

project = "photon-mosaic"
copyright = "2026, photon-mosaic"
author = "photon-mosaic"
release = "0.1.0"

extensions = [
    "sphinx.ext.githubpages",
    "myst_parser",
    "sphinx_design",
]

# Keep Markdown behavior aligned with the pipeline docs style.
myst_enable_extensions = [
    "amsmath",
    "colon_fence",
    "deflist",
    "dollarmath",
    "fieldlist",
    "html_admonition",
    "html_image",
    "linkify",
    "replacements",
    "smartquotes",
    "strikethrough",
    "substitution",
    "tasklist",
]
myst_heading_anchors = 3

templates_path = ["_templates"]
exclude_patterns = ["**.ipynb_checkpoints", "**/includes/**"]

html_theme = "pydata_sphinx_theme"
html_title = "photon-mosaic"
html_theme_options = {
    "icon_links": [
        {
            "name": "GitHub",
            "url": "https://github.com/photon-mosaic/photon-mosaic",
            "icon": "fa-brands fa-github",
            "type": "fontawesome",
        },
        {
            "name": "Zulip (chat)",
            "url": "https://neuroinformatics.zulipchat.com/#narrow/channel/500681-photon-mosaic",
            "icon": "fa-solid fa-comments",
            "type": "fontawesome",
        },
        {
            "name": "Pipeline Website",
            "url": "https://pipeline.photon-mosaic.org",
            "icon": "fa-solid fa-diagram-project",
            "type": "fontawesome",
        },
        {
            "name": "fiber-mosaic (GitHub)",
            "url": "https://github.com/photon-mosaic/fiber-mosaic",
            "icon": "fa-solid fa-wave-square",
            "type": "fontawesome",
        },
    ],
    "logo": {
        "text": project,
    },
}

html_baseurl = "https://photon-mosaic.org/"
sitemap_url_scheme = "{link}"

html_static_path = ["_static"]
html_css_files = [
    "css/custom.css",
]
html_js_files = [
    "js/meeting.js",
]
html_logo = "_static/logo.png"

linkcheck_ignore = [
    "https://photon-mosaic.org/*",
]

# Zulip "#narrow/..." fragments are client-side routes, not HTML anchors.
linkcheck_anchors_ignore_for_url = [
    "https://neuroinformatics.zulipchat.com/.*",
]

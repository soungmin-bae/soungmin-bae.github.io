# Maintaining this personal academic website

Read README.md and DESIGN.md before changes. This repository serves https://soungmin-bae.github.io/ and is independent of AMSEC and MACER.

Edit template.html, data/*.json, style.css or app.js, then run python3 build.py and python3 validate.py. Never hand-edit generated HTML. Verify layout-affecting changes at desktop and 320px/390px mobile widths, including image loading, no horizontal overflow and navigation.

Preserve owner-approved content, typography, palette, author-role evidence and relative page links. Do not invent research facts or reconstruct missing CV details. Keep original CV/PDF files and review screenshots out of version control and deployment artifacts. Only dist/ is deployed by GitHub Actions.

AMSEC's GitHub preview is temporary. When its official university URL is supplied, update only data/site.json for the laboratory link. Moving/deleting the AMSEC repository is separate work; do not do that during maintenance here.

Pushes to main automatically publish. Describe changes and verification accurately to the owner.

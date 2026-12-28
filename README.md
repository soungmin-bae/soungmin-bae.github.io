# Soungmin Bae — personal academic website

Website: https://soungmin-bae.github.io/

The personal website is independent of the AMSEC laboratory preview and MACER project repositories. AMSEC is temporarily hosted on GitHub; it will move to the university's official server separately. Do not copy its site into this repository or delete its preview as part of personal-site updates.

## Edit and preview

- `template.html`: shared header, Home, Research, Background, Funding and Contact.
- `data/publications.json`: complete bibliography and Soungmin Bae's corresponding-author flag.
- `data/highlights.json`: highlighted papers, press releases and media links.
- `data/talks.json`: invited talks and seminars.
- `data/software.json`: macer, macer-web and symfc-vasp descriptions and links.
- `data/site.json`: canonical URL and laboratory link. Replace `lab_url` and remove “Preview” from `lab_label` after AMSEC moves to its official university address.
- `style.css`, `app.js`: presentation and year filter.
- `assets/portrait.webp`: owner-supplied portrait; preserve the original aspect ratio.

Run with Python 3.11 or later (no third-party dependencies):

```sh
python3 build.py
python3 validate.py
python3 -m http.server 8766 --bind 127.0.0.1 --directory dist
```

The build generates eight separate pages plus the legacy `ssmt-study.html` Home alias. Generated HTML and `dist/` are ignored by Git. Edit the source files instead. `dist/` contains only public website files; original CV/PDF documents and review screenshots are excluded.

## Deployment

GitHub Pages uses `.github/workflows/pages.yml`. Every push to `main` builds and validates the website, then deploys only `dist/`. Pull requests build and validate without publishing. A manual workflow run is also available.

The public repository contains the source and website content. No custom domain is configured. The root account site does not contain AMSEC or MACER deployment files.

## Content provenance and unresolved details

Research and career content follow the owner's supplied researchmap PDF. Publications (31 records including one accepted work), invited talks (16 after merging a duplicate), author roles and the five highlighted papers follow the owner's CV. A star next to Soungmin Bae in the CV's active Publications section supports the corresponding-author marker in 13 papers; a dagger alone does not. Underlines identify Soungmin Bae throughout the bibliography. Chemical formulas use HTML subscripts.

The YCU appointment is Jun–Oct 2026 in researchmap, versus Jun 2023–Nov 2026 in the CV; the site currently follows researchmap. Gifu starts December 2026 per owner confirmation, shown as 2026. The 2027 invitation has its exact date pending. Publication year groupings follow the supplied CV; online-versus-issue years have not been comprehensively reconciled. Do not invent missing dates, DOIs, author roles or biographical details.

Project descriptions were checked against the linked PyPI/project pages and symfc-vasp README. Press links include:

- [YNU news release on EurekAlert](https://www.eurekalert.org/news-releases/962659)
- [Phys.org coverage](https://phys.org/news/2022-08-reveal-ultrafast-mystery-valleytronic-materials.html)
- [Tohoku University release](https://www.tohoku.ac.jp/japanese/newimg/pressimg/tohokuuniv-press20241204_01web_mos2.pdf)
- [OPTRONICS coverage](https://optronics-media.com/news/20241206/96265/)

Media text and images are not copied. No citation metrics, private references, grant amounts or personal telephone numbers are included. No license from AMSEC or MACER is inherited; publication metadata and third-party names remain attributed to their respective sources.

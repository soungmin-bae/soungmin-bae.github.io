from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
pubs=json.loads((R/'data/publications.json').read_text())
talks=json.loads((R/'data/talks.json').read_text())
site=json.loads((R/'data/site.json').read_text())
def author(p):
 marker='<sup class="corresponding-marker" aria-label="corresponding author">*</sup>' if p['soungmin_corresponding'] else ''
 return escape(p['authors']).replace('Soungmin Bae','<span class="author-self">Soungmin Bae</span>'+marker)

def pub(p):
 title=escape(p['title']);title=f'<a href="{escape(p["doi"],quote=True)}">{title} </a>' if p['doi'] else title
 return f'<article class="paper" data-year="{p["year"]}"><span class="paper-year">{p["year"]}</span><div><h3>{title}</h3><p class="authors">{author(p)}</p><p class="journal">{escape(p["journal"])}</p>'+('<span class="status-label">Accepted for publication</span>' if p['status']=='Accepted' else '')+'</div></article>'
recent=''.join(pub(p) for p in pubs if p['year']>='2024');older=''.join(pub(p) for p in pubs if p['year']<'2024')
publication='''<section class="shell publications-section" id="publications"><div class="section-top"><div><p class="eyebrow">Publications</p><h2>Publications</h2></div><a class="text-link" href="https://scholar.google.com/citations?user=RKXiXSAAAAAJ&hl=en">Google Scholar </a></div><div class="publication-controls"><p>Journal articles, including accepted work.</p><label>Year <select id="publication-year"><option value="all">All years</option>'''+''.join(f'<option value="{y}">{y}</option>' for y in sorted({p['year'] for p in pubs},reverse=True))+'''</select></label></div><p class="sr-only" id="publication-status" aria-live="polite"></p><div class="papers">'''+recent+'</div><details class="archive" id="publication-archive"><summary>Earlier publications <span>2016–2023</span></summary>'+older+'</details></section>'
def talk(t):
 title=escape(t['title']);title=f'<a href="{escape(t["url"],quote=True)}">{title} </a>' if t['url'] else title
 venue=escape(t['venue'].replace(' (Exact presentation date to be confirmed.)',''))
 return f'<article class="talk"><span class="talk-date">{escape(t["display_date"])}</span><div><h3>{title}</h3><p>{venue}</p></div></article>'
newtalks='''<section class="talks-section" id="talks"><div class="shell"><div class="section-top"><div><p class="eyebrow">Invited talks</p><h2>Invited talks &amp; seminars</h2></div></div><h3 class="talk-group-label">Upcoming</h3>'''+''.join(talk(t) for t in talks if t['upcoming'])+'<h3 class="talk-group-label">Recent talks</h3>'+''.join(talk(t) for t in talks if not t['upcoming'] and t['year']>='2024')+'<details class="archive"><summary>Earlier invited talks <span>2019–2023</span></summary>'+''.join(talk(t) for t in talks if t['year']<'2024')+'</details></div></section>'

# The owner requested the five papers selected in the CV, including that source's hidden selection block.
highlight_data=json.loads((R/'data/highlights.json').read_text())
highlight_rows=[]
for h in highlight_data:
    p=next(p for p in pubs if p['doi']==h['doi'])
    links=f'<a href="{escape(p["doi"],quote=True)}">Paper</a>'
    links+=''.join(f'<a href="{escape(m["url"],quote=True)}">{escape(m["label"])}</a>' for m in h['media'])
    highlight_rows.append(f'<article class="highlighted-paper"><span class="paper-year">{p["year"]}</span><div><h3><a href="{escape(p["doi"],quote=True)}">{escape(p["title"])}</a></h3><p class="authors">{author(p)}</p><p class="journal">{escape(p["journal"])}</p><div class="paper-resources">{links}</div></div></article>')
highlights='<section class="shell highlights-section" id="highlights"><h2>Highlighted publications</h2><div class="highlighted-list">'+''.join(highlight_rows)+'</div></section>'
publication=publication.replace('<h2>Publications</h2>','<h2>All publications</h2>')
page=(R/'template.html').read_text().replace('{{PUBLICATIONS_AND_TALKS}}',highlights+publication+newtalks)
for label in ('Publications','Invited talks','Research funding','Contact'):
    page=page.replace(f'<p class="eyebrow">{label}</p>','')
page=page.replace('↗','').replace('↑','')
page=page.replace('Personal website · Draft','Personal website')
page=page.replace('https://soungmin-bae.github.io/amsec-web-preview/',escape(site['lab_url'],quote=True))
page=page.replace('Sasaki–Sakata–Bae Laboratory </a>',escape(site['lab_label'])+'</a>')
# Use semantic HTML subscripts in text only; attributes/URLs are left unchanged.
import re
chem=re.compile(r'(?<![A-Za-z0-9])(?:[A-Z][a-z]?[0-9]*)+(?![A-Za-z0-9])')
subdigits=str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789')
def formula(m):
    token=m.group(0)
    return re.sub(r'([0-9]+)',r'<sub>\1</sub>',token) if any(c.isdigit() for c in token) else token
parts=re.split(r'(<[^>]+>)',page)
for i in range(0,len(parts),2):
    parts[i]=chem.sub(formula,parts[i].translate(subdigits))
page=''.join(parts)
# Each top-level section has its own page; the two historic entry filenames show Home.
software=json.loads((R/'data/software.json').read_text())
software_html='<section class="shell software-section" id="software"><h2>Code &amp; Software</h2><div class="software-list">'
for project in software:
 software_html+=f'<article class="software-project"><div><h3>{escape(project["name"])}</h3><p class="software-type">{escape(project["type"])}</p></div><div><p>{escape(project["description"])}</p><a class="text-link" href="{escape(project["url"],quote=True)}">{escape(project["label"])}</a></div></article>'
software_html+='</div></section>'
sections={re.search(r' id="([^"]+)"',m.group(0)).group(1):m.group(0) for m in re.finditer(r'<section\b.*?</section>',page,re.S)}
sections['software']=software_html
routes=[('home','Home','index.html'),('research','Research','research.html'),('publications','Publications','publications.html'),('talks','Invited talks','talks.html'),('software','Code & Software','software.html'),('background','Background','background.html'),('funding','Funding','funding.html'),('contact','Contact','contact.html')]
legend='<p class="author-legend">Soungmin Bae is underlined. <sup>*</sup> Corresponding author (Soungmin Bae).</p>'
sections['highlights']=sections['highlights'].replace('<div class="highlighted-list">',legend+'<div class="highlighted-list">')
sections['publications']=sections['publications'].replace('<div class="publication-controls">',legend+'<div class="publication-controls">')
head=page[:page.index('<main id="main">')]
foot=page[page.index('</main>'):]
head=head.replace('href="#home"','href="index.html"')
foot=foot.replace('href="#home"','href="index.html"').replace('Back to top','Home')
for key,label,filename in routes:
 nav='<nav id="navigation" aria-label="Main navigation">'+''.join(f'<a href="{file}"'+(' aria-current="page"' if k==key else '')+f'>{escape(text)}</a>' for k,text,file in routes)+'</nav>'
 header=re.sub(r'<nav\b.*?</nav>',lambda _:nav,head,flags=re.S)
 header=re.sub(r'<title>.*?</title>',lambda _:f'<title>{escape(label)} · Soungmin Bae</title>',header)
 canonical=site['url']+('' if key=='home' else filename)
 header=header.replace('</head>',f'<link rel="canonical" href="{escape(canonical,quote=True)}"></head>')
 content=sections[key]
 if key=='publications':
  content='<div class="shell page-heading"><h1 class="page-title">Publications</h1></div>'+sections['highlights']+content
 elif key!='home':
  content=content.replace('<h2>','<h1 class="page-title">',1).replace('</h2>','</h1>',1)
 else:
  content+=sections['contact'].replace('class="contact-section"','class="contact-section home-contact"')
 output=header+'<main id="main">'+content+foot
 output=output.replace('?v=4','?v=16')
 if key=='home':output=output.replace('<body>','<body class="home-page">')
 (R/filename).write_text(output)
 if key=='home':(R/'ssmt-study.html').write_text(output)
print(f'Built {len(routes)} pages: {len(highlight_data)} highlights, {len(pubs)} papers, {len(talks)} talks, {len(software)} software projects.')

# Publish only the generated website, never source documents or review screenshots.
import shutil
out=R/'dist'
if out.exists():shutil.rmtree(out)
out.mkdir()
for filename in [file for _,_,file in routes]+['ssmt-study.html','style.css','ssmt-study.css','app.js']:
 shutil.copy2(R/filename,out/filename)
shutil.copytree(R/'assets',out/'assets')
(out/'.nojekyll').write_text('')
(out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+site['url']+'sitemap.xml\n')
urls=[site['url']+('' if k=='home' else file) for k,_,file in routes]
(out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+escape(url)+'</loc></url>' for url in urls)+'</urlset>\n')

"""Rebuild from the numbered Markdown notes. Python 3.9+, no dependencies."""
from pathlib import Path
import math,re,os,datetime,html,email.utils
os.chdir(Path(__file__).parent)
esc=html.escape
base='https://software-field-notes.github.io/'
name='Software Engineering Field Notes'
tag='Reflections on software in the age of AI agents.'
author='Alfonso Pierantonio'
lines=[]
for i in range(93):
 t=i/92
 pts=[]
 for x in range(-10,824,4):
  u=x/810
  y=320+390*(t-.5)+150*math.sin(5.5*u-3*t+.4)+76*math.cos(10*u+4*t)-90*u
  pts.append(f'{x},{y:.1f}')
 lines.append('<polyline points="'+' '.join(pts)+'" stroke="'+('#ffad69' if i in (38,39) else '#a7e4c4')+'"/>')
Path('assets/lines.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 810 610"><rect width="810" height="610" fill="#00574e"/><g fill="none" stroke-width="1.45">'+''.join(lines)+'</g></svg>')
def page(folder,title,body,desc=tag,credit=author):
 p='../' if folder else './'
 canonical=base+folder
 nav=''.join(f'<a href="{p}{url}index.html" '+('aria-current="page"' if folder==url else '')+f'>{label}</a>' for label,url in [('Home',''),('Archive','archive/'),('About','about/'),('Contribute','contribute/')])
 Path(folder).mkdir(exist_ok=True)
 Path(folder+'index.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{canonical}"><link rel="icon" href="{p}assets/sfn.png"><link rel="alternate" type="application/rss+xml" href="{p}feed.xml"><link rel="stylesheet" href="{p}assets/style.css">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{base}assets/sfn.png"><meta property="og:type" content="{'article' if folder[:1].isdigit() else 'website'}"></head>
<body><nav><a class="logo" href="{p}index.html"><img src="{p}assets/sfn.png" alt="SFN"><span>{name if folder else author}</span></a><div class="links">{nav}</div></nav><main>{body}</main><footer><span>© 2026 {esc(credit)}</span><div class="links"><a href="{p}archive/index.html">All notes</a><a href="{p}feed.xml">RSS</a></div></footer></body></html>''')
def discussion(number):
 # Keep a single thread across title changes and both forms of the note URL.
 return f'''<section class="discussion" aria-labelledby="discussion-title">
<h2 id="discussion-title">Discussion</h2>
<p>Have you encountered something similar in your own work? What happened? I’d be particularly interested in experiences that challenge the interpretation offered here.</p>
<p class="sign-in">Sign in with GitHub to comment. Comments are public.</p>
<noscript>Enable JavaScript to read comments here or visit <a href="https://github.com/software-field-notes/software-field-notes.github.io/discussions">GitHub Discussions</a>.</noscript>
<script src="https://giscus.app/client.js"
 data-repo="software-field-notes/software-field-notes.github.io"
 data-repo-id="R_kgDOWet_AQ"
 data-category="Announcements"
 data-category-id="DIC_kwDOWet_Ac4DOmJO"
 data-mapping="specific" data-term="Field Note {number}" data-strict="1"
 data-reactions-enabled="1" data-emit-metadata="0" data-input-position="top"
 data-theme="light" data-lang="en" data-loading="lazy"
 crossorigin="anonymous" async></script>
</section>'''

def blocks(text):
 # A blank line inside a fenced example belongs to the example.
 for i,part in enumerate(text.split('```')):
  if i%2:
   yield '<pre><code>'+esc(part.strip('\n'))+'</code></pre>'
  else:
   for paragraph in part.strip().split('\n\n'):
    if paragraph:yield block(paragraph)

def block(s):
 if s=='[Eloru]':
  return '''<figure><video controls playsinline preload="metadata" poster="../assets/eloru.jpg" width="960" height="800" aria-labelledby="film" src="../assets/eloru.mp4"><a href="../assets/eloru.mp4">Watch the Eloru exchange</a></video>
<figcaption><span id="film"><i>Eloru. The Circle and the Square</i> · 1 min 11 sec · Eloru with English subtitles</span>
<details><summary>Read a summary of the exchange</summary>
<p>The opening cards describe how Alfonso passed messages between Claude (Oru) and ChatGPT (Elu) on 27 December 2026. From turn 25 onwards the agents exchanged messages through two files. The screen then shows their conversations side by side.</p>
<p>Oru says that if Bo touches the square, the square touches Bo. Does the same hold for moving towards it? Elu points out that the square can stay still as Bo approaches. Elu asks whether wanting to reach the square implies moving towards it. Oru says no. Bo thinks the square is on the left and heads left. The clip ends with Oru asking whether Bo knows the square is on the right.</p></details></figcaption></figure>'''
 if s=='---':return '<hr>'
 if re.match(r'^1\. ',s):
  return '<ol>'+''.join('<li>'+esc(re.sub(r'^\d+\. ','',line))+'</li>' for line in s.splitlines())+'</ol>'
 if s=='[Figure]':return '<figure><a href="../assets/jjodel.png"><img src="../assets/jjodel.png" alt="Jjodel frontend grew from 967 to 1,343 TypeScript files between 23 September and 20 December. The repository recorded 7,086 non-merge commits from 26 September to 20 December."></a><figcaption>Jjodel, 2026 · <a href="../assets/jjodel.png">Full resolution</a> · <a href="https://github.com/jjodel-modeling/jjodel-frontend">Repository</a></figcaption></figure>'
 el='h2' if s.startswith('## ') else 'blockquote' if s.startswith('> ') else 'p'
 s=re.sub(r'\[([^\]]+)\]\((https://[^)]+)\)',r'<a href="\2">\1</a>',esc(s.removeprefix('## ').removeprefix('> ')))
 s=re.sub(r'\*([^*]+)\*',r'<em>\1</em>',s)
 return f'<{el}>{s}</{el}>'
rows=items=''
teasers=[]
for file in sorted(Path('_notes').glob('[0-9][0-9][0-9].md')):
 n=file.stem
 title,date,lead,*content=file.read_text().strip().split('\n\n')
 title=title[2:]
 writer,affiliation=author,'University of L’Aquila'
 if date.startswith('By '):
  writer,_,affiliation=date[3:].partition(' | ')
  date,lead=lead,content.pop(0)
 byline=esc(writer)+(' · '+esc(affiliation) if affiliation else '')
 d=datetime.datetime.fromisoformat(date).replace(tzinfo=datetime.timezone.utc)
 label=d.strftime('%d %B %Y')
 url=base+n+'/'
 excerpt=lead if len(lead)<=190 else lead[:190].rsplit(' ',1)[0].rstrip('.,:;')+'…'
 teasers.append(f'''<div class="teaser">
 <div class="k">Field Note {n} &nbsp; / &nbsp; {label}</div>
 <h3><a href="{n}/index.html">{esc(title)}</a></h3>
 <p>{esc(excerpt)}</p></div>''')
 rows=f'<a class="row" href="../{n}/index.html"><span class="k">{n}</span><strong>{esc(title)}</strong><span>{label} ↗</span></a>'+rows
 items=f'<item><title>{esc(title)}</title><link>{url}</link><guid>{url}</guid><pubDate>{email.utils.format_datetime(d)}</pubDate><description>{esc(lead)}</description></item>'+items
 page(n+'/',title,f'<article><div class="k">Field Note {n} &nbsp; / &nbsp; {label}</div><h1>{esc(title)}</h1><div class="by">{byline}</div><p class="intro">{esc(lead)}</p>'+''.join(blocks('\n\n'.join(content)))+f'<p class="ref">Suggested citation<br>{esc(writer)}. “{esc(title)}” <i>{name}</i>, {n}, {label}. <a href="{url}">{url}</a></p></article>{discussion(n)}',lead,writer)
previous=''
if len(teasers)>1:
 previous='<section class="previous" aria-labelledby="previous-title"><h2 class="k" id="previous-title">Previous field notes</h2>'+''.join(teasers[-2::-1])+'</section>'
page('',name,f'<header><h1>{name}</h1><p>{tag}</p></header><section class="hero"><div><div class="k">Field Note {n} &nbsp; / &nbsp; {label}</div><h2><a href="{n}/index.html">{esc(title)}</a></h2><p>{esc(lead)}</p><a class="go" href="{n}/index.html">Read the field note &nbsp; →</a></div><a href="{n}/index.html" aria-label="Open the latest note"><img src="assets/lines.svg" alt=""></a></section>{previous}')
page('archive/','Archive · SFN','<header><h1>Archive</h1></header>'+rows)
page('about/','About · SFN',f'''<article><div class="k">About the series</div><h1>{name}</h1><p class="intro">{tag}</p><p>I’m Alfonso Pierantonio. I work on software modelling at the University of L’Aquila. I started these notes to keep track of the moments when working with AI agents made me reconsider something I thought I understood about software.</p><p>My starting point is <a href="https://jjodel.io">Jjodel</a>, a web-based modelling environment. I write about decisions that arose in its development, the traces they left and the questions I still have about them.</p><p>These are personal essays. I try to distinguish what I remember, what the project records show and what would require a separate study.</p><p><a href="../archive/index.html">Browse the notes →</a></p><p><a href="../contribute/index.html">Propose a field note →</a></p></article>''')
page('contribute/','Contribute · SFN','''<article>
<div class="k">Software Engineering Field Notes</div>
<h1>Propose a field note</h1>
<p class="intro">What happened while you were working with AI agents that made you reconsider something you thought you knew about software?</p>
<p>In <a href="../001/index.html">the first field note</a>, two ordinary words became surprisingly difficult to interpret. With several agents at work, what exactly did “go ahead” authorise?</p>
<p>If you have a moment like that to share, I’d like to hear about it. You can start with a few sentences. A question you are still struggling with is welcome.</p>
<h2>Send a short proposal</h2>
<p>Email <a href="mailto:alfonso.pierantonio@univaq.it">alfonso.pierantonio@univaq.it</a> with a working title, the episode you want to describe and the question it raises. Please include your name and, if you wish, your affiliation.</p>
<blockquote>“Two agents passed their tests independently. When we integrated their changes, each assumed the other owned the migration. Where should we have recorded that decision?”</blockquote>
<p class="by">Illustrative proposal · fictional example</p>
<h2>Writing the note</h2>
<p>Write in English, in your own voice. About 800–1,500 words usually gives you room to explore one episode. Use these questions as a starting point and choose your own structure.</p>
<p><strong>What happened?</strong> Put us in the room. What were you trying to do, who was involved and what decision did you face?</p>
<p><strong>What surprised you?</strong> Walk us through an example. Distinguish what you recall from what you can verify. Include a figure or a link if it helps readers follow your reasoning.</p>
<p><strong>What remains open?</strong> Tell us what you would do differently, what else could explain the outcome and what you would like to ask others.</p>
<p>Before sharing material, remove confidential details and personal data. Include only code, images and conversations you have permission to share.</p>
<p><a class="go" download="field-note.md" href="../assets/field-note.md">Download the Markdown template ↓</a></p>
</article>''','Propose a first-person account of working with AI agents in software development.')
Path('feed.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{name}</title><link>{base}</link><description>{tag}</description>{items}</channel></rss>')

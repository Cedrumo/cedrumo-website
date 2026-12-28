"""Only add a link to the current four CEDRUMO pages. No replacement of whole pages."""
from pathlib import Path
import hashlib
root=Path(__file__).resolve().parents[2]
items=[
('de','Mehr von CEDRUMO','Wissen, was geöffnet hat.','abffc7a86034650744e1154661b500af324b2d57'),
('en','More from CEDRUMO','Know what’s open.','e2d7a2adc7f1519cb6cb28a0ca747055cd816efd'),
('es','Más de CEDRUMO','Descubre qué está abierto.','7152f09ec7d9a8399a76dabaac391deed00beec1'),
('en/us','More from CEDRUMO','Know what’s open.','4cfd41fd809d6f7342f5f82f5b617bc9d5bcbadd')]
changes={}
for path,more,tag,sha in items:
    f=root/path/'index.html'
    page=f.read_text()
    if 'mola-teaser' in page: continue
    if hashlib.sha1(f.read_bytes()).hexdigest()!=sha:
        raise SystemExit('Check current live page before integration: '+path)
    assert page.count('</head>')==page.count('<footer')==1
    banner=f'<aside class="mola-teaser"><a href="/MOLA/{path[:2]}/"><img loading="lazy" src="/MOLA/media/mola.png" alt="" width="44" height="44"><span><small>{more}</small><strong>MOLA Mallorca</strong> · {tag}</span><b aria-hidden="true">↗</b></a></aside>'
    changes[f]=page.replace('</head>','<link rel="stylesheet" href="/MOLA/teaser.css?v=1">\n</head>').replace('<footer',banner+'\n  <footer')
for f,page in changes.items(): f.write_text(page)

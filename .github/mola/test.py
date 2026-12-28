"""Link, language, SEO and safety checks. No external requests."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,urljoin
from xml.etree import ElementTree as ET
import sys
root=Path(__file__).resolve().parents[2]
preview='--preview' in sys.argv
base=root.parent/'Vorschau' if preview else root
class Page(HTMLParser):
    def __init__(self,path):
        super().__init__()
        self.tags=[]
        self.feed(path.read_text())
    def handle_starttag(self,tag,attrs):
        self.tags.append((tag,dict(attrs)))
    def get(self,tag):
        return [a for k,a in self.tags if k==tag]
pages={p:Page(p) for p in (base/'MOLA').rglob('index.html')}
assert len(pages)==13
links=0
for p,doc in pages.items():
    lang=doc.get('html')[0]['lang']
    assert len(doc.get('h1'))==1
    assert lang in ('de','en','es')
    assert all('alt' in a for a in doc.get('img'))
    assert len([a for a in doc.get('link') if a.get('rel')=='canonical'])==1
    alternates={a['hreflang'] for a in doc.get('link') if a.get('rel')=='alternate'}
    if p.parent.name!='app': assert alternates=={'de','es','en','x-default'}
    og=next(a['content'] for a in doc.get('meta') if a.get('property')=='og:image')
    assert (base/urlsplit(og).path[1:]).is_file()
    if doc.get('form'):
        assert doc.get('form')[0]['action']==('#' if preview else 'https://cedrumo.com/MOLA/contact.php')
        assert {'company','name','email','tel','town','message','format','read'} <= {a.get('name') for _,a in doc.tags}
    for _,a in doc.tags:
        ref=a.get('href') or a.get('src')
        if not ref or ref.startswith(('mailto:','https:')): continue
        target=urlsplit(urljoin('/'+str(p.relative_to(base)),ref))
        path=base/target.path.lstrip('/')
        if path.is_dir(): path/='index.html'
        assert path.is_file(),(p,ref)
        if target.fragment: assert target.fragment in {a.get('id') for k,a in pages[path].tags},(p,ref)
        links+=1
if not preview:
    sm=ET.parse(root/'sitemap.xml')
    urls=[e.text for e in sm.findall('.//{*}loc') if '/MOLA/' in e.text]
    assert len(urls)==len(set(urls))==9
    for target in urls: assert (root/urlsplit(target).path[1:]/'index.html').is_file()
    assert (root/'MOLA/contact.php').is_file()
    for path in ['de','en','en/us','es']:
        f=root/path/'index.html'
        if (root/'es').is_dir():
            assert f.read_text().count('class="mola-teaser"')==1
            assert 'href="/MOLA/'+path[:2]+'/"' in f.read_text()
print(f'{len(pages)} pages, {links} internal links and assets OK')

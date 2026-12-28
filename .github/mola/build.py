"""Produce static IONOS pages. Run with Python 3.9+ from any working directory."""
from pathlib import Path
from html import escape
import json, re, sys, os, shutil, hashlib
here=Path(__file__).resolve().parent
root=here.parents[1]
src=root/'MOLA'
preview='--preview' in sys.argv
base=root.parent/'Vorschau' if preview else root
out=base/'MOLA'
url='https://cedrumo.com'
languages=['de','en','es']
store=(here/'store.txt').read_text().strip()
assert not store or re.fullmatch(r'https://apps\.apple\.com/[a-zA-Z0-9_./-]*id[0-9]+',store)
rows=[row.split('|') for row in (here/'copy.txt').read_text().splitlines() if row.strip()]
assert all(len(row)==4 for row in rows)
assert len({r[0] for r in rows})==len(rows)
if preview:
    shutil.copytree(src/'media',out/'media',dirs_exist_ok=True)
    shutil.copytree(root/'assets/fonts',base/'assets/fonts',dirs_exist_ok=True)
    for name in ['site.css','site.js']:
        shutil.copyfile(src/name,out/name)
def path(l='',page=''):
    return '/MOLA/'+(page+'/' if page else '')+(l+'/' if l else '')
def save(route,body):
    target=base/route.strip('/')/'index.html'
    target.parent.mkdir(parents=True,exist_ok=True)
    if preview:
        def convert(m):
            link=m[2]
            if not link.startswith(('/MOLA/','/assets/')):
                return m[1]+url+link
            rel=link.split('#')[0]
            return m[1]+os.path.relpath(base/rel[1:],target.parent)+('/index.html' if rel.endswith('/') else '')+link[len(rel):]
        body=body.replace('action="https://cedrumo.com/MOLA/contact.php"','action="#"')
        body=re.sub(r'((?:href|src)=")(/[^"]*)',convert,body)
    target.write_text(body+'\n')
def version(file):
    return file+'?v='+hashlib.sha256((src/file).read_bytes()).hexdigest()[:10]
def svg(d):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/></svg>'
arrow=svg('M4 12h16m-7-7 7 7-7 7')
globe=svg('M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M2 12h20M12 2q-9 10 0 20 9-10 0-20Z')
apple='<svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor"><path d="M17.1.9c.1 2.4-1.9 5-4.6 5C12.2 3.7 14.6 1 17.1.9ZM20.9 8.3c-3.5 2.2-3 7.1.7 8.4-1 2.6-3 6.4-5.3 6.4-1.4 0-2.2-.9-4-.9-1.6 0-2.5.9-3.9.9C5.7 23.1 2.6 17 2.6 13c0-5.8 4.5-7.9 7.6-6.7 2.3 1 2.2 1 4.9 0 2.1-.7 4.4-.1 5.8 2Z"/></svg>'
icons=['M3 9h18l-2 11H5ZM7 9l4-6m6 6-4-6M10 13v3m4-3v3','M9 8V5h6v3m-3-3V2h5M7 9h10v12H7ZM7 14h10','M9 3h6v6h6v6h-6v6H9v-6H3V9h6Z','M3 7h18v13H3ZM9 7V4h6v3M12 11v5m-2.5-2.5h5','M4 20 17 7M14 4l4 4 2-2-4-4M7 17l-2-2-3 3 3 3 3-3M12 21q0-9 10-9 0 9-10 9Z','M4 3v6q0 3 3 3t3-3V3M7 3v18M19 21V3q-5 3-4 11h4','M3 4h18l-9 10ZM12 14v7M8 21h8M7 8h10','M3 7h14v6q0 5-5 5H8q-5 0-5-5ZM17 8h2a3 3 0 0 1 0 6h-2M3 21h16M8 2v2m5-2v2']
pin='M20 10q0 5-8 12Q4 15 4 10a8 8 0 1 1 16 0M15 10a3 3 0 1 1-6 0 3 3 0 1 1 6 0'
cal='M3 5h18v16H3ZM3 10h18M8 3v4m8-4v4M8 15l3 3 5-5'
adicons=['M2 5h20v14H2ZM6 10h5m-5 4h8m2-4h2',pin,icons[7],'M12 2l3 6 7 1-5 5 1 7-6-3-6 3 1-7-5-5 7-1Z',cal,'M3 9h6l11-5v16L9 15H3ZM6 15l2 6h4l-2-6','M12 2 3 6v6q0 6 9 10 9-4 9-10V6ZM8 12l3 3 5-6','M4 16 17 3l4 4L8 20l-5 1ZM14 6l4 4']
def clock(i):
    face,ink,rim=['087647 ffffff 087647','f2c153 483200 996900','bf3835 ffffff bf3835','eef1f2 53646e 657781','def1fb 145b86 20719b','124b61 ffffff 124b61'][i].split()
    return f'<svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10.5" fill="#{face}" stroke="#{rim}" stroke-width="1.6"/><path d="M12 3.2v2M7 16.5V9l5 4 5-4v7.5" fill="none" stroke="#{ink}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def ikat():
    shapes=''
    for x in range(4):
        for y in range(-1,5):
            color=['128478','f2c153','ba593d','7dc8c1'][(x+y)%4]
            shapes+=f'<path fill="#{color}" transform="translate({x*25+12.5} {y*25+12.5+x%2*12.5})" d="M0-12.75 9.75-3 6 0 9.75 3 0 12.75-9.75 3-6 0-9.75-3Z"/>'
    return '<svg class="ikat" aria-hidden="true" viewBox="0 0 100 100">'+shapes+'</svg>'
def alt(page):
    return ''.join(f'<link rel="alternate" hreflang="{lang or "x-default"}" href="{url+path(lang,page)}">' for lang in languages+[''])
def head(page,title,desc,lang):
    canonical=url+path(lang,page)
    cover=url+'/MOLA/media/og-'+(lang or 'en')+('-business' if page=='business' else '')+'.jpg'
    return f"""<!doctype html>
<html lang="{lang or 'en'}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{canonical}">{alt(page)}
<meta name="theme-color" content="#faf5eb"><link rel="icon" href="/MOLA/media/mola.png">
<link rel="apple-touch-icon" href="/MOLA/media/mola.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="MOLA Mallorca">
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{cover}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/MOLA/{version('site.css')}">
<script defer src="/MOLA/{version('site.js')}"></script></head>"""
def phone(v,alt):
    return f'''<a class="phone" aria-label="{t["show"]} · {alt}" href="/MOLA/media/{l}-{v}.webp"><img src="/MOLA/media/{l}-{v}.webp" width="722" height="1523" alt="{alt}" loading="{'lazy' if v=='pharmacy' else 'eager'}" fetchpriority="{'low' if v=='pharmacy' else 'high'}"></a>'''
def link(href,label,style='button',ev=''):
    return f'<a class="{style}" href="{href}" data-event="{ev}">{label} {arrow}</a>'
def product():
    a,b=[('Wissen, was','geöffnet hat.'),('Know what’s','open.'),('Descubre qué','está abierto.')][idx]
    badge=f'<a class="store" data-event="store" href="{store}">{apple}{t["download"]}</a>' if store else f'<span class="store">{apple}{t["soon"]}</span>'
    features=''.join(f'<article>{svg(ic)}<h3>{t[k]}</h3><p>{t["f"+str(i+1)]}</p></article>' for i,(ic,k) in enumerate(zip([pin,cal,icons[2]],["find","time","pharm"])))
    cats=''.join(f'<li>{svg(icons[i])}{t["c"+str(i)]}</li>' for i in range(8))
    signals=''.join(f'<article>{clock(i)}<div><h3>{t["s"+str(i)]}</h3><p>{t["d"+str(i)]}</p></div></article>' for i in range(6))
    return f"""
<section class="hero shell">
<div class="copy"><h1><small>MOLA Mallorca <span>–</span></small> {a} <br><em>{b}</em></h1>
<p>{t['intro']}</p><div class="actions">{badge}{link('#features',t['explore'],'text')}</div></div>
<div class="scene">{phone('main',t['appalt'])}<a class="float" href="#signal">{clock(0)}{clock(1)}{clock(2)}<span>{t['lights']}</span></a></div>
</section>
<section class="white" id="features"><div class="shell pad">
<div class="eyebrow">{t['features']}</div><h2>{t['benefits']}</h2><p class="lead">{t['people']}</p>
<div class="features">{features}</div>
<h3>{t['cats']}</h3><ul class="cats">{cats}</ul></div></section>
<section class="shell pad" id="signal"><div class="eyebrow">{t['signal']}</div><h2>{t['meaning']}</h2>
<div class="signal">{signals}</div><p>{t['exception']}</p></section>
<section id="quality" class="white"><div class="shell pad split"><div class="scene street">{phone('pharmacy',t['pharm'])}</div>
<div><div class="eyebrow">{t['data']}</div><h2>{t['sources']}</h2><p>{t['compare']}</p>
<h3>{t['correct']}</h3><p>{t['report']}</p><p class="fine">{t['caution']}</p></div></div></section>
<section class="ocean"><div class="shell pad">{ikat()}<h2>{t['pitch']}</h2><div class="actions">{link(business+'#contact',t['partner'],'button','partner')}{link(business,t['discover'],'text','formats')}</div></div></section>"""
def form():
    fields=''
    for k,autocomplete,kind,limit in [('company','organization','text',120),('name','name','text',100),('town','address-level2','text',100),('email','email','email',180),('tel','tel','tel',40)]:
        fields+=f'<label>{t[k]}{"" if k=="tel" else " *"}<input name="{k}" type="{kind}" autocomplete="{autocomplete}" maxlength="{limit}" {"" if k=="tel" else "required"}></label>'
    options=''.join(f'<option value="{i}">{t["a"+str(i)]}</option>' for i in range(8))
    return f"""<section class="white" id="contact"><div class="shell pad split"><div><div class="eyebrow">{t['contact']}</div>
<h2>{t['quote']}</h2><p>{t['terms']}</p><a href="mailto:info@cedrumo.com">info@cedrumo.com</a></div>
<form method="post" action="https://cedrumo.com/MOLA/contact.php" data-test="{t['test']}" data-ok="{t['ok']}" data-error="{t['error']}" data-checked="{t['checked']}">
<p>{t['required']}</p>{fields}
<label>{t['format']}<select name="format"><option value="help">{t['advice']}</option>{options}</select></label>
<label class="wide">{t['message']} *<textarea rows="4" name="message" maxlength="2400" required></textarea></label>
<input type="text" name="website" value="" hidden tabindex="-1" autocomplete="off">
<p>{t['submitinfo']} <a href="{privacy}" target="_blank" rel="noopener">{t['privacy']}</a></p>
<label class="wide agree"><input type="checkbox" required name="read" value="yes">{t['read']}</label>
<button disabled class="button" type="submit">{t['send']}{arrow}</button><output role="status"></output></form></div></section>"""
def sales():
    ads=''
    for i,ic in enumerate(adicons):
        status='available' if not i else 'service' if i==7 else 'planned'
        ads+=f'<article class="{status}">{svg(ic)}<small>{t[status]}</small><h3>{t["a"+str(i)]}</h3><p>{t["b"+str(i)]}</p>{link("#contact",t["contact"],"text","partner").replace("data-event",f"data-format={i} data-event")}</article>'
    partners=''.join(f'<figure><img loading="lazy" src="/MOLA/media/{file}.webp" alt=""><figcaption>{name}</figcaption></figure>' for file,name in [('birgit-schatz','Birgit Schatz · Cala Rajada'),('cedrumo','CEDRUMO'),('dme-consult','DME Consult'),(l+'-design',t['design'])])
    return f"""<section class="hero shell biz"><div class="copy"><div class="eyebrow">{t['advert']}</div>
<h1>{t['bt']} <em>{t['bt2']}</em></h1><p>{t['bi']}</p><div class="actions">{link('#contact',t['partner'],'button','partner')}{link('#formats',t['discover'],'text','formats')}</div></div>
<div class="scene cafe">{phone('ad',t['adalt'])}<span class="float">{svg(icons[5])}{t['sample']}</span></div></section>
<section class="white"><div class="shell pad why"><h2>{t['why']}</h2><p>{t['whytext']}</p><strong>{globe} {t['langs']}</strong><strong>{svg(pin)} {t['direct']}</strong></div></section>
<section id="formats" class="shell pad"><div class="eyebrow">{t['advert']}</div><h2>{t['formats']}</h2><p class="lead">{t['ready']}</p>
<div class="ads">{ads}</div><p class="note">{t['independent']}</p><div class="offer">{link('#contact',t['quote'],'button','partner')}</div></section>
<section id="partners" class="ocean"><div class="shell pad"><h2>{t['partners']}</h2><div class="partners">{partners}</div></div></section>{form()}"""
def layout(page):
    biz=page=='business'
    title=t['bt']+' '+t['bt2']+' | MOLA' if biz else t['privacy']+' · MOLA Mallorca' if page else t['title']
    desc=t['bi'] if biz else t['p1']+' info@cedrumo.com.' if page else t['intro']
    langs=''.join(f'<a lang="{lang}" hreflang="{lang}" href="{path(lang,page)}" {"aria-current=page" if lang==l else ""}>{name}</a>' for lang,name in zip(languages,['Deutsch','English','Español']))
    nav=[('formats','formats'),('partners','partners'),('contact','contact')] if biz else [('features','features'),('signal','lights'),('quality','data')]
    links=''.join(f'<a data-event="{"partner" if anchor=="contact" else ""}" href="{business if biz else home}#{anchor}">{t[key]}</a>' for anchor,key in nav)
    logo=f'<a class="brand" href="{home}"><img width="44" height="44" src="/MOLA/media/mola.png" alt="">MOLA</a>'
    legal=['/de/impressum/','/en/legal/','/es/aviso-legal/'][idx]
    body=sales() if biz else product()
    qr=''.join(f'<a href="/MOLA/media/qr-{k}.svg" aria-label="{t["qr"]} · {t[label]}"><img loading="lazy" width="100" height="100" alt="" src="/MOLA/media/qr-{k}.svg">{t[label]}</a>' for k,label in [('app','qrapp'),('business','qrpartner')])
    return head(page,title,desc,l)+f"""<body><a class="skip" href="#main">{t['skip']}</a>
<header><div class="shell top">{logo}<nav id="nav">{links}</nav>
<details><summary aria-label="{t['language']} · {l.upper()}">{globe}{l.upper()}{svg('M6 9l6 6 6-6')}</summary><div>{langs}</div></details>
{link(home if biz else business,t['home'] if biz else t['business'],'jump','' if biz else 'formats')}
<button id="menu" aria-label="{t['navigation']}" aria-controls="nav" aria-expanded="false">{svg('M3 6h18M3 12h18M3 18h18')}</button>
</div></header><main id="main">{body}</main>
<footer class="shell"><div>{logo}<p>© CEDRUMO Digital Ventures GmbH</p><div class="footlinks"><a href="{url+legal}">{t['legal']}</a><a href="{privacy}">{t['privacy']}</a><a href="mailto:info@cedrumo.com">{t['contact']}</a><a href="{business}" data-event="formats">{t['business']}</a></div>
<p class="fine">{t['demo']} {'' if store else t['qrnote']}</p></div><div class="codes">{qr}</div></footer></body></html>"""
pages=['','business','privacy']
for idx,l in enumerate(languages):
    t={r[0]:escape(r[idx+1]) for r in rows}
    home,business,privacy=[path(l,p) for p in pages]
    for page in pages:
        if page=='privacy':
            # Authored legal pages, maintained independently from marketing copy.
            f=src/'privacy'/l/'index.html'
            if not f.exists():raise FileNotFoundError(f)
            if preview:
                shutil.copytree(root/'assets/legal',base/'assets/legal',dirs_exist_ok=True)
                save(path(l,page),f.read_text().rstrip())
            continue
        save(path(l,page),layout(page))
for page in pages+['app']:
    dest='' if page=='app' else page
    labels=['Deutsch','English','Español']
    title='MOLA Mallorca · '+('Advertise with us' if dest=='business' else 'Privacy' if dest else 'Opening hours')
    links=''.join(f'<a class="button" lang="{lang}" href="{path(lang,dest)}">{label}</a>' for lang,label in zip(languages,labels))
    target=store if page=='app' else ''
    save(path('',page),head(page,title,title,'').replace(alt('app'),'<meta name="robots" content="noindex">')+f'<body data-router data-store="{target}"><main class="shell pad"><h1>MOLA Mallorca</h1><div class="actions">{links}</div></main></body></html>')
if not preview:
    sitemap=root/'sitemap.xml'
    old=re.sub(r'  <!-- MOLA begin -->.*?  <!-- MOLA end -->\n','',sitemap.read_text(),flags=re.S)
    section='  <!-- MOLA begin -->\n'
    for page in pages:
        for l in languages:
            section+=f'  <url><loc>{url+path(l,page)}</loc>'+alt(page).replace('<link','<xhtml:link').replace('">','"/>')+'</url>\n'
    sitemap.write_text(old.replace('</urlset>',section+'  <!-- MOLA end -->\n</urlset>'))

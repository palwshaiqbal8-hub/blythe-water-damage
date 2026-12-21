import os,glob,re
from bs4 import BeautifulSoup
BASE='https://blythewaterdamage.online'
for page in glob.glob('*.html'):
    s=open(page).read()
    s=s.replace(BASE+'/index.html',BASE+'/').replace('href="style.css"','href="style.css?v=20261221"').replace('href="/style.css"','href="/style.css?v=20261221"')
    soup=BeautifulSoup(s,'html.parser')
    footer=soup.find('footer')
    if footer:
        for name,href in [('Vidal','vidal-ca.html'),('Earp','earp-ca.html')]:
            if not footer.find('a',href=href) and not footer.find('a',href='/'+href):
                desert=footer.find('a',href=re.compile('desert-center-ca\\.html'))
                if desert:
                    li=desert.find_parent('li')
                    a=soup.new_tag('a',href=('/'+href if page=='404.html' else href)); a.string=name
                    if li:
                        newli=soup.new_tag('li'); newli.append(a); li.insert_after(newli)
                    else:
                        desert.insert_after(a)
    if page=='index.html':
        for p in soup.find_all('p'):
            if 'two pages for nearby areas' in p.get_text():
                p.string='Blythe is the main service area. Mesa Verde, Desert Center, Vidal, and Earp each have local water damage guidance for homes, mobile homes, and RVs.'
        for h in soup.find_all('h2'):
            if h.get_text(' ',strip=True)=='Service Area Coverage' and not soup.find(class_='areas-line'):
                p=BeautifulSoup('<p class="areas-line">Service areas: <a href="/">Blythe</a>, <a href="mesa-verde-ca.html">Mesa Verde</a>, <a href="desert-center-ca.html">Desert Center</a>, <a href="vidal-ca.html">Vidal</a>, and <a href="earp-ca.html">Earp</a>.</p>','html.parser').find('p')
                h.insert_after(p)
    out=str(soup)
    if not out.lower().startswith('<!doctype'): out='<!DOCTYPE html>\n'+out
    open(page,'w').write(out)
css=open('style.css').read()
marker='/* Compact header polish */'
if marker not in css:
    css+='''\n/* Compact header polish */
.topbar .brand,.brand{text-decoration:none!important}
.topbar{flex-wrap:nowrap;padding:12px 20px}
.topbar .wrap{display:flex;align-items:center;justify-content:space-between;gap:18px;width:100%;max-width:1180px;margin:0 auto}
.topbar nav ul{display:flex;align-items:center;gap:14px;flex-wrap:nowrap;list-style:none;margin:0;padding:0}
.topbar nav a{display:inline-block;padding:6px 2px}
@media(max-width:900px){.topbar nav{display:none}.topbar{padding:10px 14px}}
@media(max-width:720px){.topbar{flex-wrap:nowrap}.brand{font-size:16px;max-width:48vw}.navcall{font-size:14px;padding:9px 10px}}
'''
    open('style.css','w').write(css)
allhtml='\n'.join(open(p).read() for p in glob.glob('*.html'))
print('index schema refs',allhtml.count(BASE+'/index.html'),'areas line',allhtml.count('areas-line'),'css version',allhtml.count('style.css?v=20261221'))
print('DONE phase3')
os.remove(__file__)

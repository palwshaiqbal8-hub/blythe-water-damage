import os,glob
from bs4 import BeautifulSoup
thin=['dishwasher-leak-cleanup.html','refrigerator-water-line-leak-cleanup.html','washing-machine-overflow-cleanup.html','toilet-overflow-cleanup.html','wet-carpet-drying.html']
for page in thin:
    soup=BeautifulSoup(open(page).read(),'html.parser')
    for h in list(soup.find_all('h2')):
        txt=h.get_text(' ',strip=True).lower()
        if ('question' in txt or 'frequently asked' in txt) and not h.find_parent(class_='expanded'):
            node=h
            while node:
                nxt=node.find_next_sibling()
                node.decompose()
                if not nxt or nxt.name=='h2' or nxt.name=='section' or nxt.get('id')=='callnow': break
                node=nxt
    details=len(soup.select('section.expanded details'))
    print(page,'expanded faqs',details,'words',len(soup.get_text(' ',strip=True).split()))
    out=str(soup).replace('style.css?v=20261221','style.css?v=20261221b')
    if not out.lower().startswith('<!doctype'): out='<!DOCTYPE html>\n'+out
    open(page,'w').write(out)
for page in glob.glob('*.html'):
    if page in thin: continue
    s=open(page).read().replace('style.css?v=20261221','style.css?v=20261221b')
    open(page,'w').write(s)
css=open('style.css').read()
marker='/* Hero lead contrast */'
if marker not in css:
    css+='\n/* Hero lead contrast */\n.hero .lead{color:#fff}.hero .lead a{color:#fff;font-weight:800;text-decoration:underline;text-underline-offset:3px}\n'
    open('style.css','w').write(css)
print('DONE phase4')
os.remove(__file__)

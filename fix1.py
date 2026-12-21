import os,re,glob,json,html
from bs4 import BeautifulSoup
from PIL import Image,ImageDraw,ImageFont,ImageOps
BASE='https://blythewaterdamage.online'
PHONE='(760) 907-0738'; TEL='tel:+17609070738'; CALL='Call '+PHONE
AREAS=['Blythe','Mesa Verde','Desert Center','Vidal','Earp']
AREALINE='Service areas: Blythe, Mesa Verde, Desert Center, Vidal, and Earp.'
DATE='2026-12-21'
ALT={'hero-water-damage':'Water damage cleanup equipment drying a Blythe home','water-extraction':'Water extraction equipment removing standing water indoors','drying-equipment':'Air movers and dehumidifiers drying water damaged rooms','flood-cleanup':'Flood water cleanup inside a home','burst-pipe':'Burst pipe water damage repair','desert-home':'Desert home exterior near Blythe California','laundry-flood':'Laundry room flood water cleanup','plumber-tools':'Tools used to stop a plumbing leak','roof-leak':'Roof leak water damage inside a home','water-heater':'Water heater leak cleanup'}

def font(size):
    for p in glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/*.ttf',recursive=True):
        try: return ImageFont.truetype(p,size)
        except: pass
    return ImageFont.load_default()

# Images first, from existing assets
imginfo={}; before=0; after=0
hero=Image.open('images/hero-water-damage.jpg').convert('RGB')
og=ImageOps.fit(hero,(1200,630))
ov=Image.new('RGBA',(1200,630),(0,0,0,0)); d=ImageDraw.Draw(ov); d.rectangle([0,360,1200,630],fill=(4,38,63,225)); og=Image.alpha_composite(og.convert('RGBA'),ov).convert('RGB'); d=ImageDraw.Draw(og)
d.text((56,386),'Blythe Water Damage',font=font(64),fill='white')
d.text((56,466),CALL,font=font(52),fill=(255,209,102))
d.text((56,540),'Blythe  Mesa Verde  Desert Center  Vidal  Earp',font=font(30),fill='white')
og.save('images/og-image.jpg',quality=84,optimize=True,progressive=True)
for size,name in [(32,'favicon.png'),(180,'apple-touch-icon.png'),(192,'icon-192.png')]:
    im=Image.new('RGB',(size,size),(7,61,102)); d=ImageDraw.Draw(im); d.ellipse([size*.18,size*.08,size*.82,size*.92],fill=(32,156,214)); d.text((size*.36,size*.24),'B',font=font(int(size*.52)),fill='white'); im.save(name,optimize=True)
open('favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="18" fill="#073d66"/><path d="M50 8C50 8 20 42 20 62a30 30 0 0 0 60 0C80 42 50 8 50 8z" fill="#209cd6"/><text x="50" y="76" font-family="Arial" font-size="42" font-weight="700" fill="#fff" text-anchor="middle">B</text></svg>')
for path in sorted(glob.glob('images/*.jpg')):
    if os.path.basename(path)=='og-image.jpg': continue
    stem=os.path.splitext(os.path.basename(path))[0]; im=Image.open(path).convert('RGB'); w,h=im.size; before+=os.path.getsize(path); variants={}
    for vw in [480,800,1200]:
        if w>vw+40:
            out=f'images/{stem}-{vw}.webp'; im.resize((vw,round(h*vw/w)),Image.LANCZOS).save(out,'WEBP',quality=72,method=6); variants[vw]=out
    out=f'images/{stem}.webp'; im.resize((min(w,1200),round(h*min(w,1200)/w)),Image.LANCZOS).save(out,'WEBP',quality=74,method=6); variants[min(w,1200)]=out
    small=im.copy(); small.thumbnail((1200,1200),Image.LANCZOS); small.save(path+'.tmp','JPEG',quality=78,optimize=True,progressive=True)
    if os.path.getsize(path+'.tmp')<os.path.getsize(path): os.replace(path+'.tmp',path)
    else: os.remove(path+'.tmp')
    after+=os.path.getsize(path); imginfo[stem]={'w':w,'h':h,'variants':variants}; print('IMG',path,w,h,before,after,sorted(variants))
print('JPG bytes before after',before,after)

HEADER='''<header class="topbar"><a class="brand" href="{p}">Blythe Water Damage</a><nav class="navlinks"><a href="{p}#services">Services</a><a href="{p}service-areas.html">Service Areas</a><a href="{p}blogs.html">Blogs</a><a href="{p}contact.html">Contact</a></nav><a class="navcall" href="tel:+17609070738">Call (760) 907-0738</a></header>'''
FOOTER='''<footer><p><strong>Blythe Water Damage</strong></p><p class="areas">Service areas: Blythe, Mesa Verde, Desert Center, Vidal, and Earp.</p><p><a href="tel:+17609070738">Call (760) 907-0738</a></p><p><a href="{p}contact.html">Contact</a> <a href="{p}privacy-policy.html">Privacy Policy</a> <a href="{p}terms-of-service.html">Terms of Service</a></p></footer>'''
contact=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Contact Blythe Water Damage Call (760) 907-0738</title><meta name="description" content="Call (760) 907-0738 for water damage help in Blythe, Mesa Verde, Desert Center, Vidal, and Earp. Referral service disclosure and service links."><link rel="stylesheet" href="style.css"></head><body>{HEADER.format(p='')}<main><section class="hero"><div class="wrap"><h1>Contact Blythe Water Damage</h1><p>Call for water damage help in Blythe, Mesa Verde, Desert Center, Vidal, and Earp. Phone contact is the fastest way to explain the source of the water, the rooms affected, and the flooring involved.</p></div></section><section class="section"><div class="wrap"><h2>When to call</h2><ul><li>Standing water from a burst pipe, appliance, water heater, or flood</li><li>Sewage or toilet overflow that needs careful cleanup</li><li>Wet carpet, walls, cabinets, or ceilings that need drying</li><li>Storm or roof leak water entering the home</li></ul><h2>What to say when you call</h2><ul><li>Your town and the best callback number</li><li>Where the water came from and whether it has stopped</li><li>Which rooms and materials are wet</li><li>Whether sewage, storm water, or clean water is involved</li><li>Any access notes for a home, mobile home, or RV</li></ul><h2>Service areas</h2><p><a href="/">Blythe</a>, <a href="mesa-verde-ca.html">Mesa Verde</a>, <a href="desert-center-ca.html">Desert Center</a>, <a href="vidal-ca.html">Vidal</a>, and <a href="earp-ca.html">Earp</a>. See all <a href="service-areas.html">service areas</a>.</p><h2>Popular services</h2><ul><li><a href="emergency-water-damage-restoration.html">Emergency water damage restoration</a></li><li><a href="flood-damage-restoration.html">Flood damage restoration</a></li><li><a href="sewage-cleanup.html">Sewage cleanup</a></li><li><a href="water-extraction-and-structural-drying.html">Water extraction and structural drying</a></li><li><a href="appliance-leak-cleanup.html">Appliance leak cleanup</a></li><li><a href="storm-damage-restoration.html">Storm damage restoration</a></li></ul><h2>Referral disclosure</h2><p>Blythe Water Damage is a referral service. Calls may be recorded and shared with a local provider who can discuss availability, scope, and price. Read the <a href="privacy-policy.html">privacy policy</a> and <a href="terms-of-service.html">terms of service</a> before you call.</p></div></section></main>{FOOTER.format(p='')}</body></html>'''
notfound=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Page Not Found Blythe Water Damage Call (760) 907-0738</title><meta name="description" content="That page was not found. Call (760) 907-0738 for water damage help in Blythe, Mesa Verde, Desert Center, Vidal, and Earp."><link rel="stylesheet" href="/style.css"></head><body>{HEADER.format(p='/')}<main><section class="hero"><div class="wrap"><h1>Page Not Found</h1><p>The page you wanted is not here. Call for water damage help in Blythe, Mesa Verde, Desert Center, Vidal, and Earp, or use a link below.</p></div></section><section class="section"><div class="wrap"><h2>Helpful links</h2><ul><li><a href="/">Water damage home</a></li><li><a href="/emergency-water-damage-restoration.html">Emergency water damage restoration</a></li><li><a href="/sewage-cleanup.html">Sewage cleanup</a></li><li><a href="/flood-damage-restoration.html">Flood damage restoration</a></li><li><a href="/contact.html">Contact</a></li></ul></div></section></main>{FOOTER.format(p='/')}</body></html>'''
open('contact.html','w').write(contact); open('404.html','w').write(notfound)

REPL=[('water-extraction-structural-drying.html','water-extraction-and-structural-drying.html'),('Other services in this Blythe cluster:','Related services for Blythe, Mesa Verde, Desert Center, Vidal, and Earp:'),('Other services in this cluster:','Related services for Blythe, Mesa Verde, Desert Center, Vidal, and Earp:'),('How the Cluster Works','How the Service Areas Work'),('How the cluster works','How the service areas work'),('nine service pages','service pages'),('Nine service pages','Service pages'),('nine services','services'),('Nine services','Services'),('9 services','services'),('main town in this cluster','main town in this service area'),('same cluster site','same local service area'),('Blythe cluster site','Blythe water damage site'),('a cluster site','a local site'),('this cluster site','this local site'),('cluster site','local site'),('The cluster covers','This site covers'),('the cluster covers','this site covers'),('built as a cluster','built for local service areas'),('One cluster site','One local site'),('cluster','service area'),('Cluster','Service area')]

def clean_text(s):
    for a,b in REPL: s=s.replace(a,b)
    return s

def fix_href(href,page):
    if not href: return href
    href=href.replace('water-extraction-structural-drying.html','water-extraction-and-structural-drying.html')
    if href.startswith(BASE+'/index.html'): href='/'+href[len(BASE+'/index.html'):]
    if href in ('index.html#contact','./index.html#contact','/#contact','#contact'): return '/contact.html' if page=='404.html' else 'contact.html'
    if href.startswith('index.html#'): return '/'+href[len('index.html'):]
    if href.startswith('./index.html#'): return '/'+href[len('./index.html'):]
    if href in ('index.html','./index.html','./'): return '/'
    if href.startswith('tel:'): return TEL
    return href

def schema_fix(obj):
    if isinstance(obj,dict):
        t=str(obj.get('@type',''))
        if any(x in t for x in ['LocalBusiness','HomeAndConstructionBusiness','ProfessionalService']):
            obj['telephone']='+1-760-907-0738'; obj['url']=BASE+'/'; obj['areaServed']=[{'@type':'City','name':a} for a in AREAS]
        for v in obj.values(): schema_fix(v)
    elif isinstance(obj,list):
        for v in obj: schema_fix(v)

pages={}; errors=[]
files=sorted(glob.glob('*.html'))
for page in files:
    raw=clean_text(open(page).read())
    soup=BeautifulSoup(raw,'html.parser')
    if not soup.head or not soup.body: errors.append(page+' no head body'); continue
    title=soup.title.get_text(' ',strip=True) if soup.title else 'Blythe Water Damage'
    h1=soup.find('h1'); h1text=h1.get_text(' ',strip=True) if h1 else title
    desc_tag=soup.find('meta',attrs={'name':'description'})
    desc=desc_tag.get('content','').strip() if desc_tag else f"{h1text}. Call {PHONE} for help in Blythe, Mesa Verde, Desert Center, Vidal, and Earp."
    if not desc_tag:
        desc_tag=soup.new_tag('meta',attrs={'name':'description','content':desc}); soup.head.append(desc_tag)
    canonical=BASE+'/' if page=='index.html' else BASE+'/'+page
    # head sweep
    for tag in list(soup.head.find_all(['meta','link'])):
        prop=tag.get('property',''); name=tag.get('name',''); rel=' '.join(tag.get('rel',[])) if tag.name=='link' else ''
        if prop.startswith('og:') or name.startswith('twitter:') or name=='theme-color' or rel in ('icon','shortcut icon','apple-touch-icon','manifest') or (rel=='preload' and tag.get('as')=='image'): tag.decompose()
    charset=soup.find('meta',attrs={'charset':True})
    if not charset: charset=soup.new_tag('meta',charset='utf-8'); soup.head.insert(0,charset)
    else: charset['charset']='utf-8'; charset.extract(); soup.head.insert(0,charset)
    if not soup.find('meta',attrs={'name':'viewport'}):
        vp=soup.new_tag('meta',attrs={'name':'viewport','content':'width=device-width, initial-scale=1'}); charset.insert_after(vp)
    can=soup.find('link',attrs={'rel':'canonical'})
    if not can: can=soup.new_tag('link',rel='canonical',href=canonical); soup.head.append(can)
    can['href']=canonical
    css=soup.find('link',attrs={'rel':'stylesheet'})
    if not css: css=soup.new_tag('link',rel='stylesheet',href='/style.css' if page=='404.html' else 'style.css'); soup.head.append(css)
    elif page=='404.html': css['href']='/style.css'
    prefix='/' if page=='404.html' else ''
    head_tags=[soup.new_tag('meta',attrs={'name':'theme-color','content':'#073d66'}),soup.new_tag('link',rel='icon',href=prefix+'favicon.svg',type='image/svg+xml'),soup.new_tag('link',rel='icon',href=prefix+'favicon.png',sizes='32x32',type='image/png'),soup.new_tag('link',rel='apple-touch-icon',href=prefix+'apple-touch-icon.png',sizes='180x180')]
    if page=='404.html': head_tags.append(soup.new_tag('meta',attrs={'name':'robots','content':'noindex, follow'}))
    og=[('og:type','website'),('og:site_name','Blythe Water Damage'),('og:locale','en_US'),('og:title',title),('og:description',desc),('og:url',canonical),('og:image',BASE+'/images/og-image.jpg'),('og:image:width','1200'),('og:image:height','630'),('og:image:alt','Blythe Water Damage call '+PHONE)]
    head_tags += [soup.new_tag('meta',property=k,content=v) for k,v in og]
    tw=[('twitter:card','summary_large_image'),('twitter:title',title),('twitter:description',desc),('twitter:image',BASE+'/images/og-image.jpg'),('twitter:image:alt','Blythe Water Damage call '+PHONE)]
    head_tags += [soup.new_tag('meta',attrs={'name':k,'content':v}) for k,v in tw]
    anchor=can
    for tag in head_tags: anchor.insert_after(tag); anchor=tag
    # links and schema
    for a in soup.find_all('a',href=True): a['href']=fix_href(a['href'],page)
    for sc in soup.find_all('script',attrs={'type':'application/ld+json'}):
        try:
            data=json.loads(clean_text(sc.get_text()).replace(BASE+'/index.html',BASE+'/').replace('"index.html"','"/"'))
            schema_fix(data); sc.string=json.dumps(data,ensure_ascii=False,separators=(',',':'))
        except Exception as e: print('SCHEMA WARN',page,e)
    # header
    header=soup.find('header')
    if not header:
        header=BeautifulSoup(HEADER.format(p=prefix),'html.parser').header; soup.body.insert(0,header)
    brand=header.select_one('.brand') or header.find('a')
    if brand:
        brand.name='a'; brand['href']='/'; brand['class']=['brand']
        if not brand.get_text(strip=True): brand.string='Blythe Water Damage'
    nav=header.select_one('.navlinks') or header.find('nav')
    if nav:
        if 'navlinks' not in nav.get('class',[]): nav['class']=nav.get('class',[])+['navlinks']
        contact_link=None
        for a in nav.find_all('a'):
            if a.get_text(' ',strip=True).lower()=='contact': contact_link=a; a['href']=prefix+'contact.html'
        if not contact_link:
            a=soup.new_tag('a',href=prefix+'contact.html'); a.string='Contact'; nav.append(a)
    tel_links=[a for a in header.find_all('a',href=True) if a['href'].startswith('tel:')]
    if tel_links:
        navcall=tel_links[0]
        for extra in tel_links[1:]: extra.decompose()
    else:
        navcall=soup.new_tag('a',href=TEL); header.append(navcall)
    navcall['href']=TEL; navcall['class']=['navcall']; navcall.string=CALL
    # hero call button and short disclosure
    hero=soup.select_one('.hero')
    if h1:
        container=hero or h1.parent
        for el in list(container.find_all(['p','div','span'])):
            txt=el.get_text(' ',strip=True)
            if txt.lower().startswith('call now shows'): el.decompose()
        for el in list(container.find_all('p')):
            txt=el.get_text(' ',strip=True).lower()
            if 'referral service' in txt and len(txt)>40: el.decompose()
        for a in list(container.find_all('a')):
            if 'ghostbtn' in a.get('class',[]): a.decompose()
        btn=None
        for a in list(container.find_all('a',href=True)):
            if a['href'].startswith('tel:'):
                inline=a.parent and a.parent.name=='p' and len(a.parent.get_text(' ',strip=True))>len(a.get_text(' ',strip=True))+25
                if inline: a['class']=list(dict.fromkeys(a.get('class',[])+['hero-phone'])); continue
                if btn is None: btn=a
                else: a.decompose()
        if btn is None: btn=soup.new_tag('a',href=TEL)
        btn.extract(); btn['href']=TEL; btn['class']=['callbtn','hero-call']; btn.string=CALL; h1.insert_after(btn)
        note=soup.new_tag('p'); note['class']=['callnote']
        note.append('Referral service. Calls may be recorded and shared with a local provider. Read the ')
        pa=soup.new_tag('a',href=prefix+'privacy-policy.html'); pa.string='privacy policy'; note.append(pa); note.append(' and ')
        ta=soup.new_tag('a',href=prefix+'terms-of-service.html'); ta.string='terms'; note.append(ta); note.append('.')
        btn.insert_after(note)
        for wrap in list(container.select('.herobtns')):
            if not wrap.get_text(' ',strip=True): wrap.decompose()
            else: wrap.unwrap()
        if hero:
            img=hero.find('img')
            if img: img.extract(); hero.append(img)
    # footer areas and bottom bar
    footer=soup.find('footer')
    if not footer:
        footer=BeautifulSoup(FOOTER.format(p=prefix),'html.parser').footer; soup.body.append(footer)
    areas=footer.select_one('.areas')
    if not areas: areas=soup.new_tag('p'); areas['class']=['areas']; footer.append(areas)
    areas.string=AREALINE
    if not footer.find('a',href='contact.html') and not footer.find('a',href='/contact.html'):
        p=soup.new_tag('p'); a=soup.new_tag('a',href=prefix+'contact.html'); a.string='Contact'; p.append(a); footer.append(p)
    for old in soup.select('.bottombar'): old.decompose()
    bar=soup.new_tag('div'); bar['class']=['bottombar']; ba=soup.new_tag('a',href=TEL); ba['class']=['callbtn']; ba.string=CALL; bar.append(ba); soup.body.append(bar)
    # images
    imgs=soup.find_all('img'); hero_img=None
    if hero and hero.find('img'): hero_img=hero.find('img')
    elif imgs and 'heroimg' in imgs[0].get('class',[]): hero_img=imgs[0]
    for img in imgs:
        src=img.get('src','')
        m=re.match(r'/?images/([a-z0-9-]+)(?:-\d+)?\.(?:jpg|webp)$',src)
        if m and m.group(1) in imginfo:
            stem=m.group(1); info=imginfo[stem]; variants=info['variants']
            chosen=variants.get(800) or variants[max(variants)]
            img['src']=(prefix+chosen) if page=='404.html' else chosen
            img['srcset']=', '.join(f"{prefix if page=='404.html' else ''}{variants[w]} {w}w" for w in sorted(variants))
            img['width']=str(info['w']); img['height']=str(info['h'])
            if not img.get('alt'): img['alt']=ALT.get(stem,stem.replace('-',' ').title()+' in Blythe California')
        img['decoding']='async'
        if img is hero_img:
            img['loading']='eager'; img['fetchpriority']='high'; img['sizes']='(max-width: 720px) 100vw, 560px'
            if 'heroimg' not in img.get('class',[]): img['class']=img.get('class',[])+['heroimg']
        else:
            img['loading']='lazy'; img.attrs.pop('fetchpriority',None); img['sizes']='(max-width: 720px) 100vw, 400px'
    if page=='index.html' and hero_img and hero_img.get('srcset'):
        pre=soup.new_tag('link',rel='preload',href=hero_img['src'],attrs={'as':'image','imagesrcset':hero_img['srcset'],'imagesizes':hero_img['sizes'],'fetchpriority':'high'}); soup.head.append(pre)
    out=str(soup)
    if not out.lower().startswith('<!doctype'): out='<!DOCTYPE html>\n'+out
    pages[page]=out
    # validation
    checks=[(canonical in out,'canonical'),('og:image' in out,'og'),('twitter:card' in out,'twitter'),('favicon.svg' in out,'favicon'),('theme-color' in out,'theme'),(CALL in out,'call digits'),('bottombar' in out,'bottombar'),(AREALINE in out,'areas'),('cluster' not in out.lower(),'cluster'),('nine service' not in out.lower(),'nine'),('href="index.html"' not in out,'index href'),('water-extraction-structural' not in out,'wrong extraction'),('call now shows' not in out.lower(),'microcopy')]
    for ok,label in checks:
        if not ok: errors.append(page+' '+label)
    for a in soup.find_all('a',href=True):
        href=a['href'].split('#')[0].split('?')[0]
        if href.endswith('.html'):
            target=href.lstrip('/')
            if target not in files: errors.append(page+' broken '+href)
print('PAGES',len(pages),'ERRORS',errors)
if errors: raise SystemExit('validation failed')
for page,out in pages.items(): open(page,'w').write(out)

css=open('style.css').read()
marker='/* Call first mobile and contrast fixes */'
if marker not in css:
    css+='''\n/* Call first mobile and contrast fixes */
.hero a:not(.callbtn){color:#fff;font-weight:800;text-decoration:underline;text-underline-offset:3px}
.hero .callbtn{min-height:56px;display:inline-flex;align-items:center;justify-content:center}
.hero .callnote{font-size:.95rem;line-height:1.45;margin:.65rem 0 1rem;max-width:42rem}
.bottombar{display:none}
a:focus-visible{outline:3px solid #ffd166;outline-offset:3px}
img{max-width:100%;height:auto}
@media(max-width:720px){body{padding-bottom:calc(76px + env(safe-area-inset-bottom))}.topbar{position:sticky;top:0;z-index:50;padding:10px 14px;gap:10px}.brand{font-size:17px;line-height:1.15}.navlinks{display:none!important}.navcall{display:inline-flex!important;align-items:center;min-height:44px;padding:9px 11px;font-size:15px;white-space:nowrap}.hero{padding:28px 18px 34px}.hero h1{font-size:34px;line-height:1.08}.hero .callbtn{width:100%;min-height:56px;font-size:19px;margin:14px 0 8px;box-sizing:border-box}.hero .callnote{margin:0 0 16px}.heroimg{margin-top:18px}.bottombar{display:block;position:fixed;left:0;right:0;bottom:0;z-index:60;padding:8px 12px calc(8px + env(safe-area-inset-bottom));background:#06283f;box-shadow:0 -4px 18px rgba(0,0,0,.28)}.bottombar .callbtn{width:100%;min-height:56px;display:flex;align-items:center;justify-content:center;font-size:19px;box-sizing:border-box}}
'''
    open('style.css','w').write(css)

# sitemap and llms from existing order plus contact
old=open('sitemap.xml').read(); urls=[]
for loc in re.findall(r'<loc>([^<]+)</loc>',old):
    u=loc.replace(BASE,'').replace('/index.html','/')
    if u not in urls and 'privacy' not in u and 'terms' not in u: urls.append(u)
if '/' not in urls: urls.insert(0,'/')
if '/contact.html' not in urls: urls.insert(1,'/contact.html')
for f in files:
    if f in ('404.html','privacy-policy.html','terms-of-service.html','index.html'): continue
    u='/'+f
    if u not in urls: urls.append(u)
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{u}</loc><lastmod>{DATE}</lastmod></url>\n' for u in urls)+'</urlset>\n')
print('SITEMAP',len(urls),urls)

def title_of(page):
    s=BeautifulSoup(pages[page],'html.parser'); return s.title.get_text(' ',strip=True) if s.title else page
cats=[('Main pages',['index.html','contact.html','service-areas.html','blogs.html']),('Emergency and core services',['emergency-water-damage-restoration.html','flood-damage-restoration.html','sewage-cleanup.html','water-extraction-and-structural-drying.html','burst-pipe-cleanup.html','slab-leak-water-damage-repair.html','storm-damage-restoration.html','storm-damage-roof-leak-repair.html']),('Appliance and fixture leaks',['appliance-leak-cleanup.html','dishwasher-leak-cleanup.html','refrigerator-water-line-leak-cleanup.html','washing-machine-overflow-cleanup.html','toilet-overflow-cleanup.html','water-heater-leak-cleanup.html','ac-condensate-leak-cleanup.html','swamp-cooler-leak-cleanup.html','ro-water-softener-flood-cleanup.html']),('Homes and drying',['wet-carpet-drying.html','mobile-home-water-damage-cleanup.html','rv-water-damage-drying.html']),('Service areas',['mesa-verde-ca.html','desert-center-ca.html','vidal-ca.html','earp-ca.html']),('Guides',['burst-pipe-first-steps-before-help-arrives.html','how-long-water-damage-drying-takes-desert-home.html','what-to-do-first-water-damage-blythe.html'])]
seen=[]; lines=['# Blythe Water Damage','',f'> Water damage referral service for Blythe, Mesa Verde, Desert Center, Vidal, and Earp. Call {PHONE}. Calls may be recorded and shared with a local provider.','']
for name,items in cats:
    lines.append('## '+name)
    for f in items:
        if f in pages and f not in seen:
            seen.append(f); lines.append(f"- [{title_of(f)}]({BASE+'/' if f=='index.html' else BASE+'/'+f})")
    lines.append('')
rest=[u[1:] for u in urls if u!='/' and u[1:] not in seen]
if rest:
    lines.append('## More pages')
    for f in rest: lines.append(f'- [{title_of(f)}]({BASE}/{f})')
open('llms.txt','w').write('\n'.join(lines)+'\n')
print('LLMS pages',len(seen)+len(rest))
robots=open('robots.txt').read() if os.path.exists('robots.txt') else 'User-agent: *\nAllow: /\n'
robots=re.sub(r'Sitemap:.*',f'Sitemap: {BASE}/sitemap.xml',robots)
if 'Sitemap:' not in robots: robots+=f'\nSitemap: {BASE}/sitemap.xml\n'
open('robots.txt','w').write(robots)
for p in ['.github/workflows/site-fix.yml']:
    if os.path.exists(p): os.remove(p)
print('DONE phase1')
os.remove(__file__)

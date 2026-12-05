# -*- coding: utf-8 -*-
import json,os,sys,html
from urllib.parse import quote
sys.path.insert(0,os.path.dirname(__file__))
from data import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
esc=lambda s:html.escape(s,quote=True)
P=""  # path prefix ("/" for 404)
def wa(msg="Hello Perfect Digital Services, I would like to discuss a project."): return "https://wa.me/%s?text=%s"%(WA,quote(msg))
WAI='<svg viewBox="0 0 32 32" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11 19.8L3 29l6.4-2A13 13 0 1 0 16 3zm0 2.4a10.6 10.6 0 1 1-5.4 19.7l-.4-.2-3.8 1.2 1.2-3.7-.3-.4A10.6 10.6 0 0 1 16 5.4zm-4 5.3c-.3 0-.8.1-1.2.6-.4.5-1.500 1.500-1.500 3.600s1.600 4.200 1.800 4.500c.2.300 3.100 4.900 7.600 6.600 3.800 1.500 4.500 1.200 5.300 1.100.8-.1 2.600-1.100 3-2.100.4-1 .4-1.900.3-2.100-.1-.2-.4-.3-.8-.5l-2.700-1.300c-.4-.1-.6-.2-.9.200l-1.200 1.500c-.2.300-.4.300-.8.100-.4-.2-1.700-.6-3.200-2-1.200-1.100-2-2.400-2.200-2.800-.2-.4 0-.6.200-.8l.6-.7.400-.6c.1-.2.100-.5 0-.7l-1.200-2.900c-.3-.7-.6-.6-.9-.6z"/></svg>'
ICONS={"globe":'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
"phone":'<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
"code":'<path d="M8 8l-5 4 5 4M16 8l5 4-5 4M14 5l-4 14"/>',
"search":'<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/>',
"chart":'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
"spark":'<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.500 2.500M15.500 15.500L18 18M18 6l-2.500 2.500M8.500 15.500L6 18"/>',
"pen":'<path d="M4 20l1-4L16 5l3 3L8 19zM14 7l3 3"/>',
"star":'<path d="M12 3l2.800 5.700 6.200.9-4.500 4.400 1.100 6.200L12 17.200 6.400 20.200l1.100-6.200L3 9.600l6.200-.9z"/>',
"doc":'<path d="M6 2.500h8l4 4V21.500H6zM14 2.500v4h4M9 12h6M9 16h6"/>'}
def ic(k): return '<span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></span>'%ICONS[k]
def L(p): return P+p
NAV=[("services.html","Services"),("portfolio.html","Portfolio"),("process.html","Process"),("pricing.html","Pricing"),("about.html","About"),("faq.html","FAQs"),("contact.html","Contact")]
def head(title,desc,path,schemas,og_type="website"):
    url=SITE+"/"+path if path!="index.html" else SITE+"/"
    full=title+" | Perfect Digital Services" if path!="index.html" else title
    js="".join('<script type="application/ld+json">%s</script>'%json.dumps(s,ensure_ascii=False) for s in schemas)
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s">'
    '<meta name="robots" content="%s"><meta name="theme-color" content="#050a1b">'
    '<meta property="og:type" content="%s"><meta property="og:site_name" content="Perfect Digital Services"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s/assets/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Perfect Digital Services logo: Your Trusted Partner for Digital Growth.">'
    '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s"><meta name="twitter:image" content="%s/assets/og.png">'
    '<link rel="icon" href="%sfavicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="%sassets/favicon-32.png"><link rel="icon" type="image/png" sizes="16x16" href="%sassets/favicon-16.png"><link rel="apple-touch-icon" href="%sassets/apple-touch-icon.png">'
    '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Sora:wght@600;700&display=swap" rel="stylesheet">'
    '<link rel="stylesheet" href="%sassets/style.css">%s</head><body class="nojs-b"><script>document.documentElement.className="nojs";</script>')%(
    esc(full),esc(desc),url,"noindex" if path=="404.html" else "index,follow,max-image-preview:large",og_type,esc(full),esc(desc),url,SITE,esc(full),esc(desc),SITE,P,P,P,P,P,js)
def header(active):
    n="".join('<a href="%s"%s>%s</a>'%(L(h),' aria-current="page"' if h==active else "",t) for h,t in NAV)
    return ('<a class="skip" href="#main">Skip to content</a><header><div class="w"><a class="logo" href="%s" aria-label="Perfect Digital Services home"><img src="%sassets/pds-logo-sm.png" width="640" height="184" alt="Perfect Digital Services (PDS) logo"></a>'
    '<button id="mb" type="button" aria-controls="nav" aria-expanded="false">Menu</button><nav id="nav" aria-label="Main">%s<a class="btn" href="%s" target="_blank" rel="noopener">%s WhatsApp</a></nav></div></header><main id="main">')%(L("index.html") if P=="" else "/",P,n,wa(),WAI)
def footer():
    sv="".join('<li><a href="%s">%s</a></li>'%(L(s["slug"]+".html"),esc(s["name"])) for s in SERVICES[:5])
    return ('</main><footer><div class="w g"><div><a class="logo" href="%s"><img src="%sassets/pds-logo-sm.png" width="640" height="184" alt="Perfect Digital Services logo" loading="lazy"></a><p>A worldwide online digital agency. Order from anywhere, and receive everything digitally.</p><p class="row" style="margin-top:16px"><a class="btn wa" href="%s" target="_blank" rel="noopener">%s Chat on WhatsApp</a></p></div>'
    '<div><h4>Services</h4><ul>%s<li><a href="%s">All services</a></li></ul></div>'
    '<div><h4>Company</h4><ul><li><a href="%s">About us</a></li><li><a href="%s">Our process</a></li><li><a href="%s">Portfolio</a></li><li><a href="%s">FAQs</a></li><li><a href="%s">Contact us</a></li></ul></div>'
    '<div><h4>Get started</h4><ul><li><a href="%s">Request a quote</a></li><li><a href="%s">Pricing</a></li><li><a href="%s">Privacy Policy</a></li><li><a href="%s">Terms &amp; Conditions</a></li></ul></div></div>'
    '<div class="w copy"><span>© <span id="yr">2026</span> Perfect Digital Services (PDS). All rights reserved.</span><span>%s</span></div></footer>'
    '<a class="fw" href="%s" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">%s</a><script src="%sassets/main.js" defer></script></body></html>')%(
    L("index.html") if P=="" else "/",P,wa(),WAI,sv,L("services.html"),L("about.html"),L("process.html"),L("portfolio.html"),L("faq.html"),L("contact.html"),L("pricing.html")+"#quote",L("pricing.html"),L("privacy.html"),L("terms.html"),TAG,wa(),WAI.replace('width="22" height="22"','width="28" height="28"'),P)
def crumbs(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+"/"+u if u else SITE+"/"} for i,(n,u) in enumerate(items)]}
def bc_html(items):
    out=[]
    for i,(n,u) in enumerate(items):
        out.append('<a href="%s">%s</a>'%(L(u) if u else L("index.html"),esc(n)) if i<len(items)-1 else '<span style="margin:0;opacity:1" aria-current="page">%s</span>'%esc(n))
    return '<nav class="bc" aria-label="Breadcrumb">%s</nav>'%'<span aria-hidden="true">/</span>'.join(out)
VIS={"website-development":"Concept mockup of a business website on a laptop and a smartphone, with a floating notification card and a coffee mug on a desk","app-development":"Concept mockup of three smartphone screens: a mobile app home screen, a social media post and a customer review screen","custom-software":"Concept mockup of a custom software dashboard on a laptop, with a sidebar, summary cards, a bar chart and a line chart, plus floating chart widgets","seo-aeo-geo":"Concept mockup of a search results page on a laptop, with an AI-generated answer box, a highlighted top result and a rising analytics chart","digital-marketing":"Concept mockup of a marketing funnel, campaign performance charts and social post cards on a laptop, with a social post on a smartphone","ai-automation":"Concept illustration of an automated workflow on a laptop: a trigger step feeds an AI step that starts three follow-up actions","graphic-design-branding":"Concept mockup of a design tool on a laptop showing a logo artboard, colour palette and typography sample, with a business card and a brand card floating beside it","business-documents":"Concept mockup of a business proposal document with a chart on a laptop, beside a small spreadsheet grid and a document card","online-reputation-management":"Concept mockup of a review management dashboard on a laptop and a phone, with star ratings, drafted replies, a review flagged for policy check and a shield badge"}
CAP="Concept mockup with sample content. Not a client project."
def vis(name,alt,cap=CAP,eager=False):
    return '<figure class="vis"><img src="%sassets/img/%s.svg" width="800" height="520" alt="%s"%s><figcaption>%s</figcaption></figure>'%(P,name,esc(alt),' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"',esc(cap))
def phead(items,h1,lead,extra="",visual=None):
    if visual:
        return '<section class="ph"><div class="w ph2"><div>%s<h1>%s</h1><p class="lead">%s</p>%s</div>%s</div></section>'%(bc_html(items),esc(h1),esc(lead),extra,visual)
    return '<section class="ph"><div class="w">%s<h1>%s</h1><p class="lead">%s</p>%s</div></section>'%(bc_html(items),esc(h1),esc(lead),extra)
def faqld(fs): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in fs]}
def faqhtml(fs): return "".join('<details><summary>%s</summary><p>%s</p></details>'%(esc(q),esc(a)) for q,a in fs)
def cta(h="Ready to start your project?",p="Tell us what you need. We reply on WhatsApp with the next steps.",svc=None):
    q=L("pricing.html")+("?service=%s"%svc if svc else "")+"#quote"
    return '<section><div class="w"><div class="cta rv"><h2>%s</h2><p class="lead">%s</p><div class="row"><a class="btn" href="%s">Request a Free Quote</a><a class="btn wa" href="%s" target="_blank" rel="noopener">%s Chat on WhatsApp</a></div></div></div></section>'%(esc(h),esc(p),q,wa(),WAI)
def steps(d3=None,d4=None):
    s=list(STEPS)
    if d3: s[2]=(s[2][0],d3)
    if d4: s[3]=(s[3][0],d4)
    return '<ol class="steps">%s</ol>'%"".join('<li class="rv"><h3>%s</h3><p>%s</p></li>'%(esc(a),esc(b)) for a,b in s)
def form():
    opts="".join('<option data-slug="%s">%s</option>'%(s["slug"],esc(s["name"])) for s in SERVICES)+'<option data-slug="other">Other / Not sure yet</option>'
    def fl(i,l,t="text",req=False,full=False,ac=""):
        return '<div class="fl%s"><label for="%s">%s%s</label><input id="%s" name="%s" type="%s"%s%s aria-describedby="e-%s"><span class="er" id="e-%s"></span></div>'%(" full" if full else "",i,l,"" if req else ' <small>(optional)</small>',i,i,t," required" if req else "",' autocomplete="%s"'%ac if ac else "",i,i)
    return ('<form class="f" id="enq" novalidate aria-label="Project enquiry form">'
    +fl("name","Full name","text",True,False,"name")+fl("country","Country","text",True,False,"country-name")
    +fl("business","Business name","text",False,False,"organization")+fl("email","Email address (kept private, never shown publicly)","email",True,False,"email")
    +'<div class="fl"><label for="service">Required service</label><select id="service" name="service" required aria-describedby="e-service"><option value="">Choose a service</option>%s</select><span class="er" id="e-service"></span></div>'%opts
    +'<div class="fl"><label for="budget">Estimated budget <small>(optional)</small></label><div class="bud"><input id="budget" name="budget" type="text" inputmode="decimal" placeholder="e.g. 1500"><select id="currency" name="currency" aria-label="Budget currency"><option>USD</option><option>GBP</option><option>EUR</option><option>PKR</option></select></div></div>'
    +'<div class="fl full"><label for="message">Project description</label><textarea id="message" name="message" required aria-describedby="e-message" placeholder="What do you need, who is it for, and what should it achieve?"></textarea><span class="er" id="e-message"></span></div>'
    +'<div class="fl"><label for="date">Expected completion date <small>(optional)</small></label><input id="date" name="date" type="date"></div>'
    +'<div class="fl"><label for="extra">Additional requirements <small>(optional)</small></label><input id="extra" name="extra" type="text" placeholder="Links, features, preferences"></div>'
    +'<div class="fl full"><label for="files">Attach files <small>(optional)</small></label><input id="files" name="files" type="file" multiple accept=".pdf,.doc,.docx,.xls,.xlsx,.ppt,.pptx,.txt,.csv,.zip,.png,.jpg,.jpeg,.webp,.svg" aria-describedby="e-files h-files"><span class="er" id="e-files"></span><span id="h-files" style="font-size:.82rem;color:var(--mu)">Briefs, logos, screenshots or documents (up to 10 files, 20 MB in total). Files are never uploaded to this website. On phones that support sharing, they are sent straight to WhatsApp. Otherwise you attach them yourself in the chat.</span></div>'
    +'<div class="fl full"><div class="row" style="margin-top:0"><button class="btn wa" type="submit">%s Send via WhatsApp</button><button class="btn o" type="button" id="sendmail">Send by email</button></div><p style="font-size:.85rem;margin-top:10px">Choose how you would like to send your enquiry: by WhatsApp or by email. Either way, your details are filled in for you and you send the message yourself. We do not store form data on this website.</p></div><div id="fo" role="status" aria-live="polite"></div></form>')%WAI
def thumb(i,label):
    cols=[("#2fd0ff","#2b8cff"),("#9b5cff","#2b8cff"),("#2b8cff","#2fd0ff"),("#9b5cff","#ff6ec7"),("#2fd0ff","#9b5cff"),("#2b8cff","#9b5cff")][i%6]
    shapes=['<rect x="40" y="38" width="240" height="18" rx="9" fill="#fff" opacity=".85"/><rect x="40" y="76" width="150" height="76" rx="10" fill="#fff" opacity=".18"/><rect x="204" y="76" width="76" height="76" rx="10" fill="#fff" opacity=".3"/>',
    '<rect x="112" y="22" width="96" height="156" rx="16" fill="#071030" stroke="#fff" opacity=".9"/><rect x="124" y="46" width="72" height="30" rx="8" fill="#fff" opacity=".3"/><rect x="124" y="86" width="72" height="14" rx="7" fill="#fff" opacity=".5"/><rect x="124" y="108" width="50" height="14" rx="7" fill="#fff" opacity=".3"/>',
    '<rect x="40" y="110" width="30" height="50" rx="6" fill="#fff" opacity=".6"/><rect x="84" y="80" width="30" height="80" rx="6" fill="#fff" opacity=".8"/><rect x="128" y="96" width="30" height="64" rx="6" fill="#fff" opacity=".5"/><rect x="172" y="52" width="30" height="108" rx="6" fill="#fff" opacity=".9"/><rect x="216" y="70" width="64" height="90" rx="6" fill="#fff" opacity=".3"/>',
    '<circle cx="110" cy="100" r="44" fill="#fff" opacity=".85"/><circle cx="150" cy="100" r="44" fill="#fff" opacity=".35"/><rect x="190" y="70" width="90" height="12" rx="6" fill="#fff" opacity=".7"/><rect x="190" y="94" width="64" height="12" rx="6" fill="#fff" opacity=".4"/>',
    '<circle cx="60" cy="100" r="16" fill="#fff"/><circle cx="160" cy="55" r="16" fill="#fff" opacity=".8"/><circle cx="160" cy="145" r="16" fill="#fff" opacity=".8"/><circle cx="260" cy="100" r="16" fill="#fff"/><path d="M76 96L146 58M76 104L146 142M176 58L246 96M176 142L246 104" stroke="#fff" stroke-width="3" opacity=".6"/>',
    '<rect x="50" y="40" width="220" height="14" rx="7" fill="#fff" opacity=".85"/><rect x="50" y="68" width="170" height="10" rx="5" fill="#fff" opacity=".5"/><rect x="50" y="90" width="200" height="10" rx="5" fill="#fff" opacity=".5"/><rect x="50" y="122" width="100" height="36" rx="10" fill="#fff" opacity=".3"/><rect x="164" y="122" width="100" height="36" rx="10" fill="#fff" opacity=".3"/>'][i%6]
    return '<svg class="th" viewBox="0 0 320 200" role="img" aria-label="Demonstration concept illustration: %s"><defs><linearGradient id="t%d" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs><rect width="320" height="200" fill="url(#t%d)"/>%s</svg>'%(esc(label),i,cols[0],cols[1],i,shapes)
def democard(i,d):
    return '<article class="card rv"><span class="th-w">%s</span><div class="bd"><span class="badge">Demonstration concept, not client work</span><h3>%s</h3><p>%s</p><div class="tags"><span>%s</span><span>%s</span></div></div></article>'%(thumb(i,d[0]),esc(d[0]),esc(d[3]),esc(d[1]),esc(d[2]))
GLOBE='''<div class="globe"><svg viewBox="0 0 500 500" role="img" aria-label="A globe with connected points, representing worldwide online delivery"><defs><radialGradient id="gg" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#1d44a8"/><stop offset=".6" stop-color="#0a1540"/><stop offset="1" stop-color="#050a1b"/></radialGradient><linearGradient id="ga" x1="0" x2="1"><stop offset="0" stop-color="#2fd0ff"/><stop offset="1" stop-color="#9b5cff"/></linearGradient></defs>
<g class="spin"><circle cx="250" cy="250" r="232" fill="none" stroke="#5b8cff" stroke-opacity=".35" stroke-dasharray="3 9"/></g>
<g class="spin2"><ellipse cx="250" cy="250" rx="240" ry="78" transform="rotate(-24 250 250)" fill="none" stroke="url(#ga)" stroke-opacity=".7"/></g>
<circle cx="250" cy="250" r="190" fill="url(#gg)" stroke="#5b8cff" stroke-opacity=".5"/>
<g fill="none" stroke="#7aa6ff" stroke-opacity=".25"><ellipse cx="250" cy="250" rx="190" ry="34"/><ellipse cx="250" cy="170" rx="172" ry="31"/><ellipse cx="250" cy="330" rx="172" ry="31"/><ellipse cx="250" cy="110" rx="128" ry="23"/><ellipse cx="250" cy="390" rx="128" ry="23"/><ellipse cx="250" cy="250" rx="50" ry="190"/><ellipse cx="250" cy="250" rx="110" ry="190"/><ellipse cx="250" cy="250" rx="165" ry="190"/><path d="M250 60v380"/></g>
<g fill="none" stroke="url(#ga)" stroke-width="2" stroke-linecap="round"><path class="arc" d="M150 170Q250 90 330 150"/><path class="arc" d="M330 150Q430 200 380 290"/><path class="arc" d="M380 290Q300 350 210 330"/><path class="arc" d="M210 330Q120 260 150 170"/><path class="arc" d="M150 170Q230 230 290 230"/><path class="arc" d="M290 230Q360 190 380 290"/></g>
<g fill="#2fd0ff"><circle class="node" cx="150" cy="170" r="6"/><circle class="node" cx="330" cy="150" r="6" style="animation-delay:.5s"/><circle class="node" cx="380" cy="290" r="6" style="animation-delay:1s"/><circle class="node" cx="210" cy="330" r="6" style="animation-delay:1.5s"/><circle class="node" cx="290" cy="230" r="6" style="animation-delay:2s"/></g></svg>
<span class="tag" style="left:0;top:22%"><i></i>Websites</span><span class="tag" style="right:2%;top:12%"><i></i>Apps &amp; software</span><span class="tag" style="right:-2%;bottom:24%"><i></i>AI search</span><span class="tag" style="left:6%;bottom:14%"><i></i>Automation</span></div>'''
def write(path,content):
    with open(os.path.join(ROOT,path),"w",encoding="utf-8") as f: f.write(content)
ORG={"@context":"https://schema.org","@type":"Organization","@id":SITE+"/#org","name":"Perfect Digital Services","alternateName":"PDS","url":SITE+"/","logo":SITE+"/assets/pds-logo.png","slogan":TAG,"description":"Perfect Digital Services is a worldwide online digital agency offering website, app and software development, SEO and AI search optimization, digital marketing, AI automation, design and business support.","areaServed":"Worldwide","contactPoint":{"@type":"ContactPoint","contactType":"customer service","url":wa(),"availableLanguage":"English"}}
SITEJ={"@context":"https://schema.org","@type":"WebSite","name":"Perfect Digital Services","url":SITE+"/","publisher":{"@id":SITE+"/#org"}}
PAGES=[]
def page(path,title,desc,body,active=None,schemas=None,crumb=None,og="website"):
    sch=[]+(schemas or [])
    if crumb: sch.append(crumbs(crumb))
    write(path,head(title,desc,path,sch,og)+header(active or path)+body+footer())
    if path!="404.html": PAGES.append(path)
def svc_grid(big=True):
    out=[]
    for i,s in enumerate(SERVICES):
        cls="card big rv" if big and s["slug"] in("website-development","seo-aeo-geo","online-reputation-management") else "card rv"
        out.append('<a class="%s" href="%s">%s<h3>%s</h3><p>%s</p><span class="more">Learn more</span></a>'%(cls,L(s["slug"]+".html"),ic(s["icon"]),esc(s["name"]),esc(s["short"])))
    return '<div class="grid">%s</div>'%"".join(out)

def build():
    global P
    P=""
    # HOME
    why=[("Worldwide and fully online","Order from any country and time zone. Briefing, review and delivery all happen digitally."),("One team, many skills","Web, apps, software, search, marketing, AI and design under one roof, so nothing gets lost between suppliers."),("Written scope and quote","You know what is included, how long it takes and what it costs before work starts."),("Built for search and AI","Every site is structured for Google and for AI answer engines."),("WhatsApp-first communication","Talk to the people doing the work, on the app you already use."),("Plain-language advice","We explain options clearly and tell you when something is not worth doing.")]
    trust=[("Clear terms in writing","Scope, timeline and price are written down and agreed before work begins."),("Progress you can see","Preview links and regular updates, so you are never guessing where your project stands."),("Honest about results","We do not promise rankings or sales we cannot control. We commit to the work in your scope.")]
    body=('<section class="hero"><div class="w"><div><span class="chip">Worldwide online digital agency</span><h1>Digital Solutions <span class="gt">Without Boundaries.</span></h1>'
    '<p class="lead">Perfect Digital Services designs and builds websites, apps, software and AI automation, and helps your business get found on Google and AI search. Order from anywhere. We deliver everything online.</p>'
    '<div class="row"><a class="btn" href="%s#quote">Get a Free Quote</a><a class="btn o" href="%s">Explore Our Services</a></div></div>%s</div></section>'
    '<section class="strip" aria-label="How we work"><div class="w"><ul><li>100%% online<small>No office visits needed</small></li><li>Any country<small>Clients worldwide</small></li><li>Written quotes<small>Before work starts</small></li><li>WhatsApp support<small>Direct and fast</small></li></ul></div></section>'
    '<section class="alt"><div class="w two"><div class="rv"><h2>A digital workspace without borders</h2><p class="lead" style="margin:14px 0 24px">Your project moves forward online, on whichever device suits you.</p><ul class="list"><li>Share briefs, files and questions on WhatsApp</li><li>Review previews on your phone, tablet or laptop</li><li>Approve each stage and launch from anywhere</li></ul></div><figure class="vis rv"><img src="assets/img/home-workspace.svg" width="800" height="520" alt="Concept mockup of a digital workspace: a website on a laptop, an app on a smartphone and a floating chart card, on a desk with a mug and a plant" loading="lazy" decoding="async"><figcaption>Concept mockup with sample content. Not a client project.</figcaption></figure></div></section>'
    '<section><div class="w"><div class="sh rv"><h2>Nine services, one agency</h2><p>Choose one service or combine them into a complete digital setup.</p></div>%s</div></section>'
    '<section class="alt"><div class="w two"><div class="stick rv"><h2>Why choose PDS</h2><p class="lead" style="margin-top:14px">Clear communication, defined scopes and work built to perform, not just to look good.</p><div class="row"><a class="btn o" href="%s">About PDS</a></div></div><div class="why">%s</div></div></section>'
    '<section><div class="w"><div class="sh rv"><h2>How every project works</h2><p>The same five clear stages, whatever the service.</p></div>%s</div></section>'
    '<section class="alt"><div class="w"><div class="sh rv"><h2>Portfolio preview</h2><p>We will showcase real client work here as projects are completed and approved for sharing. Until then, these clearly labelled concepts show the kind of work we do.</p></div><div class="pf">%s</div><div class="row"><a class="btn o" href="%s">View portfolio</a></div></div></section>'
    '<section><div class="w"><div class="sh rv"><h2>How we earn your trust</h2><p>New clients deserve certainty. These are the commitments we work by.</p></div><div class="tr">%s</div></div></section>'
    '<section class="alt"><div class="w two"><div class="rv"><h2>Common questions</h2><p class="lead" style="margin-top:14px">Quick answers about working with us online.</p><div class="row"><a class="btn o" href="%s">All FAQs</a></div></div><div>%s</div></div></section>%s')%(
    L("pricing.html"),L("services.html"),GLOBE,svc_grid(),L("about.html"),"".join('<div class="card rv"><h3>%s</h3><p>%s</p></div>'%(esc(a),esc(b)) for a,b in why),steps(),
    "".join(democard(i,DEMOS[i]) for i in (0,2,3)),L("portfolio.html"),"".join('<div class="card rv"><h3 style="margin-top:0">%s</h3><p>%s</p></div>'%(esc(a),esc(b)) for a,b in trust),L("faq.html"),faqhtml(GFAQ[:5]),
    cta("Ready to take your business further online?","Send us your idea or your problem. We will reply with the next steps."))
    page("index.html","Perfect Digital Services (PDS): Worldwide Digital Agency","Perfect Digital Services is a worldwide online digital agency for website, app and software development, SEO and AI search optimization, marketing, AI automation and design.",body,"index.html",[ORG,SITEJ],None)
    # SERVICES INDEX
    bc=[("Home",""),("Services","services.html")]
    body=phead(bc,"Digital services for businesses everywhere","Nine services delivered fully online. Pick what you need today and add more as your business grows.")+'<section><div class="w">%s</div></section>'%svc_grid(False)+'<section class="alt"><div class="w two"><div class="rv"><h2>Not sure what you need?</h2><p class="lead" style="margin-top:14px">Describe your goal and we will recommend where to start.</p></div><div class="rv"><div class="row" style="margin-top:0"><a class="btn" href="%s#quote">Request a Free Quote</a><a class="btn wa" href="%s" target="_blank" rel="noopener">%s Ask on WhatsApp</a></div></div></div></section>'%(L("pricing.html"),wa(),WAI)
    page("services.html","All Digital Services","Explore every Perfect Digital Services offering: websites, apps, custom software, SEO and AI search, marketing, AI automation, design and business support.",body,"services.html",[],[("Home",""),("Services","services.html")])
    # SERVICE PAGES
    for s in SERVICES:
        u=s["slug"]+".html"; bcs=[("Home",""),("Services","services.html"),(s["name"],u)]
        sch=[{"@context":"https://schema.org","@type":"Service","name":s["name"],"serviceType":s["name"],"description":s["intro"],"url":SITE+"/"+u,"provider":{"@id":SITE+"/#org"},"areaServed":"Worldwide","availableChannel":{"@type":"ServiceChannel","serviceUrl":SITE+"/pricing.html"}},faqld(s["faqs"])]
        li=lambda xs,c="list":'<ul class="%s">%s</ul>'%(c,"".join('<li>%s</li>'%esc(x) for x in xs))
        body=(phead(bcs,s["h1"],s["intro"],'<div class="row"><a class="btn" href="%s?service=%s#quote">Request a Quote</a><a class="btn wa" href="%s" target="_blank" rel="noopener">%s Chat on WhatsApp</a></div>'%(L("pricing.html"),s["slug"],wa("Hello Perfect Digital Services, I am interested in %s."%s["name"]),WAI),vis("svc-"+s["slug"],VIS[s["slug"]],eager=True))
        +'<section><div class="w cols"><div class="rv"><h2>Problems we solve</h2><div style="height:22px"></div>%s</div><div class="rv"><h2>What is included</h2><div style="height:22px"></div>%s</div></div></section>'%(li(s["problems"],"list x"),li(s["inc"]))
        +("" if not s.get("extra") else '<section class="alt"><div class="w two"><div class="rv"><h2>%s</h2><p class="lead" style="margin-top:14px">Transparent, policy-compliant and honest about what we can and cannot do.</p></div><div class="rv"><ul class="list">%s</ul></div></div></section>'%(esc(s["extra"][0]),"".join('<li>%s</li>'%esc(x) for x in s["extra"][1])))
        +'<section%s><div class="w"><div class="sh rv"><h2>Benefits</h2></div><div class="grid">%s</div></div></section>'%("" if s.get("extra") else ' class="alt"',"".join('<div class="card rv"><h3 style="margin-top:0">%s</h3></div>'%esc(b) for b in s["ben"]))
        +'<section><div class="w"><div class="sh rv"><h2>Our working process</h2></div>%s</div></section>'%steps(s["d3"],s["d4"])
        +'<section class="alt"><div class="w two"><div class="rv"><h2>Frequently asked questions</h2></div><div>%s</div></div></section>'%faqhtml(s["faqs"])
        +cta("Request a quote for %s"%s["name"],"Tell us about your project. You will get a written scope and price before any work starts.",s["slug"]))
        page(u,s["name"],s["meta"],body,"services.html",sch,bcs,)
    # ABOUT
    bcs=[("Home",""),("About Us","about.html")]
    pr=[("Clarity first","We explain options in plain language and put scope, timeline and price in writing."),("Built to be found","Everything we build is structured for search engines and AI assistants."),("Useful over flashy","Design and technology choices serve your goals, not our portfolio."),("Honest advice","If something is not worth doing, we say so.")]
    body=(phead(bcs,"A digital agency without borders","Perfect Digital Services (PDS) is a fully online agency. We help businesses, startups, entrepreneurs and individuals around the world build and grow their digital presence.","",vis("about-remote","Generic illustration of an online video meeting on a laptop with six abstract participants, connected by a dotted line between three points around the world. It does not show the PDS team.","Generic illustration of online collaboration. It does not show our team.",True))
    +'<section><div class="w two"><div class="rv stick"><h2>Who we are</h2></div><div class="rv prose" style="max-width:none"><p>PDS brings web development, software, search optimization, marketing, AI automation, design and business support together in one agency. Clients can be anywhere, because the whole process is online: briefing, design reviews, delivery and support.</p><p style="margin-top:14px">Our tagline sums up how we want to work: <strong style="color:#fff">%s</strong> We would rather build a long-term working relationship than a one-off transaction.</p></div></div></section>'%esc(TAG)
    +'<section class="alt"><div class="w"><div class="sh rv"><h2>How we work</h2></div><div class="grid">%s</div></div></section>'%"".join('<div class="card rv"><h3 style="margin-top:0">%s</h3><p>%s</p></div>'%(esc(a),esc(b)) for a,b in pr)
    +'<section><div class="w two"><div class="rv"><h2>Working with international clients</h2></div><div class="rv"><ul class="list"><li>Online communication that suits your time zone</li><li>Budgets stated in USD, GBP, EUR or PKR</li><li>Previews and files shared digitally</li><li>Written scope, so everyone knows what is agreed</li></ul></div></div></section>'+cta())
    page("about.html","About Us","Perfect Digital Services is a worldwide online digital agency. Learn how we work with clients across countries and time zones.",body,"about.html",[],bcs)
    # PORTFOLIO
    bcs=[("Home",""),("Portfolio","portfolio.html")]
    body=(phead(bcs,"Our work","Real client projects will appear here as they are completed and approved for sharing. The examples below are demonstration concepts that show our approach. They are not completed client work.")
    +'<section><div class="w"><div class="pf">%s</div></div></section>'%"".join(democard(i,d) for i,d in enumerate(DEMOS))
    +'<section class="alt"><div class="w two"><div class="rv"><h2>Want to see something specific?</h2><p class="lead" style="margin-top:14px">Tell us what you are planning and we will share relevant examples of our approach on WhatsApp.</p></div><div class="rv"><div class="row" style="margin-top:0"><a class="btn" href="%s#quote">Request a Free Quote</a><a class="btn wa" href="%s" target="_blank" rel="noopener">%s Ask on WhatsApp</a></div></div></div></section>'%(L("pricing.html"),wa("Hello Perfect Digital Services, could you share relevant examples for my project?"),WAI))
    page("portfolio.html","Portfolio and Our Work","See the kinds of websites, apps, software, branding and automation projects Perfect Digital Services delivers. Concepts are clearly labelled.",body,"portfolio.html",[],bcs)
    # PRICING
    bcs=[("Home",""),("Pricing and Quote","pricing.html")]
    fac=["Number of pages, screens or features","Design complexity and custom elements","Integrations with other tools","Content and copywriting needs","Timeline and urgency","Ongoing support after delivery"]
    body=(phead(bcs,"Pricing that fits your project","Every project is different, so we do not publish fixed prices. Describe your needs and we will send a clear written quote with scope, timeline and cost.")
    +'<section><div class="w two"><div class="rv"><h2>What affects the price</h2><div style="height:22px"></div><ul class="list">%s</ul></div><div class="rv"><h2>How a quote works</h2><div style="height:22px"></div><ul class="list"><li>You send your requirements using the form below</li><li>We review them and ask any questions on WhatsApp</li><li>You receive a written scope, timeline and price</li><li>Work starts only after you approve</li></ul></div></div></section>'%"".join('<li>%s</li>'%esc(x) for x in fac)
    +'<section class="alt" id="quote"><div class="w two"><div class="rv stick"><h2>Request a custom quote</h2><p class="lead" style="margin-top:14px">Choose your preferred budget currency (USD, GBP, EUR or PKR) and describe your project. The more detail you share, the more accurate the quote.</p></div><div class="rv">%s</div></div></section>'%form()
    +'<section><div class="w two"><div class="rv"><h2>Common pricing questions</h2></div><div>%s</div></div></section>'%faqhtml([GFAQ[2],GFAQ[3],GFAQ[7]]))
    page("pricing.html","Pricing and Request a Quote","Request a custom quote from Perfect Digital Services. State your budget in USD, GBP, EUR or PKR and receive a written scope, timeline and price.",body,"pricing.html",[],bcs)
    # PROCESS
    bcs=[("Home",""),("Our Process","process.html")]
    body=(phead(bcs,"A clear process from first message to launch","Every project follows the same five stages, so you always know what happens next.")
    +'<section><div class="w">%s</div></section>'%steps()
    +'<section class="alt"><div class="w"><div class="sh rv"><h2>What you can expect</h2></div><div class="tr">%s</div></div></section>'%"".join('<div class="card rv"><h3 style="margin-top:0">%s</h3><p>%s</p></div>'%(esc(a),esc(b)) for a,b in [("Written scope","Agreed before work begins, so there are no surprises."),("Review points","You approve designs and drafts before we move on."),("Handover","We explain what we built and how to use it.")])+cta())
    page("process.html","Our Process","See how Perfect Digital Services takes projects from first enquiry to launch in five clear stages, fully online.",body,"process.html",[],bcs)
    # FAQ
    bcs=[("Home",""),("FAQs","faq.html")]
    body=(phead(bcs,"Frequently asked questions","Answers about ordering, pricing, communication and delivery.")+'<section><div class="w"><div class="prose" style="max-width:820px">%s</div></div></section>'%faqhtml(GFAQ)+'<section class="alt"><div class="w"><div class="sh rv"><h2>Questions about a specific service?</h2><p>Each service page has its own FAQs.</p></div><div class="row" style="margin-top:0">%s</div></div></section>'%"".join('<a class="btn o" href="%s">%s</a>'%(L(s["slug"]+".html"),esc(s["name"])) for s in SERVICES)+cta("Still have a question?","Ask us on WhatsApp and we will reply."))
    page("faq.html","Frequently Asked Questions","Answers to common questions about working with Perfect Digital Services: ordering, pricing, currencies, communication, delivery and support.",body,"faq.html",[faqld(GFAQ)],bcs)
    # CONTACT
    bcs=[("Home",""),("Contact Us","contact.html")]
    body=(phead(bcs,"Let us talk about your project","WhatsApp is the fastest way to reach us. You can also send a full project enquiry below.")
    +'<section><div class="w two"><div class="side rv"><div class="card"><h3 style="margin-top:0">Chat on WhatsApp</h3><p>Message us from anywhere in the world. Tell us what you need and we will reply with the next steps.</p><div class="row"><a class="btn wa" href="%s" target="_blank" rel="noopener">%s Start a WhatsApp chat</a></div></div><div class="card"><h3 style="margin-top:0">Worldwide and online</h3><p>We work with clients in any country and time zone. Everything is delivered digitally.</p></div><div class="card"><h3 style="margin-top:0">Before you write</h3><p>A short description of your goal, your timeline and your estimated budget helps us reply faster.</p></div></div><div class="rv" id="quote">%s</div></div></section>'%(wa(),WAI,form()))
    page("contact.html","Contact Us","Contact Perfect Digital Services on WhatsApp or send a project enquiry. We work with clients worldwide, fully online.",body,"contact.html",[],bcs)
    # PRIVACY / TERMS
    bcs=[("Home",""),("Privacy Policy","privacy.html")]
    body=(phead(bcs,"Privacy Policy","How Perfect Digital Services handles information. Last updated: 5 December 2026.")+'<section><div class="w"><div class="prose">'
    '<h2>Information you give us</h2><p>When you use our enquiry form, the details you enter are placed into a WhatsApp message on your device. You choose whether to send it. This website does not store form entries in a database.</p>'
    '<h2>Messages on WhatsApp</h2><p>If you contact us on WhatsApp, we receive your phone number and the messages you send. We use them only to respond to your enquiry and deliver any agreed work. WhatsApp is operated by a third party and is subject to its own privacy policy.</p>'
    '<h2>Email addresses</h2><p>Files you pick in the enquiry form stay on your device. They are not uploaded to this website and are passed only to the app you choose, such as WhatsApp or your email app.</p><p>The email address on the enquiry form is included in your message so we can follow up privately. We do not publish it. If you choose to send your enquiry by email, it goes from your own email app to our enquiry inbox, and we use it only to respond to you.</p>'
    '<h2>Cookies and analytics</h2><p>This website does not use advertising cookies or analytics tools. If this changes, we will update this policy.</p>'
    '<h2>Third-party services</h2><p>Fonts are loaded from Google Fonts, which may receive your IP address when a page loads. The site is hosted on GitHub Pages, which may keep server logs under its own policies.</p>'
    '<h2>Your rights</h2><p>You can ask us to delete the messages and project information we hold about you. Message us on <a href="%s" target="_blank" rel="noopener">WhatsApp</a> to make a request.</p>'
    '<h2>Changes</h2><p>We may update this policy and will change the date above when we do.</p></div></div></section>')%wa("Hello, I have a question about privacy.")
    page("privacy.html","Privacy Policy","How Perfect Digital Services handles enquiry information, WhatsApp messages and third-party services on this website.",body,None,[],bcs)
    bcs=[("Home",""),("Terms & Conditions","terms.html")]
    body=(phead(bcs,"Terms &amp; Conditions".replace("&amp;","&"),"The general terms for using this website and engaging Perfect Digital Services. Last updated: 5 December 2026.")+'<section><div class="w"><div class="prose">'
    '<h2>Using this website</h2><p>The information on this website is general. It is not a binding offer. A project begins only after you approve a written quote or agreement.</p>'
    '<h2>Quotes and scope</h2><p>Each quote states the scope, timeline and price. Work outside the agreed scope is quoted separately before we start it.</p>'
    '<h2>Payments</h2><p>Payment terms, accepted methods and currency are set out in your written quote or agreement.</p>'
    '<h2>Client responsibilities</h2><p>Timely feedback, content and approvals are needed to keep a project on schedule. Delays on the client side may move delivery dates.</p>'
    '<h2>Ownership</h2><p>Ownership and usage rights for finished work are confirmed in your written agreement. You must have the rights to any material you supply to us.</p>'
    '<h2>Results</h2><p>We do not guarantee search rankings, sales or other business results, because these depend on factors outside our control.</p>'
    '<h2>Confidentiality</h2><p>We treat the information you share about your business as confidential and use it only to deliver your project.</p>'
    '<h2>Liability</h2><p>Our responsibility is limited to the terms of your written agreement. Nothing here limits rights you have by law.</p>'
    '<h2>Governing law</h2><p>The governing law and dispute process for each project are stated in the written agreement for that project.</p>'
    '<h2>Changes</h2><p>We may update these terms and will change the date above when we do.</p></div></div></section>')
    page("terms.html","Terms & Conditions","Terms and conditions for using the Perfect Digital Services website and engaging us for online digital services.",body,None,[],bcs)
    # 404
    P="/"
    write("404.html",head("Page not found","The page you are looking for does not exist.","404.html",[])+header("")+'<section style="min-height:60vh;display:grid;align-items:center"><div class="w"><h1>Page not found</h1><p class="lead" style="margin-top:14px">The page you are looking for does not exist or has moved.</p><div class="row"><a class="btn" href="/">Back to home</a><a class="btn o" href="/services.html">View services</a></div></div></section>'+footer())
    P=""
    # sitemap + robots
    order=["index.html"]+[p for p in PAGES if p!="index.html"]
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join('<url><loc>%s</loc><lastmod>2026-12-05</lastmod></url>\n'%(SITE+"/" if p=="index.html" else SITE+"/"+p) for p in order)+'</urlset>\n'
    write("sitemap.xml",sm)
    write("robots.txt","User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n"%SITE)
    print(len(PAGES),"pages")
build()

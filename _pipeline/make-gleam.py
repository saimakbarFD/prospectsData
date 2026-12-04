#!/usr/bin/env python3
"""Design 6 ("gleam"): builds the template from Saim's saved copy of the Cleanu cleaning template (index-op-3).

usage: python3 make-gleam.py <saved page.html> <saved _files dir> <icons dir> <out.raw.html> <assets_base_url> [--cmp <ref dir>]

Keeps the page's markup and CSS exactly; removes the template's own images, icon fonts and scripts, adds
hooks for gleam-shell.html's render script. Shapes and cut-outs come from __ASSETS__ (our own art), icons from
Font Awesome Free + Tabler (MIT). --cmp builds a comparison copy that keeps the original icon fonts and shapes
from a local copy of the demo (used only to check the layout, never deployed).
"""
import re, sys, os, json
from bs4 import BeautifulSoup, Comment

args = sys.argv[1:]
CMP = None
if "--cmp" in args:
    i = args.index("--cmp"); CMP = args[i + 1]; del args[i:i + 2]
PAGE, FILES, ICONS_DIR, OUT, ASSETS = args
SHELL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gleam-shell.html")

def rd(p): return open(p, encoding="utf-8").read()

# ---------- CSS (same order as the page's <head>; icon fonts, popup and the preloader are not used) ----------
css_files = ["bootstrap.min.css", "owl.carousel.min.css", "owl.theme.default.min.css", "animate.css",
             "validnavs.css", "style.css", "responsive.css"]
if CMP: css_files = ["font-awesome.min.css", "elegant-icons.css", "flaticon-set.css"] + css_files
parts = []
for f in css_files:
    c = rd(os.path.join(FILES, f))
    c = re.sub(r"@import url\([^)]*\);?", "", c)          # Yantramanav is linked in the head
    c = re.sub(r"/\*# sourceMappingURL=[^*]*\*/", "", c)
    parts.append(f"/* {f} */\n" + c)
css = "\n".join(parts)

SHAPES = {"shape/4.png": "wave.svg", "shape/12.png": "path.svg", "shape/17.png": "frame.svg", "shape/22.png": "torn-edge.svg"}
def fix_url(m):
    u = m.group(1).strip("'\" ")
    if u.startswith("data:") or u.startswith("http"): return m.group(0)
    if CMP:
        if "/img/" in u or u.startswith("assets/"): return "url(%s/%s)" % (CMP, re.sub(r"^(\.\./)+", "assets/", u) if u.startswith("..") else u)
        if "fonts/" in u or u.endswith((".svg#ElegantIcons", ".svg#flaticon")): return "url(%s/assets/fonts/%s)" % (CMP, u.split("/")[-1])
        return m.group(0)
    for k, v in SHAPES.items():
        if u.endswith(k): return "url(%s%s)" % (ASSETS, v)
    return "none"
css = re.sub(r"url\(([^)]*)\)", fix_url, css)
if not CMP:
    css = css.replace('"Font Awesome 5 Pro"', '"Font Awesome 5 Free"').replace("'Font Awesome 5 Pro'", '"Font Awesome 5 Free"')
    # Font Awesome Free only has the solid (900) weight for these glyphs; Pro's thin/light/regular weights would render blank
    css = re.sub(r"\{([^{}]*(?:Font Awesome 5 Free|var\(--fontawesome\))[^{}]*)\}", lambda m: "{" + re.sub(r"font-weight:\s*[0-9]+", "font-weight:900", m.group(1)) + "}", css)

# ---------- body ----------
soup = BeautifulSoup(rd(PAGE), "lxml")
body = soup.body
for t in body.find_all(["script", "noscript", "iframe"]): t.decompose()
for c in body.find_all(string=lambda s: isinstance(s, Comment)): c.extract()
for t in body.select(".se-pre-con"): t.decompose()
q = lambda s, r=body: r.select_one(s)
qa = lambda s, r=body: r.select(s)
def attr(el, **kw):
    for k, v in kw.items(): el[k.replace("_", "-")] = v
    return el

# top bar
lis = qa(".top-bar-area .info li"); attr(lis[0], data_k="tbEmail"); attr(lis[1], data_k="tbHours")
attr(q(".top-bar-area .social ul"), data_k="tbSocial")
# nav
for img in qa(".navbar-brand img, #navbar-menu > img"):
    img["src"] = ""; img["data-logo"] = "1"
q(".navbar-brand")["href"] = "#"
home = q("#navbar-menu ul.nav > li.dropdown")
dd = home.select_one("ul.dropdown-menu"); dd.clear(); attr(dd, data_k="navServices")
home.select_one("a")["href"] = "#"
call = q(".attr-nav .call")
icon = call.select_one(".icon img")
if CMP: icon["src"] = CMP + "/assets/img/icon/phone-call.png"
else:
    icon.replace_with(BeautifulSoup('<svg class="gl-phone" viewBox="0 0 512 512" width="50" height="50" aria-hidden="true">'
        '<path d="M150 70c-14-22-42-27-62-12l-38 30c-20 16-26 44-14 67 58 112 146 200 258 258 23 12 51 6 67-14l30-38c15-20 10-48-12-62l-62-40c-18-12-42-9-57 7l-18 18c-42-22-77-57-99-99l18-18c16-15 19-39 7-57z" fill="var(--color-secondary)" stroke="#000" stroke-width="22" stroke-linejoin="round"/>'
        '<path d="M300 40h150c18 0 32 14 32 32v92c0 18-14 32-32 32h-72l-46 40v-40h-32c-18 0-32-14-32-32V72c0-18 14-32 32-32z" fill="var(--color-secondary)" stroke="#000" stroke-width="22" stroke-linejoin="round"/>'
        '<circle cx="330" cy="118" r="14"/><circle cx="375" cy="118" r="14"/><circle cx="420" cy="118" r="14"/></svg>', "html.parser"))
attr(call.select_one(".info span"), data_k="callLabel"); attr(call.select_one(".info h5"), data_k="callPhone")
# banner
for i, it in enumerate(qa(".banner-area .carousel-item")):
    del it["style"]; attr(it, data_bg="hero" if i == 0 else "hero2", data_slide=str(i))
    srb = it.select_one(".shape-right-bottom")
    if srb: del srb["style"]
    it.select_one("a.btn")["href"] = "#estimate"
# estimate (the contact form)
est = q(".estimate-area"); est["id"] = "estimate"
q(".estimate-area .fixed-shape-left img")["src"] = (CMP + "/assets/img/illustration/7.png") if CMP else ASSETS + "bucket.webp"
attr(q(".estimate-area h2"), data_k="estTitle")
f = q(".estimate-area form"); f["id"] = "contactForm"; f["action"] = "#"
attr(f.select_one("select"), data_k="serviceSelect", name="service")
# about / features
attr(q(".experience .year h2"), data_k="yearNum", data_bg="year"); del q(".experience .year h2")["style"]
attr(q(".experience .year h4"), data_k="yearText"); attr(q(".experience > p"), data_k="aboutText")
car = q(".feature-service-carousel"); items = car.select(".item"); attr(items[0], data_tpl="feature")
for x in items[1:]: x.decompose()
attr(q(".features-style-two .thumb img"), data_img="about", src="")
# choose us
ch = q(".choseus-style-one-area"); del ch["style"]; attr(ch, data_bg="choose")
attr(q(".choose-style-one .sub-heading"), data_k="chooseEyebrow"); attr(q(".choose-style-one .heading"), data_k="chooseTitle")
for i, li in enumerate(qa(".choose-style-one ul li")): attr(li, data_p="benefit-%d" % i)
v = q(".choose-style-one .video a"); v["href"] = "#"; attr(v, data_soon="video")
# services
hd = q(".services-style-two-area .site-heading")
attr(hd.h4, data_k="svcEyebrow"); attr(hd.h2, data_k="svcTitle"); attr(hd.p, data_k="svcSub")
items = qa(".services-4-col-carousel .single-item"); attr(items[0], data_tpl="service")
for x in items[1:]: x.decompose()
# process
q(".work-process-area .shape img")["src"] = (CMP + "/assets/img/shape/13.png") if CMP else ASSETS + "sparkles.svg"
hd = q(".work-process-area .site-heading"); attr(hd.h4, data_k="stepsEyebrow"); attr(hd.h2, data_k="stepsTitle")
for i, it in enumerate(qa(".process-items .single-item")):
    attr(it, data_p="step-%d" % i); attr(it.select_one("img"), data_img="step-%d" % i, src="")
# search availability
q(".search-service-area .illustration img")["src"] = (CMP + "/assets/img/illustration/9.png") if CMP else ASSETS + "spray.webp"
sh = q(".search-service-box .shape")
if sh.has_attr("style"): del sh["style"]
attr(q(".search-service-box h2"), data_k="searchTitle")
for i, li in enumerate(qa(".search-service-box .text-left li")): attr(li, data_k="searchPoint%d" % i)
f2 = q(".search-service-box form"); f2["action"] = "#"; attr(f2, data_form="search")
attr(f2.select_one("select"), data_k="serviceSelect")
# team
q(".team-area .fixed-sahpe-bottom img")["src"] = (CMP + "/assets/img/shape/19.png") if CMP else ASSETS + "dots-circle.svg"
hd = q(".team-area .site-heading"); attr(hd.h4, data_k="teamEyebrow"); attr(hd.h2, data_k="teamTitle"); attr(hd.p, data_k="teamSub")
for i, it in enumerate(qa(".team-style-one .item")):
    attr(it, data_p="team-%d" % i); attr(it.select_one(".thumb img"), data_img="team-%d" % i, src="")
    for a in it.select(".share-icon"): a["href"] = "#"
    it.select_one(".info h4 a")["href"] = "#team"
# projects
hl = q(".project-area .heading-left"); attr(hl.h5, data_k="galleryEyebrow"); attr(hl.h2, data_k="galleryTitle"); attr(hl.p, data_k="gallerySub")
for i, it in enumerate(qa("#portfolio-grid .pf-item")):
    attr(it, data_p="project-%d" % i); it["class"] = it.get("class", []) + ["gl-pf-%d" % i]
    attr(it.select_one("img"), data_img="project-%d" % i, src="")
    it.select_one("h4 a")["href"] = "#project"
# testimonials
hd = q(".testimonials-area .site-heading"); attr(hd.h4, data_k="revEyebrow"); attr(hd.h2, data_k="revTitle")
items = qa(".testimonial-carousel .item"); attr(items[0], data_tpl="review")
for x in items[1:]: x.decompose()
attr(items[0].find("img", recursive=False), data_f="avatar", src="")
items[0].select_one(".content img")["src"] = (CMP + "/assets/img/shape/quote.png") if CMP else ASSETS + "quote.svg"
# blog
hd = q(".blog-area .site-heading"); attr(hd.h4, data_k="blogEyebrow"); attr(hd.h2, data_k="blogTitle"); attr(hd.p, data_k="blogSub")
for i, it in enumerate(qa(".blog-items .single-item")):
    attr(it, data_p="news-%d" % i); attr(it.select_one(".thumb img"), data_img="news-%d" % i, src="")
    for a in it.select("a"): a["href"] = "#blog"; a["data-soon"] = "blog"
# footer
q("footer .animate-illustration img")["src"] = (CMP + "/assets/img/illustration/2.png") if CMP else ASSETS + "cleaner.webp"
fl = q("footer .f-item.about img"); fl["src"] = ""; fl["data-logo"] = "1"
attr(q("footer .f-item.about p"), data_k="footerAbout")
nf = q("footer .f-item.about form"); nf["action"] = "#"; attr(nf, data_form="newsletter")
links = qa("footer .f-item.link ul"); attr(links[0], data_k="footerLinks"); attr(links[1], data_k="footerServices")
cw = qa("footer .contact-widget .address li"); attr(cw[0], data_k="fcAddress"); attr(cw[1], data_k="fcHours"); attr(cw[2].select_one(".content"), data_k="fcPhone")
cp = q(".footer-bottom-box p"); attr(cp, data_k="copyright"); cp.string = "\u00a9 Copyright"
for a in qa(".footer-bottom-box .link a"): a["href"] = "#"; a["data-soon"] = "legal"
q("footer > .fixed-shape-left img")["src"] = (CMP + "/assets/img/shape/5-theme.png") if CMP else ASSETS + "sparkles-small.svg"

# flaticon / elegant icons -> slots the render script fills (Tabler line icons); cmp keeps the classes
for i_ in body.find_all("i"):
    cls = " ".join(i_.get("class", []))
    if "flaticon-" in cls:
        if not CMP: i_["class"] = ["gl-ico"]; i_["data-orig"] = cls
    elif "arrow_right" in cls and not CMP:
        i_["class"] = ["fas", "fa-arrow-right"]
# nothing from the original site may remain
for el in body.find_all(True):
    for k in list(el.attrs):
        val = el.attrs[k]; sval = " ".join(val) if isinstance(val, list) else str(val)
        if "validthemes" in sval or re.search(r"assets/img/", sval) and not CMP:
            if k == "src": el[k] = ""
            elif k == "href": el[k] = "#"
            else: del el[k]
for el in body.select("a[href$='.html']"): el["href"] = "#"

html_body = "".join(str(c) for c in body.contents)
html_body = re.sub(r"\n\s*\n+", "\n", html_body)

# ---------- icons (Tabler outline, MIT) ----------
icons = {}
for fn in sorted(os.listdir(ICONS_DIR)):
    if not fn.endswith(".svg"): continue
    s = rd(os.path.join(ICONS_DIR, fn))
    inner = re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1)
    inner = re.sub(r'<path stroke="none" d="M0 0h24v24H0z" fill="none"\s*/>', "", inner)
    icons[fn[:-4]] = re.sub(r"\s+", " ", inner).strip()

shell = rd(SHELL)
body_class = " ".join(soup.body.get("class", []))
out = (shell.replace("/*__CSS__*/", css).replace("<!--__BODY__-->", html_body)
       .replace("__BODYCLASS__", body_class).replace("__ICONS__", json.dumps(icons, separators=(",", ":")))
       .replace("__ASSETS__", ASSETS).replace("/*__VALIDNAVS__*/", rd(os.path.join(FILES, "validnavs.js"))))
if CMP:
    out = out.replace('<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fortawesome/fontawesome-free@5.15.4/css/all.min.css">', "")
    out = out.replace("/*__CMP__*/", "window.GL_CMP=1;")
open(OUT, "w", encoding="utf-8").write(out)
print(OUT, len(out), "bytes; css", len(css))

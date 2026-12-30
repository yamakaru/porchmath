from metric_src import MG,MD,MEX
from calcjs import NOMETRIC as _NOM
import re as _re
def GEX(k,g):
    def f(m):
        if k in MEX: return "<p><span class='us'>"+m.group(1)+"</span><span class='mt'>"+MEX[k]+"</span></p>"
        if k in _NOM: return "<p class='nocv'>"+m.group(1)+"</p>"
        return m.group(0)
    return _re.sub(r'<p>(<b>Example:</b>.*?)</p>',f,g,flags=_re.S)
MNOTE={"concrete-calculator":"Based on premixed concrete bags: 50 kg ≈ 0.0234 m³, 40 kg ≈ 0.0187 m³, 25 kg ≈ 0.0117 m³. Brands vary slightly — check the label.","brick-calculator":"Based on the selected brick (<b class='bsz'>220 × 60</b> mm face) with <b class='bjt'>10</b> mm joints; one 50 kg bag of mortar mix lays roughly 50 standard bricks. Check your brick spec and bag label."}
MSUB={"brick-calculator":"Wall area, brick size and mortar joint to bricks per square metre, total bricks with waste and 50 kg bags of mortar.","concrete-calculator":"Enter slab length, width and thickness to get cubic metres and the number of 25, 40 or 50 kg bags needed."}
def SUBT(k,v):
    t=v.get('d_page',v['d']).split(': ',1)[-1];t=t[:1].upper()+t[1:]
    return f"<span class='us'>{t}</span><span class='mt'>{MSUB[k]}</span>" if k in MSUB else t
NOTES={
"concrete-calculator":("concrete-80lb","Based on premixed concrete bags (e.g. Quikrete, Sakrete): 80 lb ≈ 0.60 cu ft, 60 lb ≈ 0.45, 40 lb ≈ 0.30. Brands vary slightly — check the label."),
"paint-calculator":("interior-paint","Based on about 350 sq ft per gallon, typical for interior latex paint (e.g. Behr, Sherwin-Williams). Check the coverage on your can."),
"mulch-calculator":("bagged-mulch","Based on 2 and 3 cu ft bags, the common bagged mulch sizes. Check the bag label."),
"gravel-calculator":("gravel-bag","Based on 0.5 cu ft bags and about 1.4 tons per cu yd. Ask your supplier for the exact density."),
"tile-calculator":("tile-box","Based on 15 sq ft per box. Box coverage varies by tile — check the carton."),
"drywall-calculator":("drywall-compound","Based on standard 4×8 / 4×12 ft panels and ready-mix all-purpose joint compound (e.g. USG Sheetrock) at ~10 gal per 1,000 sq ft. Check the label."),
"flooring-calculator":("flooring-box","Based on 20 sq ft per box, typical for laminate and vinyl plank. Check the carton."),
"roofing-calculator":("shingles","Based on 3 bundles per square, standard for architectural shingles (e.g. GAF, Owens Corning). Check the wrapper."),
"deck-board-calculator":("deck-board","Based on 5/4×6 deck boards (5.5 in actual width) with 1/8 in gaps. Check your board's actual width."),
"fence-calculator":("fence-post-concrete","Concrete based on about two 50 lb bags of fast-setting concrete per post (e.g. Quikrete Fast-Setting). Check the bag label."),
"insulation-calculator":("insulation","Default R-3.2 per inch is typical for blown cellulose. Use the coverage chart on your bag for the bag count."),
"wallpaper-calculator":("wallpaper-roll","Based on a standard US double roll, 20.5 in × 33 ft. Check the label."),
"grout-calculator":("sanded-grout","Based on sanded cement grout (e.g. Polyblend, Mapei) at ~0.058 lb per cu in. Check the bag's coverage chart."),
"paver-calculator":("paver","Based on standard 4×8 in brick-style pavers. Check the pallet label for coverage."),
"topsoil-calculator":("topsoil-bag","Based on 0.75 cu ft bags of topsoil, a common store size. Check the bag label."),
"sand-calculator":("sand-bag","Based on 50 lb bags of all-purpose sand and about 1.35 tons per cu yd. Check the bag label."),
"asphalt-calculator":("asphalt","Based on hot-mix asphalt at about 145 lb per cu ft. Ask your paving contractor for their mix."),
"sod-grass-seed-calculator":("sod-seed","Based on 2×5 ft sod pieces and ~450 sq ft pallets. Pallet size and seed rate vary — check with your supplier and the seed bag."),
"concrete-block-calculator":("mortar-mix","Mortar based on Quikrete Mortar Mix / Mason Mix: one 80 lb bag lays up to about 13 standard 8×8×16 in blocks. Check the bag label."),
"brick-calculator":("mortar-mix-brick","Based on US modular brick (7⅝ × 2¼ in) with ⅜ in joints; one 80 lb bag of Quikrete Mortar Mix lays up to about 37 bricks. Check your brick spec and bag label."),
"board-foot-calculator":("lumber","Board feet use nominal sizes (a 2×6 is about 1½ × 5½ in actual). Hardwood is sold by quarters: 4/4 = 1 in rough."),
"cubic-yard-calculator":("bulk-material","1 cu yd = 27 cu ft = 13.5 bags of 2 cu ft. Bulk suppliers sell by the cubic yard; check their minimum order."),
}
import os,json,html
import calcjs as CJ
GSC='<meta name="google-site-verification" content="tUSgNieMfnEGtYO6ftaOrCspkGS1s--0r4vVz2ilGL8" /><meta name="google-site-verification" content="doQNKQ0GzOOrZPbvlmvywtIc4CJyNgohgk_whM_nl4k" />'
def load_indexnow_key():
    k = (os.environ.get("INDEXNOW_KEY") or "").strip()
    if k:
        return k
    fp = ".indexnow_key"
    if os.path.isfile(fp):
        k = open(fp, encoding="utf-8").read().strip()
        if k:
            return k
    raise SystemExit("Missing IndexNow key: set INDEXNOW_KEY or create .indexnow_key (gitignored)")
INDEXNOW_KEY = load_indexnow_key()
CATC={"Concrete & masonry":("#b45309","#fef3c7"),"Interior":("#1d4ed8","#dbeafe"),"Outdoor & yard":("#15803d","#dcfce7")}
ICON={"Concrete & masonry":'<path d="M3 21h18M5 21V10l7-5 7 5v11M9 21v-6h6v6"/>',
"Interior":'<path d="M4 4h12v5H4zM16 6h3v6h-9v3M10 15v5"/>',
"Outdoor & yard":'<path d="M12 22V12M12 12c-4 0-7-3-7-7 4 0 7 3 7 7zm0 0c4 0 7-3 7-7-4 0-7 3-7 7z"/>'}
def cat(k): return next(c for c,ks in CATS.items() if k in ks)
def svg(c,s=24): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[c]}</svg>'
POP=["concrete-calculator","paint-calculator","flooring-calculator","roofing-calculator","fence-calculator","mulch-calculator"]
LOGO='<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true"><defs><linearGradient id="pmg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14b8a6"/><stop offset="1" stop-color="#0f766e"/></linearGradient></defs><rect width="32" height="32" rx="9" fill="url(#pmg)"/><path d="M5 15.5L16 7l11 8.5" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.5 15v10h15V15" fill="#fff"/><rect x="7" y="17.5" width="18" height="2.2" rx="1" fill="#f59e0b"/><path d="M11 19.7V25M16 19.7V25M21 19.7V25" stroke="#0f766e" stroke-width="1.6"/></svg>'
css=".mtb,.mtc{display:none}.um .mtb{display:block}.um .mtc{display:inline}.um .usb,.um .usc{display:none}:root{--logoB:#b45309;--p:#0f766e;--p2:#14b8a6;--a:#f59e0b;--aInk:#b45309;--tick:#f59e0b;--ink:#0f172a;--muted:#475569;--line:#e2e8f0;--soft:#ecfdf5;--bg:#fafaf7;--dark:#0b2e2b;--hero:linear-gradient(120deg,#0b3b37,#0f766e);--heroInk:#fff;--heroMuted:#cbd5e1;--resMuted:#a7f3d0}"+open("ds.css").read()+""".btn{display:block;width:100%;border:0;border-radius:12px;background:var(--p);color:#fff;font:inherit;font-weight:600;font-size:17px;padding:15px;cursor:pointer;text-align:center;text-decoration:none}.btn:hover{filter:brightness(1.08)}.btn.ghost{background:#fff;color:var(--ink);border:1px solid var(--line)}.btn.acc{background:var(--a)}
.card p{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.calc{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:14px 16px}.calc .f{display:flex;flex-direction:column;gap:6px}.calc label{font-weight:600;font-size:13px;color:var(--ink);line-height:1.35}.calc input{width:100%;padding:12px 14px;font:inherit;font-size:18px;font-weight:600;color:var(--ink);border:1px solid #cbd5e1;border-radius:12px;background:#fff;margin-top:auto}.calc input:focus{outline:2px solid var(--p);border-color:var(--p)}.calc .btn{grid-column:1/-1;margin-top:4px}
.res table,.res tbody{display:block;width:100%}.res tbody{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}.res tr{display:flex;flex-direction:column;gap:2px;background:rgba(255,255,255,.1);border-radius:12px;padding:12px 14px}.res td{font-size:12px;color:var(--resMuted);line-height:1.35}.res td:last-child{font-size:20px;font-weight:700;color:#fff}.res tr:first-child{grid-column:1/-1;background:none;padding:0 0 4px}.res tr:first-child td:last-child{font-size:44px;font-weight:800;letter-spacing:-.03em;line-height:1.1}
.res .basis-note{font-size:12px;color:var(--resMuted);margin:12px 0 0;line-height:1.5}.res .note{font-size:12px;color:var(--resMuted);margin:12px 0 0}.res .buy{margin-top:14px;width:auto;display:inline-block;padding:11px 20px;font-size:15px}.mob-ad{display:none}@media(max-width:1000px){.mob-ad{display:block}}@media(max-width:640px){.res tr:first-child td:last-child{font-size:34px}.res tbody{grid-template-columns:1fr 1fr}.calc{grid-template-columns:1fr 1fr;gap:12px}}
.guide h2{font-size:20px;margin:22px 0 8px}.guide h2:first-child{margin-top:0}.guide p,.guide li{color:#334155}.slot:empty{display:none}"""
css+=CJ.CSS
try: css+=PM4CSS
except NameError: pass
head_nav=f"<header class='top nocv'><div class='w'><a class='logo' href='/'>{LOGO}<span>Porch<b>Math</b></span></a><nav class='nav' aria-label='Main'><a href='/#tools'>Calculators</a><a href='/how-we-test/'>How we test</a><a href='/about/'>About</a><a href='/contact/'>Contact</a><a class='cta' href='/#tools'>All calculators</a></nav></div></header>"
foot="<footer class='ft nocv'><div class='w'><div class='cols'><div class='brand'><a class='logo' href='/'>"+LOGO+"<span>Porch<b>Math</b></span></a><p>Free home-improvement calculators for US DIYers. Formulas shown on every page. Measure once, buy right.</p></div>"+"".join(f"<div><p class='fh'>{c.upper()}</p>"+"".join(f"<a href='/{k}/'>{tools[k]['h']}</a>" for k in ks)+"</div>" for c,ks in CATS.items())+"<div><p class='fh'>PORCHMATH</p><a href='/about/'>About</a><a href='/how-we-test/'>How we test</a><a href='/privacy/'>Privacy Policy</a><a href='/contact/'>Contact</a></div></div><div class='bot'><span>Estimates only—confirm quantities with your supplier and local building codes.</span><span>© 2026 PorchMath · Free tools, no sign-up</span></div></div></footer>"
foot+="<script>(function(){if(!/[?&]evtest=1(&|$)/.test(location.search))return;document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a||a.origin!==location.origin||/[?&]evtest=1/.test(a.search))return;a.search+=(a.search?'&':'?')+'evtest=1'},true);function fx(){document.querySelectorAll('a[href]').forEach(function(a){if(a.origin===location.origin&&/^https?:$/.test(a.protocol)&&!a.hasAttribute('download')&&!/[?&]evtest=1/.test(a.search))a.search+=(a.search?'&':'?')+'evtest=1'})}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',fx);else fx()})()</script>"
def page(path,title,desc,body,schema):
    os.makedirs("dist/"+path,exist_ok=True)
    open(f"dist/{path}/index.html".replace("//","/"),"w").write(f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{GSC}<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{SITE}/{path}{'/' if path else ''}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta name="theme-color" content="#0f766e"><meta property="og:site_name" content="PorchMath"><meta property="og:type" content="website"><meta property="og:url" content="{SITE}/{path}{'/' if path else ''}"><meta property="og:image" content="https://porchmath.com/og.png"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><style>{css}</style><script type="application/ld+json">{json.dumps(schema)}</script></head><body>{head_nav}{body}{foot}</body></html>""")
def cap(s): return s[:1].upper()+s[1:]
TRUST=['Rounded up to whole units','Runs in your browser']
def card(k):
    c=cat(k);fg,bg=CATC[c];v=tools[k]
    return f"<a class='card' href='/{k}/' data-c='{c}' data-s='{html.escape((v['h']+' '+v['d']+' '+c).lower())}'><span class='ic' style='background:{bg};color:{fg}'>{svg(c)}</span><span><h3>{v['h']}</h3><p>{("<span class='usc'>"+cap(v['d'].split(': ',1)[-1])+"</span><span class='mtc'>"+MD[k]+"</span>") if k in MD else cap(v['d'].split(': ',1)[-1])}</p></span></a>"
for k,v in tools.items():
    c=cat(k)
    if 'custom' in v:
        inputs,toggle='',''
        _p=CJ.build("cubic-yard-calculator",dict(f=[("L","Length (ft)",1)],js="return [['a',1]];"))[2]
        js="(function(){"+open("pm4/rt.js").read().replace("/*PNUM*/",_p[_p.index("function NF"):_p.index("function FE(")])+v['custom'][1]+"window.run=run;INIT()})();"
        inputs=v['custom'][0]
    else:
        inputs,toggle,js=CJ.build(k,v)
    n=NOTES.get(k);bn=f"<p class='basis-note' data-product='{n[0]}'>"+(f"<span class='us'>{n[1]}</span><span class='mt'>{MNOTE[k]}</span>" if k in MNOTE else n[1])+"</p>" if n else ''
    rel_keys=[x for x in CATS[c] if x!=k][:4]
    relc="".join(card(x) for x in rel_keys)
    faqs=list(v['faq']) if 'faq' in v else []
    fq="".join(f"<details{' open' if j==0 else ''}><summary>{q}</summary><p>{a}</p></details>" for j,(q,a) in enumerate(faqs))
    faq_sec=(f"<section class='faq' style='max-width:none'><h2 class='h' style='margin-bottom:12px'>FAQ</h2>{fq}</section>" if faqs else "")
    rel_sec=(f"<aside class='related' aria-label='Related calculators'><h2 class='h' style='margin-bottom:12px'>Related calculators</h2><div class='rel nocv'>{relc}</div></aside>" if rel_keys else "")
    side="<aside class='side' aria-label='Sidebar'><div class='ad ad-mr' aria-hidden='true'></div><nav class='pop nocv' aria-label='Popular calculators'><h2>Popular calculators</h2>"+"".join(f"<a href='/{x}/'>{tools[x]['h']}</a>" for x in POP if x!=k)+"</nav><div class='sticky'><div class='ad ad-sky' aria-hidden='true'></div></div></aside>"
    body=f"<div class='w tp'><div class='toolcol'><main class='main'><nav class='crumb nocv' aria-label='Breadcrumb'><a href='/'>Home</a>  /  <a href='/#tools'>{c}</a>  /  {v['h'].replace(' Calculator','')}</nav><div class='th'><h1>{v['h']}</h1><p>{SUBT(k,v)}</p></div><section class='box{" nocv" if "custom" in v else ""}' aria-label='Calculator'><form class='calc' onsubmit='run();return false' novalidate>{toggle}{inputs}<button class='btn sec'>Calculate</button></form><div class='res rescard' aria-live='polite'><p class='lbl'>Your estimate</p><table id='r'></table>{"<p id='warn' class='warn' role='status' hidden></p>" if "custom" in v else ""}<button type='button' class='btn sec cp' id='cp'>Copy result</button><span id='cpm' class='cpm' role='status' aria-live='polite'></span><a class='btn acc buy' hidden data-affiliate='{n[0] if n else ''}'>See products</a><p class='note'>{v.get('note','Results update as you type. Round up when ordering.')}</p>{bn}</div><ul class='trust2'>{''.join('<li>'+x+'</li>' for x in v.get('trust',TRUST))}</ul><p class='basis-note'><a href='/how-we-test/'>How we test these formulas</a></p></section><div class='ad ad-mr mob-ad' aria-hidden='true'></div><article class='panel guide'>{("<div class='nocv'>"+v['g']+"</div>") if 'custom' in v else ("<div class='usb'>"+v['g']+"</div><div class='mtb'>"+MG[k]+"</div>") if k in MG else GEX(k,v['g'])}{("<p class='stamp'>"+v['stamp']+"</p>") if v.get('stamp') else ""}</article><div class='slot'><!-- AFFILIATE_SLOT: recommended products (Amazon Associates) – add real links after approval --></div>{faq_sec}</main>{rel_sec}</div>{side}</div><script>{js}</script>"
    page(k,v['t'],v.get('d_page',v['d']),body,{"@context":"https://schema.org","@type":"WebApplication","name":v['h'],"url":f"{SITE}/{k}/","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":v.get('d_page',v['d'])})
srch='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/></svg>'
home=f"<section class='hero'><div class='w'><h1>Know exactly how much to buy.</h1><p>Concrete, paint, flooring &amp; more — formulas shown and checked against manufacturer specs.</p><form class='search' role='search' onsubmit='return false'>{srch}<label class='sr' for='q'>Search calculators</label><input id='q' type='search' placeholder='Try “concrete slab” or “paint a room”'><button type='submit'>Search</button></form><ul class='trust'><li><span class='td'>Checked vs. USG &amp; Quikrete specs</span><span class='tm'>Spec-checked</span></li><li><span class='td'>Rounded up to whole bags</span><span class='tm'>Rounds up</span></li><li>No account</li></ul></div></section><section class='sec alt' id='tools'><div class='w'><div class='shead'><h2>All calculators</h2><div class='chips' role='group' aria-label='Filter by category'><button class='chip' aria-pressed='true' data-f=''>All</button>"+"".join(f"<button class='chip' aria-pressed='false' data-f='{c}'>{c}</button>" for c in CATS)+"</div></div><div class='grid nocv' id='all'>"+"".join(card(k) for k in POP+[k for k in tools if k not in POP])+"</div><p id='none' hidden>No calculator matches. Try another word.</p></div></section><section class='sec'><div class='w'><p class='eyebrow'>Browse by category</p><div class='shead'><h2>What are you working on?</h2></div><div class='cats'>"+"".join(f"<a class='cat' href='#tools' data-f='{c}'><span class='ic' style='background:{CATC[c][1]};color:{CATC[c][0]}'>{svg(c)}</span><h3>{c}</h3><span class='n'>{len(ks)} calculators →</span></a>" for c,ks in CATS.items())+"</div></div></section><div class='adrow'><div class='w'><div class='ad ad-lb' aria-hidden='true'></div></div></div><section class='sec'><div class='w'><p class='eyebrow'>Trust</p><div class='shead'><h2>Why DIYers trust PorchMath</h2></div><div class='why'><div><b class='i'>Σ</b><h3>Formulas you can see</h3><p>Each calculator shows the exact math and the product it assumes — no black box.</p></div><div><b class='i'>✓</b><h3>Checked against real specs</h3><p>We test every formula against manufacturer coverage charts before it goes live.</p></div><div><b class='i'>↑</b><h3>Always rounded up</h3><p>Bags, boxes and gallons round up, so you never come up short mid-project.</p></div></div><div class='kpis'><div><b>{len(tools)}</b><span>calculators</span></div><div><b>24</b><span>tested formulas</span></div><div><b>0</b><span>sign-ups needed</span></div></div></div></section><section class='sec alt'><div class='w faq'><p class='eyebrow'>FAQ</p><h2 class='h' style='margin-bottom:16px'>Questions, answered</h2><details open><summary>Are these calculators really free?</summary><p>Yes. Every calculator is free with no sign-up. The site is supported by a few unobtrusive ads.</p></details><details><summary>How accurate are the results?</summary><p>Formulas are checked against manufacturer coverage specs and round up to whole units. Always confirm with the label on your product.</p></details><details><summary>Do you add a waste factor?</summary><p>Yes, where relevant (concrete, flooring, tile, pavers) you can set a waste percentage.</p></details></div></section><script>function nm(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/[đĐ]/g,'d').toLowerCase()}function ed1(a,b){if(a===b)return true;var la=a.length,lb=b.length,i=0;if(Math.abs(la-lb)>1)return false;while(i<la&&i<lb&&a[i]===b[i])i++;if(la===lb)return a.slice(i+1)===b.slice(i+1)||(a[i]===b[i+1]&&a[i+1]===b[i]&&a.slice(i+2)===b.slice(i+2));return la>lb?a.slice(i+1)===b.slice(i):a.slice(i)===b.slice(i+1)}function tk(s){return nm(s).split(/[^a-z0-9]+/).filter(Boolean)}function st(w){if(w.length>=5&&/(x|ch|sh|ss)es$/.test(w))return w.slice(0,-2);if(w.length>=4&&/[^s]s$/.test(w))return w.slice(0,-1);return w}var SW={to:1,and:1,sang:1,the:1,of:1,for:1,va:1,cho:1,an:1},GW={calculator:1,converter:1,cong:1,cu:1,tinh:1,chuyen:1};function lv(w,ts,pf,fz,gw){var b=0;ts.forEach(function(x){var v=x===w?3:(pf&&x.indexOf(w)===0&&!(gw&&GW[x]))?2:(fz&&w.length>=5&&x[0]===w[0]&&(ed1(w,x)||(x.length>w.length&&ed1(w,x.slice(0,w.length)))))?1:0;if(v>b)b=v});return b}function sc(c,ws){if(!c._t){c._t=tk(c.querySelector('h3').textContent+' '+(c.dataset.x||'')).map(st);c._v=tk(c.dataset.v||'').map(st);c._d=tk((c.dataset.s||'')+' '+c.textContent+' '+(c.dataset.k||''))}var s=0,fz=0;for(var i=0;i<ws.length;i++){var w=ws[i],v;if(w.length<3){v=(lv(w,c._t,1,0,1)||lv(w,c._v,1,0))?6:0}else{var t=lv(w,c._t,1,1),k=lv(w,c._v,1,1),d=(c._d.indexOf(w)>=0||c._d.indexOf(ws.r[i])>=0)?3:0;v=Math.max([0,1,5,7][t],[0,1,4,6][k],d)}if(!v)return [0,0];if(v<2)fz=1;s+=v}return [s,fz]}function srch(cs,q,f){var raw=nm(q).trim(),rw=tk(q),ws=rw.map(st),ex=0,r=[];ws.r=rw;var ns=[],nr=[];ws.forEach(function(w,i){if(!SW[w]){ns.push(w);nr.push(rw[i])}});if(ns.length&&ns.length<ws.length){ws=ns;ws.r=nr}var all1=!raw||(ws.length===1&&ws[0].length===1&&raw.length===1);cs.forEach(function(c,i){if(c._i===undefined)c._i=i;var m;if(all1)m=[1,0];else if(!ws.length)m=[nm(c.querySelector('h3').textContent+' '+(c.dataset.x||'')).indexOf(raw)>=0?1:0,0];else m=sc(c,ws);c._s=(!f||c.dataset.c===f)?m:[0,0];if(c._s[0]&&!c._s[1])ex=1});cs.forEach(function(c){var ok=c._s[0]>0&&!(ex&&c._s[1]);c.hidden=!ok;if(ok)r.push(c)});var all=Array.prototype.slice.call(cs).sort(function(a,b){return (b.hidden?0:b._s[0])-(a.hidden?0:a._s[0])||a._i-b._i});var g=cs[0]&&cs[0].parentNode;all.forEach(function(c){g.appendChild(c)});r.sort(function(a,b){return b._s[0]-a._s[0]||a._i-b._i});return r}var q=document.getElementById('q'),f='',cs=document.querySelectorAll('#all .card');function ap(){var r=srch(cs,q.value,f);document.getElementById('none').hidden=r.length>0;return [r.length,r[0]||null]}function sf(v){f=v;document.querySelectorAll('.chip').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===f)});ap()}q.addEventListener('input',ap);q.form.addEventListener('submit',function(e){e.preventDefault();var r=ap();var t=q.value.toLowerCase().trim(),best=null;var bs=-1;cs.forEach(function(c){if(c.hidden||!t)return;var h=c.querySelector('h3').textContent.toLowerCase(),i=h.indexOf(t),sc=i<0?-1:(i===0?2:1);if(sc>bs){bs=sc;best=sc>0?c:null}});if(best||r[0]===1)location.href=(best||r[1]).href+(/[?&]evtest=1(&|$)/.test(location.search)?'?evtest=1':'');else{var a=document.getElementById('all');if(a)a.scrollIntoView({behavior:'smooth'})}});document.querySelectorAll('[data-f]').forEach(function(b){b.addEventListener('click',function(){sf(b.dataset.f)})});</script>"
home=home.replace("{len(tools)}",str(len(tools))).replace("<b>24</b><span>tested formulas","<b>"+str(len(tools))+"</b><span>tested formulas")
page("","PorchMath – Free Home Improvement Calculators","Free calculators for concrete, paint, flooring, roofing, fencing, mulch, gravel and more. Fast, mobile-friendly, with how-to guides.",home,{"@context":"https://schema.org","@type":"WebSite","name":"PorchMath","url":SITE+"/"})
def sp(p,t,d,b,title=None): page(p,title or (t+" – PorchMath"),d,f"<main class='w page'><h1>{t}</h1><div class='panel guide'>{b}</div></main>",{"@context":"https://schema.org","@type":"WebPage","name":t,"url":f"{SITE}/{p}/"})
sp("about","About PorchMath","PorchMath is a free set of 35 home-project calculators. Who maintains the site, where the formulas come from, and what the estimates can and cannot do.",open("content/about.en.html",encoding="utf-8").read(),title="About PorchMath – Who maintains the calculators")
sp("how-we-test","How we test","How PorchMath checks bag yields, coverage rates and other constants against manufacturer data and automated tests, with links to the sources we use.",open("content/how-we-test.en.html",encoding="utf-8").read(),title="How we test PorchMath calculators")
sp("privacy","Privacy Policy","PorchMath privacy policy.","<p><i>Last updated: October 29, 2026</i></p><p>PorchMath calculators run entirely in your browser. The numbers you enter are not sent to or stored on our servers.</p><h2>Hosting and logs</h2><p>The site is hosted on Cloudflare Pages, which may process technical data such as IP addresses for security and performance, as described in Cloudflare's privacy policy.</p><h2>Cookies and advertising</h2><p>We do not currently set cookies. In the future we may show ads (for example via Google AdSense). Third-party vendors, including Google, may then use cookies to serve ads based on your prior visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits. You can opt out of personalized advertising at <a href='https://adssettings.google.com'>Google Ads Settings</a> or <a href='https://www.aboutads.info'>aboutads.info</a>. This policy will be updated before any such service is enabled.</p><h2>Affiliate links</h2><p>Some pages may in future contain affiliate links (for example Amazon Associates). As an Amazon Associate we would earn from qualifying purchases, at no extra cost to you. Affiliate links will be clearly disclosed.</p><h2>Anonymous usage counts</h2><p>To learn which tools are actually used, the site sends a tiny anonymous signal when you use a tool, for example when you press Calculate, choose a file, finish processing or download a result. The signal contains only the tool name, the type of action, the page language, your country as reported by Cloudflare and your browser family (such as Chrome). It never includes your files, text or the values you enter. Actions counted are: Calculate (including the first valid live result on a page), choose a file, finish processing, download and copy. Each count is stored with the date only (no time of day). We set no cookies, use no identifiers and do not store your IP address. To block abuse, the server keeps a salted one-way hash of your IP address and the current minute for at most a few minutes, then deletes it.</p><h2>Contact</h2><p>Questions about this policy: email <a href='mailto:Duylinh30190@gmail.com'>Duylinh30190@gmail.com</a> or see our <a href='/contact/'>Contact page</a>.</p>")
sp("contact","Contact","Contact PorchMath.","<p>Found a bug, a wrong number, or want a new calculator? We'd love to hear from you.</p><p>Email: <a href='mailto:Duylinh30190@gmail.com'>Duylinh30190@gmail.com</a></p><p>You can also <a href='https://github.com/yamakaru/porchmath/issues'>open an issue on GitHub</a>.</p>")
open("dist/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
open("dist/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{SITE}/{p}</loc></url>" for p in ["","about/","privacy/","contact/"]+[k+"/" for k in tools])+"</urlset>")
open(f"dist/{INDEXNOW_KEY}.txt","w").write(INDEXNOW_KEY)
# Remove stale IndexNow key files left by a previous rotation (build does not wipe dist/).
for _fn in os.listdir("dist"):
    if _re.fullmatch(r"[0-9a-fA-F]{32}\.txt", _fn) and _fn != INDEXNOW_KEY+".txt":
        os.remove(os.path.join("dist", _fn))

open("dist/favicon.svg","w").write(LOGO.replace('width="32" height="32" ','xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"',''))
import shutil as _fc; _fc.copyfile("favicon.ico","dist/favicon.ico")
open("dist/_redirects","w").write("/en    /    301\n/en/   /    301\n/en/*  /:splat  301\n")

# Host canonicalisation: *.pages.dev and www -> apex (301, path + query preserved)
TOOLSET=[d for d in os.listdir("dist") if os.path.exists(f"dist/{d}/index.html") and d not in ("about","privacy","contact","how-we-test")]
_worker=(
    open("ev_worker.js").read()
    +"\nconst TOOLS=new Set("+json.dumps(sorted(TOOLSET))+");"
    +"\nconst INDEXNOW_PATH="+json.dumps("/"+INDEXNOW_KEY+".txt")+";"
    +"\nconst INDEXNOW_KEY="+json.dumps(INDEXNOW_KEY)+";"
    +"""
function stripEn(u){const p=u.pathname;if(p==='/en'||p==='/en/'||p.startsWith('/en/'))return (p.slice(3)||'/')+u.search}
export default{async fetch(req,env){
  const u=new URL(req.url),h=u.hostname,apex=new URL('"""+SITE+"""').hostname,en=stripEn(u);
  const off=h!==apex&&h!=='localhost'&&(h.endsWith('.pages.dev')||h==='www.'+apex);
  if(off){
    if(u.pathname===INDEXNOW_PATH){
      try{
        const asset=await env.ASSETS.fetch(req);
        if(asset&&asset.status===200){
          const headers=new Headers(asset.headers);
          if(!(headers.get('content-type')||'').toLowerCase().startsWith('text/plain')) headers.set('content-type','text/plain; charset=utf-8');
          return new Response(asset.body,{status:200,headers});
        }
      }catch(e){}
      return new Response(INDEXNOW_KEY,{status:200,headers:{'content-type':'text/plain; charset=utf-8'}});
    }
    return Response.redirect('"""+SITE+"""'+(en||(u.pathname+u.search)),301);
  }
  if(en) return Response.redirect((h==='localhost'?u.origin:'"""+SITE+"""')+en,301);
  if(u.pathname==='/api/e')return ev(req,env,'porchmath','porchmath.com',TOOLS);
  if(u.pathname==='/api/usage')return usage(req,env,'porchmath');
  return env.ASSETS.fetch(req)
}};
"""
)
open("dist/_worker.js","w").write(_worker)
import subprocess
import glob as _g,shutil as _sh
_sh.copy("t.js","dist/t.js")
for _f in _g.glob("dist/**/*.html",recursive=True):
    _h=open(_f).read()
    if "/t.js" not in _h:open(_f,"w").write(_h.replace("</body>","<script src='/t.js' defer></script></body>",1))
subprocess.run(["python3","i18n.py","PorchMath",SITE],check=True)

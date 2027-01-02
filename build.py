#!/usr/bin/env python3
import os, json, shutil, html
from data_gates import GATES, CHANNELS
from data_enrich import GATE_EXTRA, LINE_THEMES, CHANNEL_CIRCUIT
from data_core import TYPES, PROFILES, AUTHORITIES, CENTERS
BASE="https://humandesignchart.online"
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"site")
GA="G-0LQXEZLS5Z"; CLARITY="zk6oobcii3"
CENTER_GATES={'head':[64,61,63],'ajna':[47,24,4,17,43,11],'throat':[62,23,56,35,12,45,33,8,31,20,16],
'g':[7,1,13,10,15,2,46,25],'heart':[21,40,26,51],'solar-plexus':[6,37,22,36,30,55,49],
'sacral':[5,14,29,59,9,3,42,27,34],'spleen':[48,57,44,50,32,28,18],'root':[58,38,54,53,60,52,19,39,41]}
GATE_CENTER={g:c for c,gs in CENTER_GATES.items() for g in gs}
CENTER_NAME={k:v['name'] for k,v in CENTERS.items()}
def esc(s): return html.escape(str(s))
def slug_profile(p): return p.replace('/','-')
pages=[]  # (path,title,desc,body,extra_head)
FAQ_HEADINGS={"es":"Preguntas frecuentes","pt":"Perguntas frequentes","de":"Häufige Fragen","fr":"Questions fréquentes","it":"Domande frequenti","nl":"Veelgestelde vragen","pl":"Często zadawane pytania"}
def add(path,title,desc,body,faq=None,lang="en",alternates=None):
    pages.append((path,title,desc,body,faq or [],lang,alternates or []))
NAV=[("Chart","/"),("Relationships","/relationships/"),("Types","/types/"),("Profiles","/profiles/"),("Authority","/authorities/"),
("Centers","/centers/"),("Gates","/gates/"),("Channels","/channels/"),("Matrix of Destiny","/matrix-of-destiny-calculator/"),("Karmic Tail","/karmic-tail-calculator/"),("Arcana","/arcana-calculator/"),("Tarot Birth Card","/tarot-birth-card-calculator/"),("No Birth Time?","/unknown-birth-time/"),("Pricing","/pricing/")]
PROMO_2027={
 "en":("✦ Free: Your 2027 Arcana — see what the year holds →","Close"),
 "es":("✦ Gratis: Tu arcano de 2027 — descubre qué te depara el año →","Cerrar"),
 "pt":("✦ Grátis: Seu arcano de 2027 — veja o que o ano reserva →","Fechar"),
 "de":("✦ Kostenlos: Dein Arkana für 2027 — sieh, was das Jahr bringt →","Schließen"),
 "fr":("✦ Gratuit : votre arcane 2027 — découvrez ce que l'année vous réserve →","Fermer"),
 "it":("✦ Gratis: il tuo arcano del 2027 — scopri cosa ti riserva l'anno →","Chiudi"),
 "nl":("✦ Gratis: jouw arcana voor 2027 — ontdek wat het jaar brengt →","Sluiten"),
 "pl":("✦ Za darmo: Twoje arkanum na 2027 rok — zobacz, co przyniesie ten rok →","Zamknij"),
}
def promo_bar(path,lang2):
    if path not in ("/","/es/","/pt/","/de/","/fr/","/it/","/nl/","/pl/"): return ""
    text,close=PROMO_2027.get(lang2,PROMO_2027["en"])
    href={"/es/":"/es/calculadora-de-arcanos/","/pt/":"/pt/calculadora-de-arcanos/"}.get(path,"/2027-arcana-calculator/")
    return (f'<div class="promo-bar" id="promo-2027"><a href="{href}">{text}</a>'
      f'<button type="button" class="promo-close" aria-label="{close}">×</button></div>'
      "<script>(function(){var b=document.getElementById('promo-2027');try{if(localStorage.getItem('promo2027closed')){b.remove();return}}catch(e){}"
      "b.querySelector('.promo-close').onclick=function(){try{localStorage.setItem('promo2027closed','1')}catch(e){}b.remove()}})();</script>")
def render(path,title,desc,body,faq,lang="en",alternates=None):
    canonical=BASE+path
    faq_html=""
    schema={"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":canonical,"inLanguage":lang}
    if faq:
        faq_html=f"<section class='card'><h2>{FAQ_HEADINGS.get((lang or 'en')[:2],'Frequently asked questions')}</h2>"+"".join(
            f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q,a in faq)+"</section>"
        schema={"@context":"https://schema.org","@graph":[schema,
          {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,
           "acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]}
    lang2=(lang or "en")[:2]
    alt_map={hl:u for hl,u in (alternates or [])}
    from i18n_pages import CONTENT as _C, LANG_ORDER, HREFLANG, MATRIX_SLUG
    switcher="<span class='lang-switch'>"+" ".join(
        (f"<b>{l.upper()}</b>" if l==lang2 else f'<a href="{alt_map.get(HREFLANG[l], "/"+l+"/" if l!="en" else "/")}">{l.upper()}</a>')
        for l in LANG_ORDER)+"</span>"
    if lang2 in _C:
        c=_C[lang2]; nv=c["nav"]
        nav_items=[(nv["chart"],f"/{lang2}/"),(nv["types"],f"/{lang2}/types/"),
                   (nv["compat"],f"/{lang2}/compat/"),(nv["matrix"],f"/{lang2}/{MATRIX_SLUG[lang2]}/"),
                   (nv["guide"],f"/{lang2}/guide/"),(nv["pricing"],f"/{lang2}/pricing/")]
        brand_href=f"/{lang2}/"
        ft=c["footer"]
        footer_cols=f"""<div><b>{ft['tools']}</b><a href="/{lang2}/">{ft['free_chart']}</a><a href="/{lang2}/compat/">{ft['compat']}</a><a href="/{lang2}/{MATRIX_SLUG[lang2]}/">{ft['matrix']}</a><a href="/{lang2}/pricing/">{ft['pricing']}</a></div>
<div><b>{ft['guides']}</b><a href="/{lang2}/guide/">{ft['guide']}</a><a href="/{lang2}/types/">{ft['types']}</a></div>
<div><b>{ft['about']}</b><a href="/account/">{ft['account']}</a><a href="/refund/">{ft['refund']}</a><a href="/privacy/">{ft['privacy']}</a><a href="/terms/">{ft['terms']}</a></div>"""
        contact_label=ft["contact"]; fine_text=ft["fine"]
    else:
        nav_items=NAV; brand_href="/"; footer_cols=None
        contact_label="Contact"; fine_text="Human Design is a contemplative self-reflection system, not a science and not medical, psychological or financial advice. Your birth data is calculated in your browser and never uploaded."
    nav="".join(f'<a href="{u}">{n}</a>' for n,u in nav_items)
    alt_html="".join(f'<link rel="alternate" hreflang="{hl}" href="{BASE}{u}">' for hl,u in (alternates or []))
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">{'<meta name="robots" content="noindex,follow">' if path in ("/account/","/404/") else ""}
{'' if path=="/404/" else f'<link rel="canonical" href="{canonical}">'}{alt_html}<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/og-image.png"><meta property="og:image:alt" content="Free Human Design Chart Calculator — type, strategy, authority, profile">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{BASE}/og-image.png">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}');
(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y)}})(window,document,"clarity","script","{CLARITY}");</script>
<script type="application/ld+json">{json.dumps(schema)}</script>
<link rel="stylesheet" href="/style.css?v=20261229promo"></head><body>
{promo_bar(path,lang2)}<header><a class="brand" href="{brand_href}">Human Design Chart</a><nav>{nav}{switcher}<span id="auth-slot"></span></nav></header>
<main>{body}{faq_html}</main>
<footer><div class="cols">{footer_cols if footer_cols else """
<div><b>Tools</b><a href="/">Free chart calculator</a><a href="/relationships/">Relationship reports</a><a href="/parent-child/">Parent–Child</a><a href="/couple/">Couple</a><a href="/business-partner/">Business Partner</a><a href="/compatibility/">Compatibility</a><a href="/transits/">Transits today</a><a href="/no-email-generator/">No-email chart</a><a href="/unknown-birth-time/">Unknown birth time checker</a><a href="/matrix-of-destiny-calculator/">Matrix of Destiny calculator</a><a href="/matrix-of-destiny-chart/">Matrix chart explained</a><a href="/matrix-destiny-compatibility/">Matrix compatibility</a><a href="/destiny-matrix-reading/">Destiny Matrix reading</a><a href="/arcana-calculator/">Arcana calculator</a><a href="/2027-arcana-calculator/">2027 arcana calculator</a><a href="/what-is-my-arcana/">What is my arcana?</a><a href="/arcana-number-calculator/">Arcana number calculator</a><a href="/es/calculadora-de-arcanos/">Calculadora de arcanos (ES)</a><a href="/pt/calculadora-de-arcanos/">Calculadora de arcanos (PT)</a><a href="/es/matriz-del-destino/">Matriz del Destino (ES)</a><a href="/pt/matriz-do-destino/">Matriz do Destino (PT)</a><a href="/pricing/">Pricing</a></div>
<div><b>Free guides</b><a href="/what-is-human-design/">What is Human Design?</a><a href="/types/">Types</a><a href="/profiles/">Profiles</a><a href="/authorities/">Inner authority</a><a href="/centers/">Centers</a><a href="/how-to-read-human-design-chart/">How to read a chart</a><a href="/human-design-chart-explained/">Chart explained</a><a href="/human-design-type-test/">Type test</a><a href="/human-design-energy-types/">Energy types</a><a href="/celebrity-human-design-chart/">Celebrity charts</a><a href="/human-design-compatibility-chart/">Compatibility chart</a><a href="/gates/">64 Gates</a><a href="/channels/">36 Channels</a><a href="/library/">Library</a><a href="/career-blueprint/">Career by type</a><a href="/compare/mbti/">Human Design vs MBTI</a><a href="/compare/astrology/">Human Design vs Astrology</a><a href="/tarot-birth-card-calculator/">Tarot birth card calculator</a><a href="/2027-tarot-card-of-the-year/">2027 tarot card of the year</a><a href="/rave-new-year-2027/">Rave New Year 2027</a><a href="/blog/">Blog</a></div>
<div><b>About</b><a href="/about/">About &amp; method</a><a href="/contact/">Contact</a><a href="/account/">Account</a><a href="/refund/">Refund Policy</a><a href="/privacy/">Privacy Policy</a><a href="/terms/">Terms of Service</a></div>
"""}</div>
<p class="lang-links"><a href="/">English</a> · <a href="/es/">Español</a> · <a href="/pt/">Português</a> · <a href="/de/">Deutsch</a> · <a href="/fr/">Français</a> · <a href="/it/">Italiano</a> · <a href="/nl/">Nederlands</a> · <a href="/pl/">Polski</a></p>
<p>{contact_label}: <a href="mailto:hello@humandesignchart.online">hello@humandesignchart.online</a></p>
<p class="fine">{fine_text}</p>
</footer><script src="/hd.js"></script><script src="/app.js"></script><script src="/account.js"></script></body></html>"""
FORM="""<form id="chart-form" class="tool">
<label>Birth date <input type="date" id="bdate" required></label>
<label>Birth time <input type="time" id="btime" value="12:00"></label>
<label>Birth place timezone <select id="btz">
<option value="-8">Los Angeles (UTC-8)</option><option value="-7">Denver / Phoenix (UTC-7)</option>
<option value="-6">Chicago / Mexico City (UTC-6)</option><option value="-5" selected>New York / Toronto (UTC-5)</option>
<option value="-4">Atlantic / Santiago (UTC-4)</option><option value="-3">São Paulo / Buenos Aires (UTC-3)</option>
<option value="0">London / Lisbon (UTC+0)</option><option value="1">Berlin / Paris / Madrid (UTC+1)</option>
<option value="2">Athens / Cairo / Johannesburg (UTC+2)</option><option value="3">Moscow / Istanbul / Riyadh (UTC+3)</option>
<option value="4">Dubai (UTC+4)</option><option value="5.5">India (UTC+5:30)</option>
<option value="7">Bangkok / Jakarta (UTC+7)</option><option value="8">Beijing / Singapore / Perth (UTC+8)</option>
<option value="9">Tokyo / Seoul (UTC+9)</option><option value="10">Sydney (UTC+10)</option>
<option value="12">Auckland (UTC+12)</option></select></label>
<label class="check"><input type="checkbox" id="notime"> I don't know my birth time (uses noon — type may change near boundaries)</label>
<button type="submit">Get my free chart</button>
<p class="fine">Free · no sign-up · no email · calculated locally in your browser. If you were born during daylight saving time, pick the offset that was in effect (e.g. New York summer = UTC-4).</p>
</form><div id="result" aria-live="polite"></div>"""
REL_CARDS="""<div class="rel-grid">
<a class="rel-card" href="/parent-child/"><span class="rel-tag">Parent–Child Connection</span><b>Parent &amp; Child</b><span>Why your child reacts the way they do — and how to guide them by their design, not against it.</span><em>Free preview · Full report $9.90</em><span class="rel-cta">Start free preview →</span></a>
<a class="rel-card" href="/couple/"><span class="rel-tag">Romantic Resonance</span><b>Couple Compatibility</b><span>Your electromagnetic channels, friction points and how each of you is designed to decide together.</span><em>Free preview · Full report $9.90</em><span class="rel-cta">Start free preview →</span></a>
<a class="rel-card" href="/business-partner/"><span class="rel-tag">Business Synergy</span><b>Business Partners</b><span>Who should decide, who should sell, who should build — role fit and money themes between partners.</span><em>Free preview · Full report $9.90</em><span class="rel-cta">Start free preview →</span></a>
</div>"""
# HOME
type_cards="".join(f'<a class="tile" href="/types/{k}/"><b>{esc(v["name"])}</b><span>{esc(v["share"])} · {esc(v["strategy"])}</span></a>' for k,v in TYPES.items())
add("/","Free Human Design Chart Calculator — No Email Needed",
 "Free Human Design chart calculator: type, strategy, authority, profile, centers, channels and gates. No email or sign-up — calculated instantly in your browser.",
 f"""<section class="hero"><div class="hero-copy">
<p class="eyebrow">Free · No email · Instant bodygraph</p>
<h1>Free Human Design<br>Chart Calculator</h1>
<p class="lede">Enter your birth date, time and place to get your full bodygraph — type, strategy, inner authority, profile, centers, channels and gates. Free, no email, nothing uploaded.</p>
<ul class="hero-points"><li>Full chart, not a teaser</li><li>Calculated in your browser</li><li>Then explore relationship reports</li></ul>
</div><div class="hero-tool">{FORM}</div></section>
<section class="rel-section rel-grand"><p class="eyebrow">★ Our signature relationship tests</p><h2>Two charts together create a third dynamic</h2>
<p class="lede">Your own chart is only half the story. Put two charts together and you can see exactly where you spark, where you clash, and where one of you keeps conditioning the other — as a parent, as a couple, or as business partners. These are the three relationship tests our readers come back for: run the free preview in two minutes, then unlock the full written report for $9.90 one-time (unlimited with Pro).</p>
{REL_CARDS}
<p class="rel-note">Free preview shows your electromagnetic, compromise and dominance channels — no email, no account. Full report $9.90 each · Pro includes unlimited reports.</p></section>
<section class="card"><h2>What you get, free</h2><p>Your <a href="/types/">type</a> and strategy, <a href="/authorities/">inner authority</a>, <a href="/profiles/">profile</a>, definition, all nine <a href="/centers/">centers</a> (defined or open), every defined <a href="/channels/">channel</a>, and your 26 personality and design <a href="/gates/">gate</a> activations. Most calculators hide half of this behind an email form; here the whole chart is the free product, and paid plans only add interpretation.</p></section>
<section><h2>The five Human Design types</h2><div class="grid">{type_cards}</div>
<p>Your type is the first thing a human design chart reveals, and for many people it is the moment something clicks: the tiredness that was never laziness, the waiting that was never passivity, the urge to start things that was never impatience. Type is set by which centers are defined — above all whether the Sacral center is defined, and whether a motor connects to the Throat. Each type comes with a strategy, a practical way of engaging with work, love and invitations so that life meets less resistance, and a signature feeling that tells you it is working: satisfaction, peace, success or surprise. The opposite feeling — frustration, anger, bitterness, disappointment — is not a character flaw; it is feedback that you are pushing against your own wiring. Read your type below, then check it against your own chart rather than a quiz result.</p>
<h3>Generator human design chart: strategy to respond</h3>
<p><a href="/types/generator/">Generators</a> have a defined Sacral center and sustainable life-force energy — when the work is right. Their strategy is to respond: wait for something real to react to, then let the sacral yes or no decide before the mind writes a pros-and-cons list. A Generator who commits from mental pressure instead of sacral response usually ends up exhausted in a job, project or relationship that looked correct on paper. Satisfaction is the tell; chronic frustration usually means energy is being spent on the wrong thing, not that more effort is needed.</p>
<h3>Manifesting Generator chart: respond, then move fast</h3>
<p><a href="/types/manifesting-generator/">Manifesting Generators</a> share the sacral engine but also have a motor connected to the Throat, so once they respond they can move quickly and skip steps others cannot. The trap is speed without response: initiating from impatience, then having to backtrack. If you are torn between Generator and Manifesting Generator, the difference is wiring, not personality — our <a href="/human-design-type-test/">type test</a> and <a href="/human-design-energy-types/">energy types guide</a> walk through how to tell them apart in a real bodygraph.</p>
<h3>Projector human design chart: wait for recognition</h3>
<p><a href="/types/projector/">Projectors</a> have no defined Sacral and are designed to guide energy rather than supply it. Their strategy is to wait for recognition and invitation before sharing guidance, especially in work and love. That waiting is not doing nothing; it is studying systems, being visible for what you see, and letting the right people ask. Projectors who push unsolicited advice often meet resistance and bitterness, while recognised Projectors become the person everyone quietly consults before deciding.</p>
<h3>Manifestor chart: inform before you initiate</h3>
<p><a href="/types/manifestor/">Manifestors</a> are the initiators: a motor reaches the Throat without sacral definition, so they can start things without waiting for a response or an invitation. Their strategy is to inform the people affected before acting. Informing is not asking permission — it removes the resistance and suspicion that otherwise gathers around a Manifestor's closed, impactful aura. Peace, not applause, is the signature that the informing worked.</p>
<h3>Reflector chart: wait a full lunar cycle</h3>
<p><a href="/types/reflector/">Reflectors</a>, about one percent of people, have all nine centers open and sample the health of their environment like a mirror. Their strategy for major decisions is to wait through a lunar cycle, roughly 28 days, talking it through in different places and moods before committing. Surprise is the signature; a Reflector who feels chronically disappointed usually needs a different environment before they need a different self.</p></section>
<section class="card"><h2>How to read your human design chart in the right order</h2>
<p>A bodygraph can look overwhelming — nine shapes, dozens of numbers, red and black columns — so order matters more than detail. Start with <a href="/types/">type and strategy</a>: how your energy is meant to engage. Next, <a href="/authorities/">inner authority</a>: how you are meant to decide, which changes daily life more than any single gate. Third, <a href="/profiles/">profile</a>: how you learn and the role other people keep casting you in. Only then look at <a href="/centers/">defined and open centers</a>, where conditioning lives, and finally at <a href="/channels/">channels</a> and <a href="/gates/">gates</a> for your specific themes. People who start with gates collect trivia about themselves; people who start with strategy and authority get an experiment they can actually run for a month. Our step-by-step <a href="/how-to-read-human-design-chart/">chart reading guide</a> and <a href="/human-design-chart-explained/">chart explained</a> page follow exactly that order, and <a href="/what-is-human-design/">what Human Design is</a> covers where the system came from if you want the background first.</p>
<h3>Personality and design: the black and red sides</h3>
<p>Every human design chart is calculated twice. The personality side uses planetary positions at your birth moment; the design side uses positions from about 88 degrees of solar arc earlier, roughly three months before birth. Black activations tend to feel conscious and familiar — traits you would claim as yours. Red activations run underneath: other people often spot them in you before you do, which is why a partner or parent sometimes recognises your chart faster than you do. Neither side is the real you; the tension and cooperation between them is the chart.</p>
<h3>Definition: single, split, triple and quadruple</h3>
<p>Definition describes how your defined centers connect. Single definition means all defined centers link into one circuit, so processing feels self-contained. Split definition means two separate areas that look for a bridge — often another person or a transit — which can explain why you think more clearly around certain people. Triple and quadruple splits need variety and movement between groups rather than one person to complete them. Definition is context, not rank: no split is broken, and no single definition is more whole.</p></section>
<section class="card"><h2>Human Design profiles: the 12 line combinations</h2>
<p>Your profile comes from the lines of your personality and design Suns — two numbers such as 1/3, 2/4 or 5/1 — and it describes how you learn, how you relate, and the costume other people see before they know you. Line 1 investigates until it feels secure; line 2 needs solitude and gets called out for natural talent; line 3 learns by trial, error and bumping into life; line 4 works through friendship and networks; line 5 carries projections and practical, universalising solutions; line 6 lives in three phases, from experimenter to role model. So a <a href="/profiles/1-3/">1/3 profile</a> researches deeply and then tests everything personally, a <a href="/profiles/2-4/">2/4</a> recharges alone but is found through community, a <a href="/profiles/3-5/">3/5</a> turns mistakes into advice others can use, a <a href="/profiles/4-6/">4/6</a> influences through close bonds while maturing into an example, a <a href="/profiles/5-1/">5/1</a> is expected to solve problems and needs a solid foundation before it can, and a <a href="/profiles/6-2/">6/2</a> withdraws to observe before stepping forward as a role model. Browse <a href="/profiles/">all 12 profiles</a> once your chart shows yours — profile explains why two people with the same type can live it so differently.</p></section>
<section class="card"><h2>Inner authority: how your chart says to decide</h2>
<p>If type is the engine, authority is the steering. It is determined by which centers are defined, in a fixed priority order, and it replaces the idea that good decisions come from thinking harder. Most people arrive here after years of deciding from pressure, guilt or other people's urgency; authority gives a slower, more personal signal to trust instead.</p>
<h3>Emotional authority: no truth in the now</h3>
<p>With a defined Solar Plexus, <a href="/authorities/emotional/">emotional authority</a> means riding the wave: the same decision feels different at the top, middle and bottom of your mood, and clarity arrives over time rather than in the moment. Sleeping on big decisions is not indecision here — it is the method.</p>
<h3>Sacral and splenic authority: body signals in the moment</h3>
<p><a href="/authorities/sacral/">Sacral authority</a> answers in the now with a gut yes or no to a specific question, best heard as a sound or a pull of energy rather than a sentence. <a href="/authorities/splenic/">Splenic authority</a> is quieter: a one-time intuitive hit about health, safety and timing that rarely repeats itself, so it rewards people who act on the first whisper instead of demanding proof.</p>
<h3>Ego, self-projected, mental and lunar authority</h3>
<p><a href="/authorities/ego/">Ego authority</a> decides from willpower and what the heart genuinely wants to commit to. <a href="/authorities/self-projected/">Self-projected authority</a> hears truth by talking it out and listening to its own voice. <a href="/authorities/mental/">Mental authority</a> has no inner signal and decides by environment and sounding boards over time, while <a href="/authorities/lunar/">lunar authority</a> belongs to Reflectors and uses the 28-day cycle. See <a href="/authorities/">all seven authorities</a> side by side.</p></section>
<section class="card"><h2>Centers, channels and gates: where conditioning hides</h2>
<p>The nine <a href="/centers/">centers</a> — Head, Ajna, Throat, G, Heart, Solar Plexus, Sacral, Spleen and Root — are coloured in when a complete <a href="/channels/">channel</a> connects them. Defined centers are consistent in you; open centers take in and amplify other people, which is both a gift for reading a room and the place where you absorb pressure that is not yours: an open Head trying to answer everyone else's questions, an open Heart trying to prove its worth, an open Root rushing to be free of stress. The 64 <a href="/gates/">gates</a>, drawn from the I Ching hexagrams, are the specific themes inside each center; a gate without its partner is a hanging gate, a consistent trait that looks for completion in other people — one reason certain partners feel magnetic. Read gates last and lightly: they flavour the chart, but strategy and authority run it.</p></section>
<section class="card"><h2>Unknown birth time? Do not just guess noon</h2>
<p>The most common reason a human design chart feels wrong is not the system — it is an approximate birth time. Exact time matters most near gate and line boundaries: an hour either way can move a Sun line, change a profile, or occasionally flip a type or authority, while on other days the whole day produces the same chart. Guessing noon hides which situation you are in. Our <a href="/unknown-birth-time/">unknown birth time checker</a> scans your entire birth day every ten minutes and shows whether your type, profile and authority hold across all of it, or change at a specific hour — so you know what you can trust, what to verify against a birth certificate or hospital record, and which questions to ask family. The same care applies to timezone: if you were born during daylight saving time, choose the offset that was actually in effect, because a one-hour error is still an error even when the date is right.</p></section>
<section class="card"><h2>Free chart, paid interpretation: what actually costs money</h2>
<p>The full human design chart on this page is free — type, strategy, authority, profile, definition, centers, channels and all 26 activations — with no email wall and nothing uploaded, because the calculation runs in your browser. Money only enters when you want written interpretation of how the pieces combine: a single full report is $9.90 one-time, or Pro is $6.99/month or $49/year for unlimited reports while active, including the <a href="/parent-child/">parent–child</a>, <a href="/couple/">couple</a> and <a href="/business-partner/">business partner</a> relationship reports. Comparing two people first? The free <a href="/compatibility/">compatibility calculator</a> and <a href="/human-design-compatibility-chart/">compatibility chart guide</a> show electromagnetic, compromise and dominance channels before you spend anything. Full details are on the <a href="/pricing/">pricing page</a>, and curious readers can also see <a href="/celebrity-human-design-chart/">celebrity charts</a> or compare systems in <a href="/compare/mbti/">Human Design vs MBTI</a> and <a href="/compare/astrology/">Human Design vs astrology</a>.</p>
<p>New to all of this? Start with <a href="/what-is-human-design/">what Human Design is</a>, run your chart above, then read <a href="/how-to-read-human-design-chart/">how to read it</a> in order: type first, authority second, profile third, details last. Treat the first month as an experiment, not a verdict — notice where following your strategy costs less energy, and where ignoring it reliably costs more. That lived evidence matters more than any label on the page.</p></section>""",
 [("Is this Human Design chart really free?","Yes. The full chart — type, authority, profile, centers, channels and gates — is free with no email or account. Paid plans add written interpretation, saved charts and transit tracking."),
  ("What do I need to calculate my Human Design chart?","Your birth date, birth time and birth place timezone. The date sets the planetary positions, the time fine-tunes gate and line boundaries, and the timezone converts local time to the universal time the calculation uses."),
  ("Do I need my exact birth time?","Exact time matters most near gate boundaries. If you do not know it, do not just guess noon: our unknown birth time checker scans your whole birth day every 10 minutes and shows whether your type, profile and authority actually hold across it, or flip at a specific hour."),
  ("What if I was born during daylight saving time?","Pick the UTC offset that was in effect when you were born — for example New York in summer is UTC-4, not UTC-5. A one-hour offset error can shift activations near a boundary even when your birth time is exact."),
  ("How is a Human Design chart calculated?","Planetary positions at your birth (personality) and about 88 degrees of solar arc earlier (design) are mapped onto 64 gates in nine centers. Completed channels define centers, and the pattern of defined centers sets your type, strategy and inner authority."),
  ("What is the difference between type, profile and authority?","Type and strategy describe how your energy engages with life, profile describes how you learn and the role you play, and inner authority describes how you make decisions. Read them in that order before gates and channels."),
  ("Can my Human Design type change over time?","No. Type, profile and authority are fixed by your birth data. What changes is how conditioned or deconditioned you are in living them, plus transits that temporarily activate other gates."),
  ("How much does a full report cost?","A single full report is $9.90 one-time with no auto-renewal. Pro is $6.99/month or $49/year for unlimited full reports while your plan is active. The chart itself and relationship previews stay free."),
  ("Is my birth data stored?","No. The calculation runs entirely in your browser; nothing is sent to a server.")])
# WHAT IS / READING
add("/what-is-human-design/","What Is Human Design? A Plain-English Guide",
 "What Human Design is, where it came from, and how type, strategy, authority and profile fit together — explained without jargon.",
 """<h1>What Is Human Design?</h1><p class="lede">Human Design is a self-reflection system that combines elements of astrology, the I Ching, Kabbalah and the chakra system into one chart called a bodygraph.</p>
<section class="card"><h2>The short version</h2><p>Your chart is calculated from the positions of the Sun, Moon and planets at your birth (the personality side) and about 88 degrees of solar arc earlier (the design side). Those positions activate 64 gates arranged in nine centers. Gates that connect into channels define centers, and the pattern of defined centers determines your type and inner authority.</p>
<p>It was introduced by Ra Uru Hu in 1987. Treat it as an experiment in decision-making rather than a belief system: the practical core is two ideas — a strategy for engaging with life, and an inner authority for making decisions.</p></section>
<section class="card"><h2>The four things to learn first</h2><ol>
<li><a href="/types/">Type and strategy</a> — how your energy is designed to engage.</li>
<li><a href="/authorities/">Inner authority</a> — how you are designed to decide.</li>
<li><a href="/profiles/">Profile</a> — the role you tend to play, from your Sun lines.</li>
<li><a href="/centers/">Centers</a> — where you are consistent, and where you take in and amplify others.</li></ol>
<p>Then explore the <a href="/gates/">64 gates</a> and <a href="/channels/">36 channels</a> for detail.</p></section>
<p><a class="cta" href="/">Calculate your free chart</a></p>""",
 [("Is Human Design scientific?","No. It is a contemplative framework, not a validated science. Many people use it as a structured way to notice their own decision patterns."),
  ("How is Human Design different from astrology?","Both start from planetary positions, but Human Design maps them onto 64 I Ching gates and nine centers, and focuses on type, strategy and decision authority rather than signs and houses. See our comparison page.")])
add("/chart-reading/","Human Design Chart Reading: How to Read Your Bodygraph",
 "How to read a Human Design chart in the right order — type, strategy, authority, profile, centers, channels and gates — with a free calculator.",
 """<h1>Human Design Chart Reading</h1><p class="lede">A good chart reading follows an order. Details only make sense after the foundations.</p>
<section class="card"><h2>Read in this order</h2><ol>
<li><b>Type and strategy.</b> This is the operating system: how you engage so life meets less resistance.</li>
<li><b>Inner authority.</b> Your decision process. This single piece changes daily life more than any gate.</li>
<li><b>Profile.</b> Your learning style and the role others project onto you.</li>
<li><b>Defined and open centers.</b> Consistency versus conditioning — where you amplify other people.</li>
<li><b>Channels and gates.</b> Your specific themes and gifts, read last and lightly.</li></ol></section>
<section class="card"><h2>Free reading vs paid report</h2><p>The free chart on this site gives you every structural element. A paid report interprets how they combine in work, relationships and decisions. If you only do one thing, experiment with your strategy and authority for a month before buying anything.</p>
<p><a class="cta" href="/">Get your free chart</a> · <a href="/pricing/">See report and plan options</a></p></section>""",
 [("What does a Human Design reading include?","A complete reading covers type, strategy, authority, profile, definition, centers, channels, gates and incarnation cross, applied to work, relationships and decisions."),
  ("How much does a Human Design chart reading cost?","Charts are free here. Written reports on the market run about $10–$50; our plans are listed on the pricing page.")])
# TYPES
add("/types/","Human Design Types: Generator, Projector, Manifestor & More",
 "The five Human Design types — Generator, Manifesting Generator, Manifestor, Projector, Reflector — strategy, signature and share of population.",
 "<h1>Human Design Types</h1><p class='lede'>Your type is set by which centers are defined. It gives you a strategy: the way you are designed to engage with life.</p><div class='grid'>"+type_cards+"</div><p><a class='cta' href='/human-design-type-test/'>Take the free type test</a> · <a href='/human-design-energy-types/'>Energy types explained</a></p>",
 [("What are the 5 Human Design types?","Generator, Manifesting Generator, Manifestor, Projector and Reflector."),
  ("Which Human Design type is rarest?","The Reflector, about 1% of people, with all nine centers open.")])
for k,v in TYPES.items():
    add(f"/types/{k}/",f"Human Design {v['name']}: Strategy & Strengths",
     f"{v['name']} ({v['share'].lower()}): strategy {v['strategy'].lower()}, signature {v['signature'].lower()}. Strengths, pitfalls, work, relationships.",
     f"""<h1>Human Design {esc(v['name'])}</h1><p class="lede">{esc(v['summary'])}</p>
<div class="facts"><div><b>Share</b>{esc(v['share'])}</div><div><b>Strategy</b>{esc(v['strategy'])}</div>
<div><b>Signature</b>{esc(v['signature'])}</div><div><b>Not-self</b>{esc(v['not_self'])}</div><div><b>Aura</b>{esc(v['aura'])}</div></div>
<section class="card"><h2>Strengths</h2><ul>{''.join(f'<li>{esc(s)}</li>' for s in v['strengths'])}</ul>
<h2>Common pitfalls</h2><ul>{''.join(f'<li>{esc(s)}</li>' for s in v['pitfalls'])}</ul></section>
<section class="card"><h2>At work</h2><p>{esc(v['work'])}</p><h2>In relationships</h2><p>{esc(v['relationships'])}</p></section>
<p><a class="cta" href="/">Check if this is your type — free</a> · <a href="/types/">All five types</a> · <a href="/authorities/">Find your authority</a></p>""",v['faq'])
# PROFILES
prof_cards="".join(f'<a class="tile" href="/profiles/{slug_profile(k)}/"><b>{k} {esc(v["name"])}</b></a>' for k,v in PROFILES.items())
add("/profiles/","Human Design Profiles: All 12 Lines Explained",
 "All 12 Human Design profiles (1/3 to 6/3) explained: what each line pair means for learning, work and relationships.",
 "<h1>Human Design Profiles</h1><p class='lede'>Your profile comes from the lines of your personality and design Suns. It describes how you learn and the role you play.</p><div class='grid'>"+prof_cards+"</div><p><a class='cta' href='/'>Find your profile — free chart</a></p>",
 [("What is a Human Design profile?","A pair of lines (1–6) from your two Sun activations, describing your learning style and life role."),
  ("How many profiles are there?","Twelve: 1/3, 1/4, 2/4, 2/5, 3/5, 3/6, 4/6, 4/1, 5/1, 5/2, 6/2 and 6/3.")])
for k,v in PROFILES.items():
    add(f"/profiles/{slug_profile(k)}/",f"Human Design Profile {k} — {v['name']}",
     f"Profile {k} ({v['name']}) in Human Design: strengths, pitfalls and how this line pair learns, works and relates.",
     f"""<h1>Profile {k}: {esc(v['name'])}</h1><p class="lede">{esc(v['summary'])}</p>
<section class="card"><h2>Strengths</h2><ul>{''.join(f'<li>{esc(s)}</li>' for s in v['strengths'])}</ul>
<h2>Watch out for</h2><ul>{''.join(f'<li>{esc(s)}</li>' for s in v['pitfalls'])}</ul></section>
<p><a class="cta" href="/">Find your profile — free</a> · <a href="/profiles/">All 12 profiles</a></p>""",v['faq'])
# AUTHORITIES
auth_cards="".join(f'<a class="tile" href="/authorities/{k}/"><b>{esc(v["name"])}</b></a>' for k,v in AUTHORITIES.items())
add("/authorities/","Human Design Inner Authority: All 7 Decision Styles",
 "The seven Human Design inner authorities explained — Emotional, Sacral, Splenic, Ego, Self-Projected, Mental and Lunar — and how each one decides.",
 "<h1>Human Design Inner Authority</h1><p class='lede'>Authority is your built-in decision process. It is determined by which centers are defined, in a fixed priority order.</p><div class='grid'>"+auth_cards+"</div><p><a class='cta' href='/'>Find your authority — free chart</a></p>",
 [("What is inner authority in Human Design?","The center that gives your most reliable decisions, determined by your defined centers in priority order."),
  ("Which authority is most common?","Emotional authority, in roughly half of all charts.")])
for k,v in AUTHORITIES.items():
    add(f"/authorities/{k}/",f"{v['name']} in Human Design: How to Decide",
     f"How {v['name'].lower()} works in Human Design: the decision process step by step, and the mistakes to avoid.",
     f"""<h1>{esc(v['name'])}</h1><p class="lede">{esc(v['summary'])}</p>
<section class="card"><h2>How to decide with {esc(v['name'].lower())}</h2><ol>{''.join(f'<li>{esc(s)}</li>' for s in v['how'])}</ol>
<h2>Common mistakes</h2><ul>{''.join(f'<li>{esc(s)}</li>' for s in v['pitfalls'])}</ul></section>
<p><a class="cta" href="/">Find your authority — free</a> · <a href="/authorities/">All authorities</a></p>""",v['faq'])
# CENTERS
cen_cards="".join(f'<a class="tile" href="/centers/{k}/"><b>{esc(v["name"])}</b><span>{esc(v["theme"])}</span></a>' for k,v in CENTERS.items())
add("/centers/","Human Design Centers: The 9 Energy Centers Explained",
 "The nine Human Design centers explained — Head, Ajna, Throat, G, Heart, Solar Plexus, Sacral, Spleen and Root — defined vs open.",
 "<h1>The 9 Human Design Centers</h1><p class='lede'>Defined centers are consistent in you. Open centers take in and amplify other people — and are where conditioning lives.</p><div class='grid'>"+cen_cards+"</div><p><a class='cta' href='/'>See your centers — free chart</a></p>",
 [("What does a defined center mean?","A center colored in by a complete channel; its energy is consistent and reliable in you."),
  ("What does an open center mean?","An undefined center where you absorb and amplify others, and where you are most conditionable.")])
for k,v in CENTERS.items():
    gates=" ".join(f'<a href="/gates/{g}/">Gate {g} {esc(GATES[g]["name"])}</a>' for g in CENTER_GATES[k])
    add(f"/centers/{k}/",f"{v['name']} in Human Design: Defined vs Open",
     f"The {v['name']} ({v['theme'].lower()}) in Human Design: what defined and open mean, its gates, and its not-self question.",
     f"""<h1>{esc(v['name'])}</h1><p class="lede">Theme: {esc(v['theme'])}.</p>
<section class="card"><h2>When defined</h2><p>{esc(v['defined'])}</p>
<h2>When open / undefined</h2><p>{esc(v['undefined'])}</p>
<p><b>Not-self question:</b> {esc(v['question'])}</p></section>
<section class="card"><h2>Gates in the {esc(v['name'])}</h2><p class="links">{gates}</p></section>
<p><a class="cta" href="/">See your chart — free</a> · <a href="/centers/">All centers</a></p>""",v['faq'])
# GATES
gate_cards="".join(f'<a class="tile" href="/gates/{g}/"><b>Gate {g}</b><span>{esc(GATES[g]["name"])} · {esc(CENTER_NAME[GATE_CENTER[g]])}</span></a>' for g in range(1,65))
add("/gates/","Human Design Gates: All 64 Gates Explained",
 "All 64 Human Design gates with names, centers and meanings — gift, shadow and the question each gate asks.",
 "<h1>The 64 Human Design Gates</h1><p class='lede'>Each gate is one hexagram of the I Ching, sitting in one of the nine centers. A gate alone is a theme; two gates make a channel.</p><div class='grid'>"+gate_cards+"</div><p><a class='cta' href='/'>See your gates — free chart</a></p>",
 [("How many gates are in Human Design?","64, matching the 64 hexagrams of the I Ching."),
  ("What does an activated gate mean?","A planet occupied that gate's slice of the zodiac at your birth or design moment, making its theme part of your chart.")])
chan_of={}
for (a,b),v in CHANNELS.items():
    chan_of.setdefault(a,[]).append((b,v)); chan_of.setdefault(b,[]).append((a,v))
MOTORS={'heart','solar-plexus','sacral','root'}
for g in range(1,65):
    v=GATES[g]; c=GATE_CENTER[g]; everyday,blocked,practice=GATE_EXTRA[g]
    chans="".join(f'<li><a href="/channels/{min(g,o)}-{max(g,o)}/">Channel {min(g,o)}–{max(g,o)} {esc(cv["name"])}</a> with Gate {o} {esc(GATES[o]["name"])} ({esc(CENTER_NAME[GATE_CENTER[o]])}) — {esc(cv["theme"])}</li>' for o,cv in chan_of.get(g,[]))
    partners=[o for o,_ in chan_of.get(g,[])]
    partner_txt=", ".join(f"Gate {o} {GATES[o]['name']}" for o in partners)
    lines="".join(f"<li><b>Line {i} ({name})</b> — {style}: with Gate {g} this line {how}, so the gift of {esc(v['gift'].lower())} shows up through that style rather than as a generic trait.</li>" for i,(name,style,how) in enumerate(LINE_THEMES,1))
    same_center=" ".join(f'<a href="/gates/{o}/">Gate {o} {esc(GATES[o]["name"])}</a>' for o in CENTER_GATES[c] if o!=g)
    prev_g, next_g = (64 if g==1 else g-1), (1 if g==64 else g+1)
    motor_note=(" Because the "+CENTER_NAME[c]+" is a motor center, this gate carries drive and energy, not just awareness — it pushes toward action and can fuel manifestation when it connects to the Throat.") if c in MOTORS else ""
    add(f"/gates/{g}/",(f"Human Design Gate {g}: {v['name']} — Meaning & Lines" if len(v['name'])<=22 else f"Human Design Gate {g}: {v['name']}"),
     f"Gate {g} ({v['name']}) in the {CENTER_NAME[c]}: meaning, six lines, gift, shadow, channel partner {partner_txt if len(partners)==1 else ', '.join('Gate '+str(o) for o in partners)}, hanging vs defined.",
     f"""<h1>Gate {g}: {esc(v['name'])}</h1><p class="lede">{esc(v['theme'])}</p>
<div class="facts"><div><b>Center</b><a href="/centers/{c}/">{esc(CENTER_NAME[c])}</a></div>
<div><b>Gift</b>{esc(v['gift'])}</div><div><b>Shadow</b>{esc(v['shadow'])}</div>
<div><b>Channel partner</b>{esc(partner_txt)}</div></div>
<section class="card"><h2>Gate {g} in everyday life</h2><p>{esc(everyday)}</p>
<h2>When Gate {g} is blocked or conditioned</h2><p>{esc(blocked)} The shadow side of this gate is {esc(v['shadow'].lower())} — it usually appears when you try to force the theme instead of letting your strategy and authority set the timing.</p>
<p><b>A small practice:</b> {esc(practice)}</p>
<p><b>The question Gate {g} asks:</b> {esc(v['question'])}</p></section>
<section class="card"><h2>Gate {g} in the {esc(CENTER_NAME[c])}</h2>
<p>Gate {g} sits in the <a href="/centers/{c}/">{esc(CENTER_NAME[c])}</a>, the center of {esc(CENTERS[c]['theme'].lower())}. That placement colours everything above: {esc(v['name'].lower())} here is not a free-floating trait but one specific way the {esc(CENTER_NAME[c])} does its job.{motor_note}</p>
<p>{esc(CENTERS[c]['defined'])}</p>
<p>When the {esc(CENTER_NAME[c])} is open in your chart but Gate {g} is activated, the theme is still consistently yours — a hanging gate in an open center is one of the most recognisable features of a chart — while the rest of the center stays variable and amplifies other people. {esc(CENTERS[c]['undefined'])}</p>
<p>Other gates in this center: <span class="links">{same_center}</span></p></section>
<section class="card"><h2>The six lines of Gate {g}</h2>
<p>Every gate is divided into six lines, and the line of your activation changes how {esc(v['name'].lower())} operates. Your Sun gates set your <a href="/profiles/">profile</a>, but any planet can activate Gate {g} in any line:</p>
<ul>{lines}</ul></section>
<section class="card"><h2>Reading Gate {g} in your chart</h2>
<p>If Gate {g} is activated but {esc(partner_txt)} is not, it works as a hanging gate: a consistent theme that looks for the other half in other people and transits, which is why this exact theme so often sparks in relationships. If the full channel is defined, the theme becomes a reliable part of how you operate and both centers are coloured in. Personality activations (black) are conscious; design activations (red) run underneath and are often more obvious to others than to you. Read gates last, after <a href="/types/">type</a> and <a href="/authorities/">authority</a> — a gate describes a theme, not a decision process.</p>
<h2>Channel</h2><ul>{chans}</ul></section>
<p><a class="cta" href="/">See if Gate {g} is in your chart — free</a> · <a href="/gates/">All 64 gates</a> · <a href="/gates/{prev_g}/">← Gate {prev_g} {esc(GATES[prev_g]['name'])}</a> · <a href="/gates/{next_g}/">Gate {next_g} {esc(GATES[next_g]['name'])} →</a></p>""",
     [(f"What does Gate {g} mean in Human Design?",v['theme']+" "+everyday),
      (f"Which center is Gate {g} in?",f"Gate {g} sits in the {CENTER_NAME[c]}, the center of {CENTERS[c]['theme'].lower()}. Its channel partner is {partner_txt}."),
      (f"What is the gift and shadow of Gate {g}?",f"Gift: {v['gift']}. Shadow: {v['shadow']}."),
      (f"What if I have Gate {g} but not its channel partner?",f"Then Gate {g} is a hanging gate: the theme of {v['name'].lower()} is consistent in you and looks for {partner_txt} in other people and transits to complete the channel.")])
# CHANNELS
chan_cards="".join(f'<a class="tile" href="/channels/{a}-{b}/"><b>{a}–{b} {esc(v["name"])}</b><span>{esc(CENTER_NAME[GATE_CENTER[a]])} → {esc(CENTER_NAME[GATE_CENTER[b]])}</span></a>' for (a,b),v in sorted(CHANNELS.items()))
add("/channels/","Human Design Channels: All 36 Channels Explained",
 "All 36 Human Design channels explained — the gate pairs that define centers and set your type.",
 "<h1>The 36 Human Design Channels</h1><p class='lede'>A channel forms when both of its gates are activated. Channels define centers, and defined centers set your type and authority.</p><div class='grid'>"+chan_cards+"</div><p><a class='cta' href='/'>See your channels — free chart</a></p>",
 [("How many channels are in Human Design?","36 channels connect the 64 gates across the nine centers."),
  ("What does a defined channel mean?","Both gates are activated, so the two centers it connects are defined and the theme is consistent in you.")])
for (a,b),v in sorted(CHANNELS.items()):
    ca,cb=GATE_CENTER[a],GATE_CENTER[b]
    circuit,circuit_for=CHANNEL_CIRCUIT[(a,b)]
    ea,eb=GATE_EXTRA[a],GATE_EXTRA[b]
    throat_note=""
    if "throat" in (ca,cb):
        other=cb if ca=="throat" else ca
        if other in MOTORS:
            throat_note=f"<p>This channel connects a motor center ({esc(CENTER_NAME[other])}) directly to the Throat, so it is a manifestation channel: energy reaches expression without waiting for another link. In a chart where this is the defining motor-to-throat connection, it contributes to Manifestor or Manifesting Generator mechanics, depending on whether the Sacral is defined.</p>"
        else:
            throat_note=f"<p>This channel gives the {esc(CENTER_NAME[other])} a voice through the Throat: what is processed there can be expressed consistently, in the style of the two gates, rather than only when someone else defines the Throat.</p>"
    sacral_note="<p>Because one end is the Sacral center, a defined "+f"{a}–{b}"+f" channel means Sacral definition — Generator or Manifesting Generator mechanics, with the strategy to respond before committing energy.</p>" if "sacral" in (ca,cb) else ""
    add(f"/channels/{a}-{b}/",f"Channel {a}–{b} {v['name']} — Human Design Meaning",
     f"Channel {a}–{b} ({v['name']}, {circuit} circuit) connects {CENTER_NAME[ca]} and {CENTER_NAME[cb]}: meaning, both gates, defined vs electromagnetic.",
     f"""<h1>Channel {a}–{b}: {esc(v['name'])}</h1><p class="lede">{esc(v['theme'])}</p>
<div class="facts"><div><b>Connects</b><a href="/centers/{ca}/">{esc(CENTER_NAME[ca])}</a> → <a href="/centers/{cb}/">{esc(CENTER_NAME[cb])}</a></div>
<div><b>Circuit</b>{esc(circuit)}</div><div><b>Gates</b>{a} {esc(GATES[a]['name'])} · {b} {esc(GATES[b]['name'])}</div></div>
<section class="card"><h2>How the two gates work together</h2><ul>
<li><a href="/gates/{a}/">Gate {a} {esc(GATES[a]['name'])}</a> — {esc(CENTER_NAME[ca])}. {esc(GATES[a]['theme'])} Its gift is {esc(GATES[a]['gift'].lower())}; its shadow is {esc(GATES[a]['shadow'].lower())}.</li>
<li><a href="/gates/{b}/">Gate {b} {esc(GATES[b]['name'])}</a> — {esc(CENTER_NAME[cb])}. {esc(GATES[b]['theme'])} Its gift is {esc(GATES[b]['gift'].lower())}; its shadow is {esc(GATES[b]['shadow'].lower())}.</li></ul>
<p>Neither gate alone does what the channel does. Gate {a} brings {esc(GATES[a]['gift'].lower())} from the {esc(CENTER_NAME[ca])}; Gate {b} answers with {esc(GATES[b]['gift'].lower())} from the {esc(CENTER_NAME[cb])}. Wired together, the theme of {esc(v['name'].lower())} runs as one consistent circuit instead of two separate hungers looking for completion.</p>
{throat_note}{sacral_note}</section>
<section class="card"><h2>Channel {a}–{b} in everyday life</h2>
<p>With this channel defined you may recognise both ends in yourself: {esc(ea[0])} And at the other end: {esc(eb[0])}</p>
<p>The friction version is just as specific. At the Gate {a} end: {esc(ea[1])} At the Gate {b} end: {esc(eb[1])} Noticing which end is misfiring is usually more useful than judging the whole channel.</p>
<p><b>Two small practices:</b> {esc(ea[2])} {esc(eb[2])}</p></section>
<section class="card"><h2>Circuit context: {esc(circuit)}</h2>
<p>Channel {a}–{b} belongs to the {esc(circuit)} circuit, the family of channels concerned with {esc(circuit_for)}. Circuit context explains the flavour of the channel: the same two centers connected by a different circuit would feel different in a room, in work and in relationships. When this channel is defined, both the {esc(CENTER_NAME[ca])} and {esc(CENTER_NAME[cb])} centers are coloured in, and this theme operates consistently rather than depending on who is around you. Defined centers in turn help set your <a href="/types/">type</a> and <a href="/authorities/">inner authority</a>, which is why channels are read after those foundations, not before.</p></section>
<section class="card"><h2>Defined, hanging, or electromagnetic?</h2>
<p><b>Defined in your chart:</b> both gates are activated (by any planets, personality or design), so {esc(v['name'].lower())} is a reliable part of your operating system. <b>One gate only:</b> you carry a hanging gate — Gate {a} without Gate {b}, or the reverse — and the theme looks for completion in other people. <b>Electromagnetic in a relationship:</b> you hold one gate and the other person holds the partner gate, so channel {a}–{b} switches on only when you are together; that is one of the strongest attraction-and-friction signatures in a <a href="/compatibility/">compatibility chart</a>. <b>Compromise:</b> one person has the full channel and the other only one gate, so the second person bends around a theme that is fixed in the first.</p></section>
<p><a class="cta" href="/">See your channels — free</a> · <a href="/channels/">All 36 channels</a> · <a href="/gates/{a}/">Gate {a}</a> · <a href="/gates/{b}/">Gate {b}</a></p>""",
     [(f"What is the {a}–{b} channel in Human Design?",v['theme']),
      (f"Which centers does channel {a}–{b} connect?",f"It connects the {CENTER_NAME[ca]} (Gate {a} {GATES[a]['name']}) and the {CENTER_NAME[cb]} (Gate {b} {GATES[b]['name']}), in the {circuit} circuit."),
      (f"What if I only have one gate of the {a}–{b} channel?",f"Then that gate is a hanging gate: its theme is consistent in you and looks for the partner gate in other people and transits. In a relationship where each person holds one gate, {a}–{b} becomes an electromagnetic channel.")])
# COMPATIBILITY
add("/compatibility/","Human Design Compatibility Calculator — Free, No Email",
 "Free Human Design compatibility: compare two charts, see electromagnetic channels, dominance and compromise themes. No email, calculated in your browser.",
 f"""<h1>Human Design Compatibility</h1><p class="lede">Enter two birth dates to see how your charts connect: electromagnetic channels (each holds one gate), dominance (one defines what the other lacks) and shared themes.</p>
<form id="compat-form" class="tool">
<fieldset><legend>Person A</legend><label>Birth date <input type="date" id="adate" required></label>
<label>Birth time <input type="time" id="atime" value="12:00"></label>
<label>Timezone offset (hours from UTC) <input type="number" id="atz" value="-5" step="0.5" min="-12" max="14"></label></fieldset>
<fieldset><legend>Person B</legend><label>Birth date <input type="date" id="bdate2" required></label>
<label>Birth time <input type="time" id="btime2" value="12:00"></label>
<label>Timezone offset (hours from UTC) <input type="number" id="btz2" value="-5" step="0.5" min="-12" max="14"></label></fieldset>
<button type="submit">Compare charts — free</button>
<p class="fine">Calculated locally. Nothing is uploaded.</p></form><div id="compat-result" aria-live="polite"></div>
<section class="rel-section"><h2>Go deeper: relationship reports</h2>{REL_CARDS}</section>
<section class="card"><h2>How to read compatibility</h2><p>Electromagnetic channels create attraction and friction in equal measure — together you complete a circuit neither has alone. Dominance themes are where one person consistently defines a center the other experiences as variable. No combination is 'good' or 'bad'; the useful question is whether each person can follow their own strategy and authority inside the relationship.</p></section>""",
 [("Which Human Design types are most compatible?","There is no best pairing. Compatibility depends more on each person living their strategy and authority than on type combinations."),
  ("What is an electromagnetic channel?","A channel where each person holds one of the two gates, so the connection only exists when you are together.")])

# RELATIONSHIP REPORTS (restored from old synastry suite: Romantic Resonance / Parent-Child Connection / Business Synergy, $9.90)
def rel_form(a_label,b_label,cta):
    tz_opts="".join(f'<option value="{v}"{" selected" if v==-5 else ""}>{n} (UTC{v:+g})</option>' for v,n in [(-8,"Los Angeles"),(-7,"Denver"),(-6,"Chicago"),(-5,"New York"),(-4,"Atlantic"),(-3,"São Paulo"),(0,"London"),(1,"Berlin / Paris"),(2,"Athens"),(3,"Istanbul"),(4,"Dubai"),(5.5,"India"),(7,"Bangkok"),(8,"Beijing / Singapore"),(9,"Tokyo"),(10,"Sydney"),(12,"Auckland")])
    def person(prefix,label):
        return f"""<fieldset><legend>{label}</legend>
<label>Birth date <input type="date" id="{prefix}date" required></label>
<label>Birth time <input type="time" id="{prefix}time" value="12:00"></label>
<label>Birth place timezone <select id="{prefix}tz">{tz_opts}</select></label></fieldset>"""
    return f"""<form class="tool rel-form" data-a="{a_label}" data-b="{b_label}">
{person("ra",a_label)}{person("rb",b_label)}
<button type="submit">{cta}</button>
<p class="fine">Free preview · no email · calculated locally in your browser. Unknown birth time? Leave noon — type is usually stable, fine detail may shift.</p>
</form><div class="rel-result" aria-live="polite"></div>"""
def locked(title,items,kind="personal"):
    lis="".join(f"<li>{i}</li>" for i in items)
    return f"""<section class="locked" data-report-kind="{kind}"><p class="eyebrow">Full report · $9.90 one-time</p>
<h2>{title}</h2><div class="locked-body"><ul>{lis}</ul></div>
<div class="buy-box"><p class="price">$9.90 <span>one-time, this report only · no auto-renewal</span></p>
<button data-buy="report" data-kind="{kind}">Unlock this report — $9.90</button>
<p class="fine">Or get <b>unlimited full reports</b> with Pro: $6.99/month or $49/year (best value) — cheaper than a second single report. <a href="/pricing/">Compare plans</a>. <span data-pay-note></span></p></div></section>"""
add("/relationships/","Human Design Relationship Reports — Couple & Family",
 "Human Design relationship synastry: parent–child, couple and business reports. Free connection preview; full report $9.90.",
 f"""<section class="hero hero-small"><div class="hero-copy"><p class="eyebrow">Relationship Synastry</p>
<h1>How Do Your<br>Charts Connect?</h1>
<p class="lede">Two charts together create a third dynamic. Pick your relationship, run the free preview, then unlock the full written report for $9.90.</p></div></section>
<section class="rel-section">{REL_CARDS}</section>
<section class="card"><h2>What the free preview shows</h2><p>Both types and profiles, your connection themes — electromagnetic channels (each holds one gate), compromise channels (one defines what the other only touches), dominance themes and shared channels — plus which centers switch on when you are together.</p>
<p>Prefer a plain side-by-side? Use the free <a href="/compatibility/">compatibility calculator</a>.</p></section>""",
 [("How much is a relationship report?","$9.90 one-time per report, or included in the Yearly plan ($49/year). You sign in with Google, pay once, and the report unlocks on your account."),
  ("What is Human Design synastry?","Comparing two bodygraphs to see electromagnetic, compromise, dominance and companionship themes between two people.")])
REL_PAGES=[
 ("/parent-child/","Parent–Child Connection","Parent–Child Human Design Report — Free Preview",
  "Parent–child Human Design synastry: free preview of how your charts connect, plus a $9.90 full report on guidance, discipline, learning and emotional needs.",
  "Parent","Child","See our connection — free preview",
  "Why your child melts down, resists, or needs to be asked instead of told is often written in the gap between your two designs.",
  ["Your child's type, strategy and authority — how to ask, guide and discipline without triggering resistance",
   "Electromagnetic channels between you: where you naturally complete each other (and spark)",
   "Compromise & dominance themes: where your defined centers condition your child's open ones",
   "Emotional & energy needs: sleep, food, environment and how your child recharges",
   "Learning style by profile, and school/homework guidance that fits it",
   "A one-page do / don't sheet for daily parenting"]),
 ("/couple/","Romantic Resonance","Couple Human Design Compatibility Report — Free",
  "Couple Human Design compatibility: free preview of electromagnetic, compromise and dominance channels, plus a $9.90 full relationship report.",
  "Partner A","Partner B","See our resonance — free preview",
  "Attraction in Human Design is mechanical: hanging gates looking for their other half. See exactly where you complete — and condition — each other.",
  ["Electromagnetic channels: your strongest attraction-and-friction circuits, decoded one by one",
   "Compromise channels: where one of you must bend, and how to do it without resentment",
   "Dominance & open-center amplification: who sets the emotional weather at home",
   "Decision-making as a couple: combining two authorities without gridlock",
   "Intimacy, communication and conflict-repair guidance by type pairing",
   "A one-page do / don't sheet for your relationship"]),
 ("/business-partner/","Business Synergy","Business Partner Human Design Report — Roles & Money",
  "Business partner Human Design synastry: free preview of connection themes, plus a $9.90 full report on role fit, decision rights and money channels.",
  "Partner A","Partner B","See our synergy — free preview",
  "Most partnerships fail on role confusion, not effort. See who is designed to decide, sell, build and hold the money — before you sign anything.",
  ["Role fit by type: initiator, builder, guide, evaluator — who should own what",
   "Decision rights: combining two authorities into one clear process",
   "Money & willpower themes: Heart/Ego definition between you and how deals get closed",
   "Electromagnetic & compromise channels: where you amplify or drain each other",
   "Hiring and delegation guidance from your combined definition",
   "A one-page partnership do / don't sheet"]),
]
for path,tag,title,desc,a_label,b_label,cta,intro,items in REL_PAGES:
    add(path,title,desc,
     f"""<section class="hero hero-small"><div class="hero-copy"><p class="eyebrow">{tag} · Relationship Report</p>
<h1>{title.split(' — ')[0]}</h1><p class="lede">{intro}</p>
<ul class="hero-points"><li>Free preview below</li><li>Full report $9.90 one-time</li><li>Unlimited with Pro</li></ul></div>
<div class="hero-tool">{rel_form(a_label,b_label,cta)}</div></section>
{locked("In the full "+tag+" report",items,path.strip("/"))}
<section class="rel-section"><h2>Other relationship reports</h2>{REL_CARDS}</section>""",
     [("Is the preview free?","Yes. Both types, connection themes and shared channels are free with no email. The written interpretation is the $9.90 full report."),
      ("How do I buy the full report?","Sign in with Google and pay $9.90 once — the report unlocks on your account with no auto-renewal. Pro Monthly ($6.99/mo) and Yearly ($49/yr) include unlimited full reports while active.")])

# PRICING
add("/pricing/","Pricing — Free Chart, $9.90 Reports, Pro $6.99/mo or $49/yr",
 "Free chart and previews. One full report $9.90 one-time; Pro $6.99/month or $49/year for unlimited reports. Cancel anytime.",
 f"""<h1>Pricing</h1><p class="lede">The chart and previews are free, complete, and stay free. You only pay for written interpretation — and there are exactly two ways to buy it, so there is no contradiction:</p>
<section class="card"><h2>One report, or unlimited?</h2>
<p><b>Single report — $9.90 one-time.</b> Unlocks one full report (parent–child, couple, business partner, or your personal report) on your account. No subscription, no auto-renewal, nothing to cancel.</p>
<p><b>Pro — $6.99/month or $49/year.</b> Unlimited full reports (all relationship reports + personal report) while your plan is active. From your second report onward, Pro Monthly already costs less than buying singles — that is the point of the subscription. Yearly is $4.08/month billed once a year, our best value.</p>
<p>Sign in with Google first so reports and plans attach to your account. <span data-pay-note></span></p></section>
<div class="pricing">
<div class="plan"><h2>Free</h2><p class="price">$0</p><ul><li>Full bodygraph: type, strategy, authority, profile</li><li>All centers, channels and 26 gate activations</li><li>Free relationship previews + compatibility comparison</li><li>No email, no account</li></ul><a class="cta cta-free" href="/">Get my free chart</a></div>
<div class="plan"><h2>Pro Monthly</h2><p class="price">$6.99<span>/month</span></p><ul><li>Everything in Free</li><li><b>Unlimited full reports</b>: parent–child, couple, business partner</li><li>Full personal report: work, relationships, decisions</li><li>Daily transit gate with plain-English note</li><li>Auto-renews monthly; cancel anytime from your account page</li></ul><button data-buy="monthly">Start Pro Monthly — $6.99/mo</button></div>
<div class="plan best"><p class="badge">Best value</p><h2>Pro Yearly</h2><p class="price">$49<span>/year</span></p><ul><li>Everything in Pro Monthly</li><li>Unlimited full reports all year ($4.08/month)</li><li>Annual transit overview</li><li>Priority support at hello@humandesignchart.online</li><li>Auto-renews yearly; cancel anytime from your account page</li></ul><button data-buy="yearly">Start Pro Yearly — $49/yr</button></div>
</div>
<section class="rel-section"><h2>Or buy a single report — $9.90 each</h2>
<p class="lede">One-time, per report, no auto-renewal. Free preview on every report page. Buying two or more? Pro Monthly is cheaper.</p>
{REL_CARDS}</section>
<section class="card"><h2>Refunds &amp; cancellation</h2><p>Single reports: refundable within 14 days if the full report has not been opened. Subscriptions auto-renew until cancelled; cancel anytime from your <a href="/account/">account page</a> (or by email to hello@humandesignchart.online, subject: Cancel Pro, at least 24 hours before renewal) and you keep access until the period ends. First subscription purchase refundable within 14 days if unused. Full policy: <a href="/refund/">refund policy</a> · <a href="/terms/">terms</a>.</p></section>""",
 [("Why is one report $9.90 but a month only $6.99?","They are two different products. $9.90 buys one report forever with no subscription. $6.99/month is a subscription: unlimited reports while active, auto-renewing until you cancel. If you want just one report and no subscription, buy the single; if you will read two or more, Pro is cheaper."),
  ("Do I need an account?","Not for the free chart or previews. Paid reports and Pro attach to a Google sign-in so you can reopen them anytime."),
  ("How do I cancel?","Cancel anytime from your account page — one click, no email needed. Access continues to the end of the paid period and you are not charged again. You can also email hello@humandesignchart.online with subject Cancel Pro at least 24 hours before renewal."),
  ("Is the chart really free?","Yes — the complete chart and relationship previews are free with no email. Paid options add written interpretation only.")])
# ACCOUNT + REFUND (noindex handled by exclusion from sitemap below)
add("/account/","Your Account — Human Design Chart",
 "Your Human Design Chart account: plan, expiry, unlocked reports.",
 """<h1>Your Account</h1><section class="card" id="account-box"><p>Loading your account…</p></section>
<section class="card"><h2>Plans &amp; reports</h2><p>Single full report $9.90 one-time · Pro Monthly $6.99/month · Pro Yearly $49/year (best value). <a href="/pricing/">Compare on the pricing page</a>.</p>
<p class="fine">Cancel Pro anytime from this account page once signed in — access continues to the end of the paid period. Or email <a href="mailto:hello@humandesignchart.online">hello@humandesignchart.online</a> subject Cancel Pro, at least 24 hours before renewal.</p></section>""")
add("/refund/","Refund Policy — Human Design Chart",
 "Refund policy: 14-day unused refunds for single reports and first subscription purchase; cancel anytime from your account page.",
 """<h1>Refund Policy</h1><section class="card">
<p><b>Single report ($9.90 one-time):</b> refundable within 14 days of purchase if the full report has not been opened on your account.</p>
<p><b>Pro subscription ($6.99/month or $49/year):</b> first purchase refundable within 14 days if no full report has been opened. Subscriptions auto-renew until cancelled; cancel anytime from your account page, or by email to hello@humandesignchart.online (subject: Cancel Pro) at least 24 hours before renewal — access continues until the end of the paid period, and renewal charges after a timely cancellation are refunded.</p>
<p>To request a refund, email <a href="mailto:hello@humandesignchart.online">hello@humandesignchart.online</a> from your account email with your order id. Approved refunds return to the original payment method via Waffo.</p></section>""")
# STATIC / LEGACY
add("/transits/","Human Design Transits Today — Current Gate",
 "Today's Human Design transit: the Sun's current gate and what it themes, updated in your browser.",
 """<h1>Human Design Transits Today</h1><p class="lede">Transits are the gates the planets activate right now. The Sun changes gate about every 5–6 days and sets the background theme everyone feels.</p>
<div id="transit" class="card">Calculating today's transit…</div>
<section class="card"><h2>How to use transits</h2><p>A transit gate that completes one of your hanging gates temporarily defines a channel in you — you may feel that theme switch on for a few days. Notice it, but keep deciding by your own authority, not by the weather.</p>
<p><a class="cta" href="/">Get your chart to compare</a></p></section>""")
add("/library/","Human Design Library — Types, Profiles, Gates & Channels",
 "Browse the full Human Design library: 5 types, 12 profiles, 7 authorities, 9 centers, 64 gates and 36 channels.",
 f"""<h1>Human Design Library</h1><div class="grid">
<a class="tile" href="/types/"><b>5 Types</b></a><a class="tile" href="/profiles/"><b>12 Profiles</b></a>
<a class="tile" href="/authorities/"><b>7 Authorities</b></a><a class="tile" href="/centers/"><b>9 Centers</b></a>
<a class="tile" href="/gates/"><b>64 Gates</b></a><a class="tile" href="/channels/"><b>36 Channels</b></a>
<a class="tile" href="/career-blueprint/"><b>Career by Type</b></a><a class="tile" href="/compare/mbti/"><b>Human Design vs MBTI</b></a><a class="tile" href="/compare/astrology/"><b>Human Design vs Astrology</b></a></div>
<h2>Types</h2><div class="grid">{type_cards}</div>""")
add("/no-email-generator/","Human Design Chart Without Email — Free Generator",
 "Generate your Human Design chart without giving an email address. Full bodygraph, calculated in your browser.",
 f"""<h1>Human Design Chart — No Email</h1><p class="lede">Most chart sites trade your chart for your inbox. This one does not: full bodygraph, no email, no account.</p>{FORM}""")
# UNKNOWN BIRTH TIME stability checker (2026-12-31)
add("/unknown-birth-time/","Human Design Without Birth Time — Stability Checker",
 "Don't know your birth time? Scan your whole birth day every 10 minutes and see if your Human Design type, profile and authority hold — or flip at a specific hour. Free, no email.",
 """<section class="hero"><div class="hero-copy">
<p class="eyebrow">Free · No email · Honest answer, not a noon guess</p>
<h1>Human Design Without a Birth Time</h1>
<p class="lede">Enter your birth date and place, and we calculate your chart every 10 minutes across the day — so you can see what is actually stable without a birth time, and what is not.</p>
<ul class="hero-points"><li>144 charts scanned, in your browser</li><li>Type, profile &amp; authority by hour</li><li>No noon guessing</li></ul>
</div><div class="hero-tool"><form id="unknown-time-form" class="tool">
<label>Birth date <input type="date" id="udate" required></label>
<label>Birth place timezone <select id="utz">
<option value="-8">Los Angeles (UTC-8)</option><option value="-7">Denver / Phoenix (UTC-7)</option>
<option value="-6">Chicago / Mexico City (UTC-6)</option><option value="-5" selected>New York / Toronto (UTC-5)</option>
<option value="-4">Atlantic / Santiago (UTC-4)</option><option value="-3">São Paulo / Buenos Aires (UTC-3)</option>
<option value="0">London / Lisbon (UTC+0)</option><option value="1">Berlin / Paris / Madrid (UTC+1)</option>
<option value="2">Athens / Cairo / Johannesburg (UTC+2)</option><option value="3">Moscow / Istanbul / Riyadh (UTC+3)</option>
<option value="4">Dubai (UTC+4)</option><option value="5.5">India (UTC+5:30)</option>
<option value="7">Bangkok / Jakarta (UTC+7)</option><option value="8">Beijing / Singapore / Perth (UTC+8)</option>
<option value="9">Tokyo / Seoul (UTC+9)</option><option value="10">Sydney (UTC+10)</option>
<option value="12">Auckland (UTC+12)</option>
</select></label>
<label>What do you know about the time? <select id="uwindow">
<option value="all" selected>No idea — scan the whole day</option>
<option value="night">Night (00:00–06:00)</option>
<option value="morning">Morning (06:00–12:00)</option>
<option value="afternoon">Afternoon (12:00–18:00)</option>
<option value="evening">Evening (18:00–24:00)</option>
<option value="approx">Roughly — within about 2 hours of…</option>
</select></label>
<label>Approximate time (only for the “roughly” option) <input type="time" id="uapprox" value="12:00"></label>
<button type="submit">Check my chart stability</button>
<p class="fine">Free · no sign-up · no email · calculated locally in your browser. Pick the timezone offset in effect on your birth date — during daylight saving, New York summer is UTC-4, not UTC-5.</p>
</form></div></section>
<div id="unknown-result" aria-live="polite"></div>
<section class="card"><h2>Why “just use noon” is the wrong shortcut</h2>
<p>Most chart sites, ours included, offer a noon fallback when you tick “I don't know my birth time”. Noon is a reasonable placeholder for a first look — but it is one moment out of 1,440 minutes, and on some birthdays it lands in a minority segment of the day. A chart can be a Projector at 01:00, a Manifesting Generator by breakfast, and a Manifestor by lunch; the noon chart would report only the last of those, with no hint the others existed. That is not a rounding error — type sets your <a href="/types/">strategy</a>, so a wrong type means practising someone else's operating instructions.</p>
<p>The honest question is not “what is my chart at noon?” but “how much of my birth day gives the same chart?” That is what the scan above answers. If one type and authority cover the whole window, you can read your chart with confidence today. If the day splits, the table shows the exact hours where it flips — which turns a vague worry into a concrete question you can take to a birth certificate, a hospital record, or a parent who remembers “it was definitely before lunch”.</p></section>
<section class="card"><h2>What actually moves during a birth day</h2>
<p>Not everything in a chart is equally time-sensitive, and the differences are mechanical, not mystical. The Moon moves about 13° a day — roughly half a degree an hour — so it crosses a <a href="/gates/">gate</a> (5.625° wide) about every 10 hours and a line (0.9375°) about every 1¾ hours. Moon activations are usually the first thing to flip, and because a single gate can complete a <a href="/channels/">channel</a>, a Moon crossing can switch a center on or off and, occasionally, change the type itself.</p>
<p>The Sun moves just under 1° a day, so its line — the first number of your <a href="/profiles/">profile</a> — changes roughly once a day, and the design Sun (88° of solar arc before birth, the second profile number) moves at the same pace. That is why profile is often less stable than type: many birthdays keep one type all day while the profile ticks from, say, 2/4 to 2/5 in the afternoon. Mercury and Venus move at a degree or so a day and flip gates on a similar timescale; Mars is slower; Jupiter, Saturn and the outer planets barely move within a day, so their gates are effectively fixed for your birth date. The scan uses the same planetary engine as our <a href="/">chart calculator</a> and <a href="/about/">method page</a>, sampled every 10 minutes, so the segments it shows are the real behaviour of that engine — not a statistical guess.</p></section>
<section class="card"><h2>Reading your result: stable, mostly stable, time-sensitive</h2>
<p><b>Stable</b> means one type-and-authority combination at every sampled time in your window. Read that chart as yours; only profile lines and individual gates may still vary, and the result lists which centers and channels hold all window. <b>Mostly stable</b> means one combination covers at least three quarters of the window: a sensible working chart, with a named alternative to keep in mind. <b>Time-sensitive</b> means the window contains genuinely different charts in comparable shares — in that case no single chart, noon included, should be treated as “you” yet.</p>
<p>One caution the percentages need: they are shares of sampled times, not probabilities. Births cluster at certain hours, inductions and caesareans follow hospital schedules, and your family may know more than “sometime that day” even if nobody wrote the time down. A type covering 30% of the day is not a 30% chance — it is a segment of hours to confirm or rule out.</p></section>
<section class="card"><h2>How to narrow an unknown birth time</h2>
<ol>
<li><b>Documents first.</b> Birth certificates in many jurisdictions record the time; hospital birth records and baby books often do too. Even “morning” halves the window — re-run the scan on that half.</li>
<li><b>Family memory second.</b> “Before your father left for work”, “during the evening news”, “the midwife stayed for lunch” — anchor memories like these usually narrow a day to a quarter of it, which is often enough for the scan to settle.</li>
<li><b>Watch the flip hours.</b> If your day splits at, say, 09:40, you do not need the exact minute — you only need to know which side of 09:40 you were born on. That is a much easier question to answer.</li>
<li><b>Be careful with rectification.</b> Some practitioners offer to “rectify” a birth time from life events. It can be an interesting conversation, but it is interpretation, not measurement, and it cannot be verified against the sky. We do not sell it, and we would not build a paid report on a rectified time without saying so plainly.</li>
</ol>
<p>Once your window is narrow enough that the scan reads stable, run the <a href="/">full free chart</a> at any time inside it. If you then want the written interpretation — strategy in daily life, authority, profile, centers, work and relationships — a single full report is $9.90 one-time, or unlimited with Pro ($6.99/mo or $49/yr). If your day is still time-sensitive, save the money until the window narrows; the free scan is the right tool for now. See <a href="/pricing/">pricing</a> and <a href="/how-to-read-human-design-chart/">how to read your chart</a> when you are ready.</p></section>""",
 [("Can I get my Human Design chart without a birth time?",
   "Often, yes — with a caveat. If your type, profile and authority are the same across your whole birth day, a chart calculated at any time that day is your chart for practical purposes. If the day splits into different types, no single chart is reliably yours until the window narrows. The stability checker above tells you which situation you are in, instead of guessing."),
  ("Is using noon accurate if I don't know my birth time?",
   "Sometimes, and you cannot tell from the noon chart alone. Noon is one sampled moment; on a split day it may sit in a minority segment. Scan the day first: if noon's type and authority match the whole window, the noon chart is fine. If not, the table shows which hours give which chart."),
  ("What changes most when birth time is unknown?",
   "The Moon's gate and line move fastest (a line roughly every 1¾ hours), then the Sun's line — your profile's first number — about once a day. Type changes only when a moving gate completes or breaks a channel that defines a motor center or connects one to the Throat, which is why many birthdays keep one type all day while the profile shifts."),
  ("My result says time-sensitive. What should I do?",
   "Narrow the window before settling on a type: check your birth certificate or hospital record, ask family whether it was morning or evening, then re-run the scan on the smaller window. You only need to know which side of a flip hour you were born on — not the exact minute."),
  ("Are the percentages my probability of being each type?",
   "No. They are shares of sampled times in the window you chose. Births are not spread evenly across a day, so treat the segments as hours to confirm or rule out, not odds."),
  ("Is my birth data uploaded?",
   "No. The scan runs entirely in your browser with the same engine as our chart calculator; your birth date never leaves your device.")])
add("/career-blueprint/","Human Design Career: Work by Type and Authority",
 "How each Human Design type works best: Generators, Manifesting Generators, Manifestors, Projectors and Reflectors at work.",
 "<h1>Human Design and Career</h1><p class='lede'>Career fit in Human Design starts with type: how your energy engages work, and how you decide about it.</p>"+
 "".join(f"<section class='card'><h2><a href='/types/{k}/'>{esc(v['name'])}</a></h2><p>{esc(v['work'])}</p></section>" for k,v in TYPES.items())+
 "<p><a class='cta' href='/'>Find your type — free</a></p>")
add("/compare/mbti/","Human Design vs MBTI: Key Differences",
 "Human Design vs MBTI compared: birth-data chart vs questionnaire, type and authority vs four preference pairs.",
 """<h1>Human Design vs MBTI</h1><section class="card"><p>MBTI sorts self-reported preferences into 16 types from a questionnaire; results can shift with mood and context. Human Design calculates a fixed chart from birth data and gives five types, a strategy and a decision authority. MBTI describes how you prefer to process; Human Design prescribes an experiment in how to decide and engage. Neither is scientifically validated — use whichever gives you useful self-observation.</p>
<p><a class="cta" href="/">Get your free Human Design chart</a></p></section>""")
add("/compare/astrology/","Human Design vs Astrology: Key Differences",
 "Human Design vs astrology: same planetary starting point, different map — gates and centers instead of signs and houses.",
 """<h1>Human Design vs Astrology</h1><section class="card"><p>Both begin with planetary positions at birth. Astrology reads them through signs, houses and aspects. Human Design maps the same longitudes onto 64 I Ching gates in nine centers, adds a second 'design' moment 88 degrees of solar arc before birth, and focuses on type, strategy and inner authority. If astrology tells a story about character, Human Design gives operating instructions to test.</p>
<p><a class="cta" href="/">Get your free chart</a> · <a href="/what-is-human-design/">What is Human Design?</a></p></section>""")
add("/about/","About & Method — How This Chart Is Calculated",
 "How humandesignchart.online calculates charts: planetary longitudes, the 88-degree design moment, gate mapping, accuracy limits and privacy.",
 """<h1>About &amp; Method</h1><section class="card"><h2>How the chart is calculated</h2>
<p>We compute geocentric ecliptic longitudes for the Sun, Moon, planets and lunar nodes at your birth moment (personality) and at the moment the Sun stood exactly 88 degrees earlier (design), using low-precision Keplerian orbital elements accurate to a few arc-minutes. Each longitude maps to a gate on the Rave Mandala (Gate 41 begins at 2° Aquarius; each gate spans 5.625°, each line 0.9375°). Channels, defined centers, type, authority and profile follow the standard rules.</p>
<p>Accuracy note: near a gate or line boundary, a few arc-minutes — or an uncertain birth time or timezone — can flip a line. If your result surprises you, double-check birth time and daylight-saving offset first. We verified the engine against published reference charts (for example Albert Einstein: Generator, 1/4, Emotional authority, channels 6–59, 25–51, 30–41).</p>
<h2>Privacy</h2><p>Calculation happens in your browser. Birth data is never uploaded or stored.</p>
<h2>Contact</h2><p><a href="mailto:hello@humandesignchart.online">hello@humandesignchart.online</a></p></section>""")
add("/contact/","Contact — Human Design Chart",
 "Contact humandesignchart.online at hello@humandesignchart.online.",
 """<h1>Contact</h1><section class="card"><p>Email: <a href="mailto:hello@humandesignchart.online">hello@humandesignchart.online</a></p>
<p>For chart questions, include your birth date, time and timezone offset — never send documents or passwords.</p></section>""")
add("/privacy/","Privacy Policy — Human Design Chart",
 "Privacy policy: birth data calculated locally, analytics cookies, contact email.",
 """<h1>Privacy Policy</h1><section class="card"><p><i>Effective 25 December 2026. This Privacy Policy explains what data humandesignchart.online collects, why, and your rights. Contact: hello@humandesignchart.online.</i></p>
<p><b>Birth data.</b> Charts are calculated entirely in your browser. We do not receive, store or sell your birth date, time or place.</p>
<p><b>Account data.</b> Paid reports and Pro use Google sign-in. We store your email address, name, plan, expiry date and unlocked reports in our database solely to provide access to what you bought. We do not receive your Google password.</p>
<p><b>Payments.</b> Checkout is processed by Waffo, our payment provider and merchant of record. Waffo collects payment details under its own privacy policy; we never see or store card numbers. We receive order status, amount and your email to activate access and handle refunds.</p>
<p><b>Analytics and cookies.</b> We use Google Analytics and Microsoft Clarity to understand aggregate traffic; they set cookies and process usage data (pages viewed, device, approximate location) under their own policies. A session cookie keeps you signed in. You can block cookies in your browser; free charts still work.</p>
<p><b>Saved charts.</b> If you use Save your chart, we store your email and chart link (which contains the birth date/time you entered) so you can return to it; we only email you if you ticked the opt-in box. Email us to delete it anytime.</p>
<p><b>Email.</b> If you write to hello@humandesignchart.online we use your address only to reply and to process cancellation or refund requests.</p>
<p><b>Retention and deletion.</b> Account data is kept while your account or plan is active. Email hello@humandesignchart.online to request access, correction or deletion of your data; we delete account records within 30 days except records we must keep for tax or fraud prevention.</p>
<p><b>Sharing.</b> We do not sell personal data. Data is shared only with the processors named above (Google sign-in and analytics, Microsoft Clarity, Waffo payments, Cloudflare hosting) as needed to run the site.</p>
<p><b>Children.</b> The service is for adults; we do not knowingly collect data from children under 16.</p>
<p><b>Changes.</b> Material changes will be posted on this page with a new effective date. Questions: hello@humandesignchart.online. See also our <a href="/terms/">Terms of Service</a> and <a href="/refund/">Refund Policy</a>.</p></section>""")
add("/terms/","Terms of Use — Human Design Chart",
 "Terms of use: entertainment and self-reflection only; $9.90 single reports, Pro $6.99/month or $49/year auto-renewing, cancel anytime from your account page.",
 """<h1>Terms of Use</h1><section class="card"><p>This site provides Human Design charts and educational content for self-reflection and entertainment. Human Design is not a science; nothing here is medical, psychological, legal or financial advice, and no outcome is promised.</p>
<p>Charts are calculated from the birth data you enter; accuracy depends on that data, especially birth time and timezone. You may use your own chart results freely; please do not scrape the site or misrepresent its content as your own.</p>
<p><b>Paid options.</b> A single full report costs $9.90 one-time with no auto-renewal. Pro costs $6.99/month or $49/year, includes unlimited full reports while active, and auto-renews until cancelled. Cancel anytime from your account page, or by email to hello@humandesignchart.online (subject: Cancel Pro) at least 24 hours before renewal; access continues to the end of the paid period. Refunds follow our <a href="/refund/">refund policy</a> (14 days if unused). We may suspend or terminate access without refund for abuse, fraud or unlawful use, and may report unlawful activity to the relevant authorities.</p></section>""")
# LOW-KD INNER PAGES (2026-12-26, Semrush US measured)
add("/how-to-read-human-design-chart/","How to Read a Human Design Chart — Step by Step",
 "How to read a Human Design chart step by step: type, strategy, authority, profile, centers, channels and gates, in the order that actually makes sense.",
 """<h1>How to Read a Human Design Chart</h1><p class="lede">Short answer: read type and strategy first, inner authority second, profile third — and only then centers, channels and gates. Most beginners do it backwards and drown in gate meanings.</p>
<p><a class="cta" href="/">Generate your free chart first</a> <a href="/human-design-chart-explained/">Or see the chart anatomy explained</a></p>
<section class="card"><h2>Step 1 — Type and strategy</h2><p>Your <a href="/types/">type</a> (Generator, Manifesting Generator, Manifestor, Projector or Reflector) is set by which centers are defined. It gives you a strategy — to respond, to inform, to wait for recognition, or to wait a lunar cycle. This one piece explains most of the friction people feel at work: a Projector pushing like a Generator burns out; a Generator initiating instead of responding meets resistance. Read your type page fully before anything else.</p></section>
<section class="card"><h2>Step 2 — Inner authority</h2><p>Your <a href="/authorities/">inner authority</a> is your decision process: emotional clarity over time, a sacral gut response, splenic intuition in the moment, and so on. Strategy tells you how to engage; authority tells you when to commit. If you experiment with only one thing for a month, make it this — notice how often you override it with mental pressure, and what that costs.</p></section>
<section class="card"><h2>Step 3 — Profile</h2><p>Your <a href="/profiles/">profile</a> is two numbers (for example 3/5 or 1/3) from the lines of your Sun activations. It describes how you learn — by research, by trial and error, through your network — and the role other people tend to project onto you. Profile explains why the same advice works for one person and fails for another with the same type.</p></section>
<section class="card"><h2>Step 4 — Centers: defined vs open</h2><p>Colored-in <a href="/centers/">centers</a> are consistent in you. White (open) centers take in and amplify other people, and are where conditioning lives — the open Heart trying to prove itself, the open Head answering questions that are not yours. When you feel unlike yourself around certain people, check which of your open centers they define.</p></section>
<section class="card"><h2>Step 5 — Channels and gates, last</h2><p><a href="/channels/">Channels</a> connect two centers and define them; <a href="/gates/">gates</a> are the 64 themes at each end. Read these last and lightly: a single gate meaning rarely changes a decision, while type and authority change decisions daily. Personality activations (black) are conscious; design activations (red) run underneath and are often clearer to others than to you.</p>
<p>Want the interpretation done for you? A full written report is $9.90 one-time, or unlimited with Pro — see <a href="/pricing/">pricing</a>. Our <a href="/chart-reading/">chart reading guide</a> covers what a paid reading includes.</p></section>""",
 [("What should I look at first in my Human Design chart?","Type and strategy first, then inner authority, then profile. Centers, channels and gates come last — they are detail, not foundation."),
  ("What do the colors and numbers on the chart mean?","Colored centers are defined (consistent), white centers are open. Numbers are gates (1–64) and lines (1–6); black is personality, red is design. See our chart explained page for the full anatomy."),
  ("Do I need my exact birth time to read my chart?","Type is usually stable across a day, but profile lines and some gates can shift near boundaries. Exact time gives the most reliable reading.")])
add("/human-design-chart-explained/","Human Design Chart Explained — Bodygraph Anatomy",
 "A Human Design chart explained piece by piece: the nine centers, 64 gates, 36 channels, personality vs design, definition and incarnation cross.",
 """<h1>Human Design Chart Explained</h1><p class="lede">The bodygraph looks complicated, but it is only five building blocks: nine centers, 64 gates, 36 channels, two columns of planets, and the pattern they make together.</p>
<p><a class="cta" href="/">Generate your free chart</a> <a href="/how-to-read-human-design-chart/">Then read it step by step</a></p>
<section class="card"><h2>The nine centers</h2><p>The shapes are <a href="/centers/">centers</a>, evolved from the chakra system: Head and Ajna (inspiration and conceptualizing), Throat (expression), G (identity and direction), Heart (willpower), Solar Plexus (emotions), Sacral (life-force energy), Spleen (intuition and health) and Root (pressure and drive). A center colored in is defined — consistent and reliable. A white center is open — you take in and amplify that energy from others.</p></section>
<section class="card"><h2>Gates and channels</h2><p>The small numbers in each center are <a href="/gates/">gates</a>, one for each hexagram of the I Ching. Each gate covers 5.625 degrees of the zodiac. When both gates at the ends of a line are activated, they form a <a href="/channels/">channel</a> and define both centers. A gate activated without its partner is a hanging gate — a theme that looks for completion in other people, which is why compatibility charts spark where they do.</p></section>
<section class="card"><h2>Personality (black) and design (red)</h2><p>Every chart is two snapshots overlaid. The personality side is the planetary positions at your birth moment — conscious, who you think you are. The design side is the positions when the Sun stood exactly 88 degrees earlier, roughly three months before birth — unconscious, how your body operates. The columns beside the bodygraph list which planet activated which gate and line on each side.</p></section>
<section class="card"><h2>Type, authority, profile, definition</h2><p>The pattern of defined centers determines your <a href="/types/">type</a> and strategy, and — in a fixed priority order — your <a href="/authorities/">inner authority</a>. Your <a href="/profiles/">profile</a> comes from the lines of the two Suns. Definition describes whether your defined centers form one connected group or separate islands; split definition often explains feeling like two different people in different company. The incarnation cross, from the four Sun and Earth gates, is read as a life theme — interesting, but the last thing a beginner needs.</p>
<p>New here? Start with <a href="/what-is-human-design/">what Human Design is</a>, generate your chart free above, then follow the <a href="/how-to-read-human-design-chart/">step-by-step reading order</a>. Written interpretation options are on the <a href="/pricing/">pricing page</a>.</p></section>""",
 [("What does a defined center mean?","A center colored in by a complete channel. Its energy is consistent in you, and you broadcast it to people whose same center is open."),
  ("Why are some gates red and some black?","Black activations are personality (birth moment, conscious); red are design (88 degrees of solar arc earlier, unconscious)."),
  ("What is definition in Human Design?","How your defined centers group together: single, split, triple-split or quadruple-split. It affects how consistently you experience your own energy.")])
add("/celebrity-human-design-chart/","Celebrity Human Design Charts — How to Look One Up",
 "How celebrity Human Design charts work: what birth data you need, why birth time matters, and how to generate any public figure's chart free.",
 """<h1>Celebrity Human Design Charts</h1><p class="lede">You can generate any celebrity's Human Design chart in seconds — if you have their birth date, and ideally their birth time and place. Without a birth time, treat any published type as a guess.</p>
<p><a class="cta" href="/">Generate a chart free — no email</a></p>
<section class="card"><h2>What you need</h2><p>A chart is calculated from planetary positions, so the inputs are birth date, birth time and birth place timezone. Birth dates of public figures are usually public. Birth times often are not — they come from birth certificates, biographies or interviews, and many celebrity chart sites quietly assume noon. Noon is fine for a rough look: type is usually stable across a day. But profile lines, some gates and occasionally authority can change within hours, so a noon chart is an estimate, not a fact.</p></section>
<section class="card"><h2>How to check a celebrity chart yourself</h2><ol>
<li>Find the birth date and place from a reliable biography source.</li>
<li>Look for a recorded birth time; if none exists, note that the chart is approximate.</li>
<li>Enter the data in the <a href="/">free calculator</a> with the correct timezone offset for the birth place (watch daylight saving).</li>
<li>Compare with your own chart: same <a href="/types/">type</a>? Shared <a href="/channels/">channels</a>? That is usually what people actually want to know.</li></ol></section>
<section class="card"><h2>Read celebrity charts with care</h2><p>A chart describes mechanics, not character or talent. Two people with identical types live completely different lives; fame comes from work, timing and context, not from a defined Throat. Use celebrity charts the way you would use any example — to learn how type, strategy and authority show up in a public life — not as proof the system works or as a template to copy. And be skeptical of any site that states a celebrity's exact profile or incarnation cross without a birth-time source.</p>
<p>Curious about your own design instead? <a href="/human-design-type-test/">Take the free type test</a>, or read <a href="/how-to-read-human-design-chart/">how to read the chart</a> once you have it.</p></section>""",
 [("Can I look up a celebrity's Human Design type?","Yes, with their birth date and place in a free calculator. Without a known birth time the result is approximate — type is usually stable, fine detail may not be."),
  ("Why do celebrity chart sites disagree?","Different assumed birth times or timezone offsets. Near gate boundaries, a few hours can change lines, gates and sometimes authority."),
  ("Is it okay to generate someone else's chart?","For public figures using public birth data, it is a common learning exercise. For private people, ask first — a chart is personal information.")])
COMPAT_FORM="""<form id="compat-form" class="tool">
<fieldset><legend>Person A</legend><label>Birth date <input type="date" id="adate" required></label>
<label>Birth time <input type="time" id="atime" value="12:00"></label>
<label>Timezone offset (hours from UTC) <input type="number" id="atz" value="-5" step="0.5" min="-12" max="14"></label></fieldset>
<fieldset><legend>Person B</legend><label>Birth date <input type="date" id="bdate2" required></label>
<label>Birth time <input type="time" id="btime2" value="12:00"></label>
<label>Timezone offset (hours from UTC) <input type="number" id="btz2" value="-5" step="0.5" min="-12" max="14"></label></fieldset>
<button type="submit">Compare charts — free</button>
<p class="fine">Free · no sign-up · no email · calculated locally in your browser.</p></form><div id="compat-result" aria-live="polite"></div>"""
add("/human-design-compatibility-chart/","Human Design Compatibility Chart — Free Comparison",
 "Free Human Design compatibility chart: overlay two bodygraphs to see electromagnetic channels, dominance, compromise and shared themes. No email.",
 f"""<h1>Human Design Compatibility Chart</h1><p class="lede">A compatibility chart overlays two bodygraphs into one composite. Where each of you holds one gate of a channel, a connection switches on that neither of you has alone.</p>
{COMPAT_FORM}
<section class="card"><h2>The four connection themes</h2><ul>
<li><b>Electromagnetic channels</b> — each person holds one gate. Attraction and friction in equal measure; the circuit only exists together.</li>
<li><b>Compromise channels</b> — one person has the full channel, the other only one gate. The second person bends around a theme that is fixed in the first.</li>
<li><b>Dominance themes</b> — one person defines a center the other leaves open, so one sets the weather in that area of life.</li>
<li><b>Companionship / shared channels</b> — both have the same definition; comfortable, familiar, sometimes blind in the same places.</li></ul></section>
<section class="card"><h2>What compatibility is not</h2><p>There is no best type pairing and no compatibility score worth trusting. A composite chart shows mechanics, not destiny: the useful question is whether each person can still follow their own strategy and <a href="/authorities/">authority</a> inside the relationship. Open centers are where this gets tested — you amplify whatever your partner defines, for better and worse.</p>
<p>Want the written interpretation? Our <a href="/couple/">couple report</a>, <a href="/parent-child/">parent–child report</a> and <a href="/business-partner/">business partner report</a> each start with a free preview; the full report is $9.90 one-time or unlimited with Pro (<a href="/pricing/">pricing</a>). The plain side-by-side tool also lives on our <a href="/compatibility/">compatibility page</a>.</p></section>""",
 [("Which Human Design types are most compatible?","There is no best pairing. Compatibility depends more on each person living their strategy and authority than on type combinations."),
  ("What is a composite chart?","Two bodygraphs overlaid: centers and channels that switch on when the two people are together, including electromagnetic and compromise themes."),
  ("Do I need both birth times?","Exact times give the most reliable composite. With noon defaults, type-level themes are usually right but gate-level detail can shift.")])
add("/human-design-type-test/","Human Design Type Test — Find Your Type Free",
 "Free Human Design type test: birth date, time and place in — Generator, Manifestor, Projector, Reflector or Manifesting Generator out.",
 f"""<h1>Human Design Type Test</h1><p class="lede">Your type is not a personality quiz result — it is calculated from your birth data. Enter it below and get your type, strategy, authority and profile instantly, free, no email.</p>
{FORM}
<section class="card"><h2>The five types you might get</h2><ul>
<li><a href="/types/generator/">Generator</a> — sacral energy, strategy to respond. About 37% of people.</li>
<li><a href="/types/manifesting-generator/">Manifesting Generator</a> — sacral energy wired to the throat, respond then inform. About 33%.</li>
<li><a href="/types/manifestor/">Manifestor</a> — initiates and informs. About 9%.</li>
<li><a href="/types/projector/">Projector</a> — guides others, waits for recognition and invitation. About 20%.</li>
<li><a href="/types/reflector/">Reflector</a> — all centers open, decides over a lunar cycle. About 1%.</li></ul>
<p>Percentages are the traditional figures quoted in Human Design literature. Wondering how the types differ in energy? See <a href="/human-design-energy-types/">energy types explained</a>, or browse <a href="/types/">all five types</a>.</p></section>
<section class="card"><h2>Why a calculator, not a quiz?</h2><p>Quiz-style type tests ask how you feel about work and energy, which mostly measures your conditioning — a Projector raised to hustle answers like a Generator. A birth-data chart is fixed and repeatable: same inputs, same type, every time. If your result surprises you, check the birth time and timezone offset first, then read your type page before deciding it is wrong; type describes mechanics, not personality.</p>
<p>After the test, follow <a href="/how-to-read-human-design-chart/">how to read your chart</a> in order. Written reports are $9.90 one-time or unlimited with Pro — see <a href="/pricing/">pricing</a>.</p></section>""",
 [("What is my Human Design type?","Enter your birth date, time and place above. Your type is calculated from which centers are defined in your bodygraph — it cannot be determined reliably from a personality quiz."),
  ("Can my Human Design type change?","No. Type is fixed by birth data. What changes is how conditioned or aligned your behavior is with it."),
  ("What if I do not know my birth time?","Tick the unknown-time box and we use noon. Type is usually stable across a day, but check both ends of the day if your result sits near a boundary.")])
add("/human-design-energy-types/","Human Design Energy Types — Sacral vs Non-Sacral",
 "Human Design energy types explained: Generators and Manifesting Generators have sacral energy; Manifestors, Projectors and Reflectors work differently.",
 """<h1>Human Design Energy Types</h1><p class="lede">The five types split into two energy groups. Generators and Manifesting Generators have a defined Sacral center — a renewable life-force battery. Manifestors, Projectors and Reflectors do not, and are designed to work in shorter, smarter bursts.</p>
<p><a class="cta" href="/">Find your energy type — free chart</a></p>
<section class="card"><h2>Sacral types: Generator and Manifesting Generator</h2><p>About 70% of people have sacral definition. Their energy renews through work they respond to with a genuine yes; used on the wrong work, the same engine produces frustration and burnout. The strategy is to respond — to people, questions and opportunities — rather than initiate from the mind. Manifesting Generators add a motor connection to the Throat, so they move fast and multi-track once the sacral response is clear. Read more: <a href="/types/generator/">Generator</a> · <a href="/types/manifesting-generator/">Manifesting Generator</a>.</p></section>
<section class="card"><h2>Non-sacral types: Manifestor, Projector, Reflector</h2><p><a href="/types/manifestor/">Manifestors</a> have a motor connected to the Throat without the Sacral: they initiate in bursts, then need rest — they are not built for steady output. <a href="/types/projector/">Projectors</a> have no motor to the Throat at all; their gift is seeing and guiding systems and people, and their energy works best in focused sessions with real recovery between. <a href="/types/reflector/">Reflectors</a>, with every center open, sample the energy around them and need a full lunar cycle for major decisions. For all three, pushing like a Generator is the classic route to exhaustion.</p></section>
<section class="card"><h2>Why this split matters at work and at home</h2><p>Most workplaces are designed by and for sacral energy: constant availability, output measured in hours. Non-sacral types in those environments often conclude they are lazy or broken; usually they are just misapplied. In relationships, a sacral partner can unintentionally set a pace the other cannot sustain, while open Sacral centers amplify sacral energy and do not know when to stop. Knowing which side of the split each person is on prevents a surprising amount of friction — try the <a href="/human-design-compatibility-chart/">compatibility chart</a> to see it between two people.</p>
<p>Not sure which group you are in? <a href="/human-design-type-test/">Take the free type test</a> or browse <a href="/types/">all five types</a>.</p></section>""",
 [("What are the energy types in Human Design?","Generators and Manifesting Generators are sacral (energy) types. Manifestors, Projectors and Reflectors are non-sacral types with different energy mechanics."),
  ("Which Human Design type has the most energy?","Sacral types have renewable life-force energy when engaged in work they respond to. Non-sacral types work in bursts and need more rest — that is design, not deficiency."),
  ("Can a Projector have lots of energy?","Yes, especially with defined motors, but it is not sacral energy and does not renew the same way. Sustainable pacing matters more than total hours.")])
# BLOG (preserve legacy slugs, rewritten)
BLOG={
"what-is-human-design":("What Is Human Design?","A beginner-friendly introduction to the bodygraph, type, strategy and authority.","/what-is-human-design/"),
"the-5-human-design-types":("The 5 Human Design Types","Generator, Manifesting Generator, Manifestor, Projector and Reflector compared.","/types/"),
"human-design-centers":("The 9 Human Design Centers","Defined vs open centers and where conditioning happens.","/centers/"),
"human-design-inner-authority":("Inner Authority Explained","How each of the seven authorities makes decisions.","/authorities/"),
"human-design-channels-gates":("Channels and Gates","How 64 gates pair into 36 channels that define centers.","/channels/"),
"generator-vs-manifesting-generator":("Generator vs Manifesting Generator","Same sacral engine, different wiring to the throat.","/types/manifesting-generator/"),
"manifesting-generator-burnout":("Manifesting Generator Burnout","Why speed without response burns out the sacral engine.","/types/manifesting-generator/"),
"projector-success-waiting":("Projector Success and Waiting","Recognition and invitation as a career strategy.","/types/projector/"),
"manifestor-strategy-informing":("The Manifestor Strategy: Informing","Why informing removes resistance for Manifestors.","/types/manifestor/"),
"human-design-compatibility-drain":("Compatibility and Energy Drain","Electromagnetic channels, dominance and open-center amplification.","/compatibility/"),
"human-design-deconditioning":("Deconditioning in Human Design","Unlearning not-self patterns center by center.","/centers/"),
"human-design-email-scams":("Why Your Chart Should Not Cost Your Email","Free charts, email walls and how to spot chart-site scams.","/no-email-generator/"),
}
blog_cards="".join(f'<a class="tile" href="{link}"><b>{esc(t)}</b><span>{esc(d)}</span></a>' for s,(t,d,link) in BLOG.items())
add("/blog/","Human Design Blog — Guides and Explainers",
 "Human Design guides: types, centers, authority, compatibility and deconditioning.",
 "<h1>Human Design Blog</h1><div class='grid'>"+blog_cards+"</div>")
# 2026-12-28 template audit: former /blog/<slug>/ pages were 46-59w stubs
# (~15-20 unique words) pointing at the library pages below. They are merged
# via 301 in _redirects (see WRITE section) and no longer generated/indexed.
# MATRIX OF DESTINY cluster (2026-12-29)
from matrix_pages import build as _build_matrix
_build_matrix(add)
from i18n_pages import build as _build_i18n, alternates as _alts
_build_i18n(add)
from arcana_pages import build as _build_arcana
_build_arcana(add)
from tarot_pages import build as _build_tarot
_build_tarot(add)
from karmic_pages import build as _build_karmic
_build_karmic(add)
_EN_CORE={"/":"home","/pricing/":"pricing","/types/":"types","/compatibility/":"compat","/what-is-human-design/":"guide"}
pages=[(p,t,d,b,f,l,(_alts(_EN_CORE[p]) if p in _EN_CORE and not a else a)) for p,t,d,b,f,l,a in pages]
# WRITE
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
for path,title,desc,body,faq,lang,alternates in pages:
    dest=os.path.join(OUT,path.strip("/"),"index.html") if path!="/" else os.path.join(OUT,"index.html")
    os.makedirs(os.path.dirname(dest),exist_ok=True)
    open(dest,"w").write(render(path,title,desc,body,faq,lang,alternates))
for f in ("hd.js","style.css","app.js","account.js","matrix.js","wrangler.toml","og-image.png"):
    shutil.copy(os.path.join(os.path.dirname(OUT),f),os.path.join(OUT,f))
shutil.copytree(os.path.join(os.path.dirname(OUT),"functions"),os.path.join(OUT,"functions"))
urls=[p[0] for p in pages if p[0]!="/account/"]
sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+\
 "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{'2027-01-02' if u=='/karmic-tail-calculator/' else '2027-01-01' if u in ('/tarot-birth-card-calculator/','/2027-tarot-card-of-the-year/','/rave-new-year-2027/') else '2026-12-31' if u=='/unknown-birth-time/' else '2026-12-29' if ('matrix' in u or 'matriz' in u or 'arcana' in u or 'arcanos' in u or u.startswith(('/es/','/pt/','/de/','/fr/','/it/','/nl/','/pl/'))) else ('2026-12-28' if u.startswith(('/gates/','/channels/')) and u not in ('/gates/','/channels/') else '2026-12-26')}</lastmod></url>\n" for u in urls)+"</urlset>\n"
open(os.path.join(OUT,"sitemap.xml"),"w").write(sitemap)
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(OUT,"llms.txt"),"w").write(f"# Human Design Chart\nFree Human Design chart calculator, no email. Library: types, profiles, authorities, centers, 64 gates, 36 channels.\n- {BASE}/\n- {BASE}/types/\n- {BASE}/gates/\n- {BASE}/channels/\n- {BASE}/relationships/\n- {BASE}/parent-child/\n- {BASE}/couple/\n- {BASE}/business-partner/\n- {BASE}/unknown-birth-time/\n- {BASE}/matrix-of-destiny-calculator/\n- {BASE}/karmic-tail-calculator/\n- {BASE}/es/matriz-del-destino/\n- {BASE}/pt/matriz-do-destino/\n- {BASE}/tarot-birth-card-calculator/\n- {BASE}/2027-tarot-card-of-the-year/\n- {BASE}/rave-new-year-2027/\n")
open(os.path.join(OUT,"favicon.svg"),"w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#4a2266"/><path d="M50 8 L92 50 L50 92 L8 50 Z M22 22 H78 V78 H22 Z" fill="none" stroke="#f4c6de" stroke-width="4"/><circle cx="50" cy="50" r="9" fill="#e8c98a"/></svg>')
blog_redirects="".join(f"/blog/{s} {link} 301\n/blog/{s}/ {link} 301\n" for s,(t,d,link) in BLOG.items())
gate_redirects="".join(f"/library/gate-{n} /gates/{n}/ 301\n/library/gate-{n}/ /gates/{n}/ 301\n" for n in range(1,65))
open(os.path.join(OUT,"_redirects"),"w").write("https://www.humandesignchart.online/* https://humandesignchart.online/:splat 301\n/synastry /compatibility/ 301\n/synastry/ /compatibility/ 301\n"+blog_redirects+gate_redirects+"/favicon.ico /favicon.svg 301\n")  # www->apex actually enforced by functions/_middleware.js
open(os.path.join(OUT,"404.html"),"w").write(render("/404/","Page Not Found — Human Design Chart","Page not found.",
 "<h1>Page not found</h1><p><a class='cta' href='/'>Get your free chart</a></p>",[]))
print("pages",len(pages))

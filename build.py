#!/usr/bin/env python3
import os, json, shutil, html
from data_gates import GATES, CHANNELS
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
def add(path,title,desc,body,faq=None):
    pages.append((path,title,desc,body,faq or []))
NAV=[("Chart","/"),("Relationships","/relationships/"),("Types","/types/"),("Profiles","/profiles/"),("Authority","/authorities/"),
("Centers","/centers/"),("Gates","/gates/"),("Channels","/channels/"),("Pricing","/pricing/")]
def render(path,title,desc,body,faq):
    canonical=BASE+path
    faq_html=""
    schema={"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":canonical}
    if faq:
        faq_html="<section class='card'><h2>Frequently asked questions</h2>"+"".join(
            f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q,a in faq)+"</section>"
        schema={"@context":"https://schema.org","@graph":[schema,
          {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,
           "acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]}
    nav="".join(f'<a href="{u}">{n}</a>' for n,u in NAV)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canonical}">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}');
(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y)}})(window,document,"clarity","script","{CLARITY}");</script>
<script type="application/ld+json">{json.dumps(schema)}</script>
<link rel="stylesheet" href="/style.css?v=20261225c"></head><body>
<header><a class="brand" href="/">Human Design Chart</a><nav>{nav}<span id="auth-slot"></span></nav></header>
<main>{body}{faq_html}</main>
<footer><div class="cols">
<div><b>Tools</b><a href="/">Free chart calculator</a><a href="/relationships/">Relationship reports</a><a href="/parent-child/">Parent–Child</a><a href="/couple/">Couple</a><a href="/business-partner/">Business Partner</a><a href="/compatibility/">Compatibility</a><a href="/transits/">Transits today</a><a href="/no-email-generator/">No-email chart</a></div>
<div><b>Learn</b><a href="/what-is-human-design/">What is Human Design?</a><a href="/types/">Types</a><a href="/profiles/">Profiles</a><a href="/authorities/">Inner authority</a><a href="/centers/">Centers</a></div>
<div><b>Library</b><a href="/gates/">64 Gates</a><a href="/channels/">36 Channels</a><a href="/library/">Library</a><a href="/blog/">Blog</a></div>
<div><b>Site</b><a href="/pricing/">Pricing</a><a href="/account/">Account</a><a href="/refund/">Refund Policy</a><a href="/about/">About &amp; method</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy Policy</a><a href="/terms/">Terms of Service</a></div>
</div><p>Contact: <a href="mailto:hello@humandesignchart.online">hello@humandesignchart.online</a></p>
<p class="fine">Human Design is a contemplative self-reflection system, not a science and not medical, psychological or financial advice. Your birth data is calculated in your browser and never uploaded.</p>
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
add("/","Free Human Design Chart Calculator — No Email, Instant Bodygraph",
 "Free Human Design chart calculator: type, strategy, inner authority, profile, defined centers, channels and gates. No email, no sign-up, calculated in your browser.",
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
<section><h2>The five Human Design types</h2><div class="grid">{type_cards}</div></section>
<section class="card"><h2>New to Human Design?</h2><p>Start with <a href="/what-is-human-design/">what Human Design is</a>, then read <a href="/chart-reading/">how to read your chart</a> in the right order: type first, authority second, profile third, details last. Comparing two charts? Use the free <a href="/compatibility/">compatibility tool</a>.</p></section>""",
 [("Is this Human Design chart really free?","Yes. The full chart — type, authority, profile, centers, channels and gates — is free with no email or account. Paid plans add written interpretation, saved charts and transit tracking."),
  ("Do I need my exact birth time?","Exact time matters most near gate boundaries. If you do not know it, tick the box and we use noon; your type is usually stable across a day, but profile lines and some gates can shift."),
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
 "The five Human Design types explained — Generator, Manifesting Generator, Manifestor, Projector and Reflector — with strategy, signature and share of population.",
 "<h1>Human Design Types</h1><p class='lede'>Your type is set by which centers are defined. It gives you a strategy: the way you are designed to engage with life.</p><div class='grid'>"+type_cards+"</div><p><a class='cta' href='/'>Find your type — free chart</a></p>",
 [("What are the 5 Human Design types?","Generator, Manifesting Generator, Manifestor, Projector and Reflector."),
  ("Which Human Design type is rarest?","The Reflector, about 1% of people, with all nine centers open.")])
for k,v in TYPES.items():
    add(f"/types/{k}/",f"Human Design {v['name']}: Strategy, Strengths & Not-Self Theme",
     f"The {v['name']} in Human Design: {v['share']} of people, strategy to {v['strategy'].lower()}, signature of {v['signature'].lower()}. Strengths, pitfalls, work and relationships.",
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
    add(f"/authorities/{k}/",f"{v['name']} Authority in Human Design: How to Decide",
     f"How {v['name'].lower()} authority works in Human Design: the decision process step by step, and the mistakes to avoid.",
     f"""<h1>{esc(v['name'])} Authority</h1><p class="lede">{esc(v['summary'])}</p>
<section class="card"><h2>How to decide with {esc(v['name'].lower())} authority</h2><ol>{''.join(f'<li>{esc(s)}</li>' for s in v['how'])}</ol>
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
    add(f"/centers/{k}/",f"{v['name']} Center in Human Design: Defined vs Open",
     f"The {v['name']} center ({v['theme'].lower()}) in Human Design: what defined and open mean, its gates, and its not-self question.",
     f"""<h1>{esc(v['name'])} Center</h1><p class="lede">Theme: {esc(v['theme'])}.</p>
<section class="card"><h2>When defined</h2><p>{esc(v['defined'])}</p>
<h2>When open / undefined</h2><p>{esc(v['undefined'])}</p>
<p><b>Not-self question:</b> {esc(v['question'])}</p></section>
<section class="card"><h2>Gates in the {esc(v['name'])} center</h2><p class="links">{gates}</p></section>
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
for g in range(1,65):
    v=GATES[g]; c=GATE_CENTER[g]
    chans="".join(f'<li><a href="/channels/{min(g,o)}-{max(g,o)}/">Channel {min(g,o)}–{max(g,o)} {esc(cv["name"])}</a> with Gate {o} {esc(GATES[o]["name"])} ({esc(CENTER_NAME[GATE_CENTER[o]])})</li>' for o,cv in chan_of.get(g,[]))
    add(f"/gates/{g}/",f"Gate {g} {v['name']} in Human Design — Meaning, Gift & Shadow",
     f"Gate {g} ({v['name']}) in the {CENTER_NAME[c]} center: meaning, gift, shadow, its channel and the question it asks.",
     f"""<h1>Gate {g}: {esc(v['name'])}</h1><p class="lede">{esc(v['theme'])}</p>
<div class="facts"><div><b>Center</b><a href="/centers/{c}/">{esc(CENTER_NAME[c])}</a></div>
<div><b>Gift</b>{esc(v['gift'])}</div><div><b>Shadow</b>{esc(v['shadow'])}</div></div>
<section class="card"><h2>Reading Gate {g} in your chart</h2>
<p>If Gate {g} is activated but its channel partner is not, it works as a hanging gate: a consistent theme that looks for the other half in other people and transits. If the full channel is defined, the theme becomes a reliable part of how you operate. Personality activations (black) are conscious; design activations (red) run underneath and are often more obvious to others than to you.</p>
<p><b>The question Gate {g} asks:</b> {esc(v['question'])}</p>
<h2>Channel</h2><ul>{chans}</ul></section>
<p><a class="cta" href="/">See if Gate {g} is in your chart — free</a> · <a href="/gates/">All 64 gates</a></p>""",
     [(f"What does Gate {g} mean in Human Design?",v['theme']),
      (f"Which center is Gate {g} in?",f"Gate {g} sits in the {CENTER_NAME[c]} center.")])
# CHANNELS
chan_cards="".join(f'<a class="tile" href="/channels/{a}-{b}/"><b>{a}–{b} {esc(v["name"])}</b><span>{esc(CENTER_NAME[GATE_CENTER[a]])} → {esc(CENTER_NAME[GATE_CENTER[b]])}</span></a>' for (a,b),v in sorted(CHANNELS.items()))
add("/channels/","Human Design Channels: All 36 Channels Explained",
 "All 36 Human Design channels explained — the gate pairs that define centers and set your type.",
 "<h1>The 36 Human Design Channels</h1><p class='lede'>A channel forms when both of its gates are activated. Channels define centers, and defined centers set your type and authority.</p><div class='grid'>"+chan_cards+"</div><p><a class='cta' href='/'>See your channels — free chart</a></p>",
 [("How many channels are in Human Design?","36 channels connect the 64 gates across the nine centers."),
  ("What does a defined channel mean?","Both gates are activated, so the two centers it connects are defined and the theme is consistent in you.")])
for (a,b),v in sorted(CHANNELS.items()):
    add(f"/channels/{a}-{b}/",f"Channel {a}–{b} {v['name']} in Human Design",
     f"The {a}–{b} channel ({v['name']}) connecting {CENTER_NAME[GATE_CENTER[a]]} and {CENTER_NAME[GATE_CENTER[b]]}: meaning and how it shows up.",
     f"""<h1>Channel {a}–{b}: {esc(v['name'])}</h1><p class="lede">{esc(v['theme'])}</p>
<section class="card"><h2>The two gates</h2><ul>
<li><a href="/gates/{a}/">Gate {a} {esc(GATES[a]['name'])}</a> — {esc(CENTER_NAME[GATE_CENTER[a]])} center. {esc(GATES[a]['theme'])}</li>
<li><a href="/gates/{b}/">Gate {b} {esc(GATES[b]['name'])}</a> — {esc(CENTER_NAME[GATE_CENTER[b]])} center. {esc(GATES[b]['theme'])}</li></ul>
<p>When this channel is defined, both the {esc(CENTER_NAME[GATE_CENTER[a]])} and {esc(CENTER_NAME[GATE_CENTER[b]])} centers are colored in, and this theme operates consistently rather than depending on who is around you.</p></section>
<p><a class="cta" href="/">See your channels — free</a> · <a href="/channels/">All 36 channels</a></p>""",
     [(f"What is the {a}–{b} channel in Human Design?",v['theme'])])
# COMPATIBILITY
add("/compatibility/","Human Design Compatibility Calculator — Free, No Email",
 "Free Human Design compatibility: compare two charts, see electromagnetic channels, dominance and compromise themes. No email, calculated in your browser.",
 """<h1>Human Design Compatibility</h1><p class="lede">Enter two birth dates to see how your charts connect: electromagnetic channels (each holds one gate), dominance (one defines what the other lacks) and shared themes.</p>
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
add("/relationships/","Human Design Relationship Reports — Parent–Child, Couple & Business",
 "Human Design relationship synastry: parent–child, couple and business partner reports. Free preview of electromagnetic, compromise and dominance channels; full report $9.90.",
 f"""<section class="hero hero-small"><div class="hero-copy"><p class="eyebrow">Relationship Synastry</p>
<h1>How Do Your<br>Charts Connect?</h1>
<p class="lede">Two charts together create a third dynamic. Pick your relationship, run the free preview, then unlock the full written report for $9.90.</p></div></section>
<section class="rel-section">{REL_CARDS}</section>
<section class="card"><h2>What the free preview shows</h2><p>Both types and profiles, your connection themes — electromagnetic channels (each holds one gate), compromise channels (one defines what the other only touches), dominance themes and shared channels — plus which centers switch on when you are together.</p>
<p>Prefer a plain side-by-side? Use the free <a href="/compatibility/">compatibility calculator</a>.</p></section>""",
 [("How much is a relationship report?","$9.90 one-time per report, or included in the Yearly plan ($49/year). You sign in with Google, pay once, and the report unlocks on your account."),
  ("What is Human Design synastry?","Comparing two bodygraphs to see electromagnetic, compromise, dominance and companionship themes between two people.")])
REL_PAGES=[
 ("/parent-child/","Parent–Child Connection","Parent–Child Human Design Report — Understand Your Child by Design",
  "Parent–child Human Design synastry: free preview of how your charts connect, plus a $9.90 full report on guidance, discipline, learning and emotional needs.",
  "Parent","Child","See our connection — free preview",
  "Why your child melts down, resists, or needs to be asked instead of told is often written in the gap between your two designs.",
  ["Your child's type, strategy and authority — how to ask, guide and discipline without triggering resistance",
   "Electromagnetic channels between you: where you naturally complete each other (and spark)",
   "Compromise & dominance themes: where your defined centers condition your child's open ones",
   "Emotional & energy needs: sleep, food, environment and how your child recharges",
   "Learning style by profile, and school/homework guidance that fits it",
   "A one-page do / don't sheet for daily parenting"]),
 ("/couple/","Romantic Resonance","Couple Human Design Compatibility Report — Romantic Resonance",
  "Couple Human Design compatibility: free preview of electromagnetic, compromise and dominance channels, plus a $9.90 full relationship report.",
  "Partner A","Partner B","See our resonance — free preview",
  "Attraction in Human Design is mechanical: hanging gates looking for their other half. See exactly where you complete — and condition — each other.",
  ["Electromagnetic channels: your strongest attraction-and-friction circuits, decoded one by one",
   "Compromise channels: where one of you must bend, and how to do it without resentment",
   "Dominance & open-center amplification: who sets the emotional weather at home",
   "Decision-making as a couple: combining two authorities without gridlock",
   "Intimacy, communication and conflict-repair guidance by type pairing",
   "A one-page do / don't sheet for your relationship"]),
 ("/business-partner/","Business Synergy","Business Partner Human Design Report — Roles, Decisions & Money",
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
 "Free full Human Design chart and previews. One full report $9.90 one-time; Pro $6.99/month or $49/year best value for unlimited full reports. Google sign-in, cancel anytime.",
 """<h1>Pricing</h1><p class="lede">The chart and previews are free, complete, and stay free. You only pay for written interpretation — and there are exactly two ways to buy it, so there is no contradiction:</p>
<section class="card"><h2>One report, or unlimited?</h2>
<p><b>Single report — $9.90 one-time.</b> Unlocks one full report (parent–child, couple, business partner, or your personal report) on your account. No subscription, no auto-renewal, nothing to cancel.</p>
<p><b>Pro — $6.99/month or $49/year.</b> Unlimited full reports (all relationship reports + personal report) while your plan is active. From your second report onward, Pro Monthly already costs less than buying singles — that is the point of the subscription. Yearly is $4.08/month billed once a year, our best value.</p>
<p>Sign in with Google first so reports and plans attach to your account. <span data-pay-note></span></p></section>
<div class="pricing">
<div class="plan"><h2>Free</h2><p class="price">$0</p><ul><li>Full bodygraph: type, strategy, authority, profile</li><li>All centers, channels and 26 gate activations</li><li>Free relationship previews + compatibility comparison</li><li>No email, no account</li></ul><a class="cta" href="/">Get my free chart</a></div>
<div class="plan"><h2>Pro Monthly</h2><p class="price">$6.99<span>/month</span></p><ul><li>Everything in Free</li><li><b>Unlimited full reports</b>: parent–child, couple, business partner</li><li>Full personal report: work, relationships, decisions</li><li>Daily transit gate with plain-English note</li><li>Auto-renews monthly; cancel anytime by email 24h before renewal</li></ul><button data-buy="monthly">Start Pro Monthly — $6.99/mo</button></div>
<div class="plan best"><p class="badge">Best value</p><h2>Pro Yearly</h2><p class="price">$49<span>/year</span></p><ul><li>Everything in Pro Monthly</li><li>Unlimited full reports all year ($4.08/month)</li><li>Annual transit overview</li><li>Priority support at hello@humandesignchart.online</li><li>Auto-renews yearly; cancel anytime by email 24h before renewal</li></ul><button data-buy="yearly">Start Pro Yearly — $49/yr</button></div>
</div>
<section class="rel-section"><h2>Or buy a single report — $9.90 each</h2>
<p class="lede">One-time, per report, no auto-renewal. Free preview on every report page. Buying two or more? Pro Monthly is cheaper.</p>
{REL_CARDS}</section>
<section class="card"><h2>Refunds &amp; cancellation</h2><p>Single reports: refundable within 14 days if the full report has not been opened. Subscriptions auto-renew until cancelled; cancel by email to <a href="mailto:hello@humandesignchart.online">hello@humandesignchart.online</a> (subject: Cancel Pro) at least 24 hours before renewal and you keep access until the period ends. First subscription purchase refundable within 14 days if unused. Full policy: <a href="/refund/">refund policy</a> · <a href="/terms/">terms</a>.</p></section>""",
 [("Why is one report $9.90 but a month only $6.99?","They are two different products. $9.90 buys one report forever with no subscription. $6.99/month is a subscription: unlimited reports while active, auto-renewing until you cancel. If you want just one report and no subscription, buy the single; if you will read two or more, Pro is cheaper."),
  ("Do I need an account?","Not for the free chart or previews. Paid reports and Pro attach to a Google sign-in so you can reopen them anytime."),
  ("How do I cancel?","Email hello@humandesignchart.online with subject Cancel Pro at least 24 hours before renewal. Access continues to the end of the paid period."),
  ("Is the chart really free?","Yes — the complete chart and relationship previews are free with no email. Paid options add written interpretation only.")])
# ACCOUNT + REFUND (noindex handled by exclusion from sitemap below)
add("/account/","Your Account — Human Design Chart",
 "Your Human Design Chart account: plan, expiry, unlocked reports.",
 """<h1>Your Account</h1><section class="card" id="account-box"><p>Loading your account…</p></section>
<section class="card"><h2>Plans &amp; reports</h2><p>Single full report $9.90 one-time · Pro Monthly $6.99/month · Pro Yearly $49/year (best value). <a href="/pricing/">Compare on the pricing page</a>.</p>
<p class="fine">Cancel Pro anytime: email <a href="mailto:hello@humandesignchart.online">hello@humandesignchart.online</a> subject Cancel Pro, at least 24 hours before renewal.</p></section>""")
add("/refund/","Refund Policy — Human Design Chart",
 "Refund policy: 14-day unused refunds for single reports and first subscription purchase; cancellation by email.",
 """<h1>Refund Policy</h1><section class="card">
<p><b>Single report ($9.90 one-time):</b> refundable within 14 days of purchase if the full report has not been opened on your account.</p>
<p><b>Pro subscription ($6.99/month or $49/year):</b> first purchase refundable within 14 days if no full report has been opened. Subscriptions auto-renew until cancelled; cancel by email to hello@humandesignchart.online (subject: Cancel Pro) at least 24 hours before renewal — access continues until the end of the paid period, and renewal charges after a timely cancellation are refunded.</p>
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
<a class="tile" href="/gates/"><b>64 Gates</b></a><a class="tile" href="/channels/"><b>36 Channels</b></a></div>
<h2>Types</h2><div class="grid">{type_cards}</div>""")
add("/no-email-generator/","Human Design Chart Without Email — Free Generator",
 "Generate your Human Design chart without giving an email address. Full bodygraph, calculated in your browser.",
 f"""<h1>Human Design Chart — No Email</h1><p class="lede">Most chart sites trade your chart for your inbox. This one does not: full bodygraph, no email, no account.</p>{FORM}""")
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
<p><b>Email.</b> If you write to hello@humandesignchart.online we use your address only to reply and to process cancellation or refund requests.</p>
<p><b>Retention and deletion.</b> Account data is kept while your account or plan is active. Email hello@humandesignchart.online to request access, correction or deletion of your data; we delete account records within 30 days except records we must keep for tax or fraud prevention.</p>
<p><b>Sharing.</b> We do not sell personal data. Data is shared only with the processors named above (Google sign-in and analytics, Microsoft Clarity, Waffo payments, Cloudflare hosting) as needed to run the site.</p>
<p><b>Children.</b> The service is for adults; we do not knowingly collect data from children under 16.</p>
<p><b>Changes.</b> Material changes will be posted on this page with a new effective date. Questions: hello@humandesignchart.online. See also our <a href="/terms/">Terms of Service</a> and <a href="/refund/">Refund Policy</a>.</p></section>""")
add("/terms/","Terms of Use — Human Design Chart",
 "Terms of use: entertainment and self-reflection only; $9.90 single reports, Pro $6.99/month or $49/year auto-renewing, cancel by email.",
 """<h1>Terms of Use</h1><section class="card"><p>This site provides Human Design charts and educational content for self-reflection and entertainment. Human Design is not a science; nothing here is medical, psychological, legal or financial advice, and no outcome is promised.</p>
<p>Charts are calculated from the birth data you enter; accuracy depends on that data, especially birth time and timezone. You may use your own chart results freely; please do not scrape the site or misrepresent its content as your own.</p>
<p><b>Paid options.</b> A single full report costs $9.90 one-time with no auto-renewal. Pro costs $6.99/month or $49/year, includes unlimited full reports while active, and auto-renews until cancelled. Cancel by email to hello@humandesignchart.online (subject: Cancel Pro) at least 24 hours before renewal; access continues to the end of the paid period. Refunds follow our <a href="/refund/">refund policy</a> (14 days if unused). We may suspend or terminate access without refund for abuse, fraud or unlawful use, and may report unlawful activity to the relevant authorities.</p></section>""")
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
blog_cards="".join(f'<a class="tile" href="/blog/{s}/"><b>{esc(t)}</b><span>{esc(d)}</span></a>' for s,(t,d,_) in BLOG.items())
add("/blog/","Human Design Blog — Guides and Explainers",
 "Human Design guides: types, centers, authority, compatibility and deconditioning.",
 "<h1>Human Design Blog</h1><div class='grid'>"+blog_cards+"</div>")
for s,(t,d,link) in BLOG.items():
    add(f"/blog/{s}/",t+" — Human Design Guide",d,
     f"""<h1>{esc(t)}</h1><p class="lede">{esc(d)}</p>
<section class="card"><p>This guide has been expanded into our main library, where it is kept up to date with the full reference material.</p>
<p><a class="cta" href="{link}">Read the full guide</a> · <a href="/">Get your free chart</a></p></section>""")
# WRITE
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
for path,title,desc,body,faq in pages:
    dest=os.path.join(OUT,path.strip("/"),"index.html") if path!="/" else os.path.join(OUT,"index.html")
    os.makedirs(os.path.dirname(dest),exist_ok=True)
    open(dest,"w").write(render(path,title,desc,body,faq))
for f in ("hd.js","style.css","app.js","account.js","wrangler.toml"):
    shutil.copy(os.path.join(os.path.dirname(OUT),f),os.path.join(OUT,f))
shutil.copytree(os.path.join(os.path.dirname(OUT),"functions"),os.path.join(OUT,"functions"))
urls=[p[0] for p in pages if p[0]!="/account/"]
sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+\
 "".join(f"<url><loc>{BASE}{u}</loc><lastmod>2026-12-25</lastmod></url>\n" for u in urls)+"</urlset>\n"
open(os.path.join(OUT,"sitemap.xml"),"w").write(sitemap)
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(OUT,"llms.txt"),"w").write(f"# Human Design Chart\nFree Human Design chart calculator, no email. Library: types, profiles, authorities, centers, 64 gates, 36 channels.\n- {BASE}/\n- {BASE}/types/\n- {BASE}/gates/\n- {BASE}/channels/\n- {BASE}/relationships/\n- {BASE}/parent-child/\n- {BASE}/couple/\n- {BASE}/business-partner/\n")
open(os.path.join(OUT,"favicon.svg"),"w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="#1b1035"/><path d="M50 12 L88 82 L12 82 Z" fill="none" stroke="#f5c542" stroke-width="6"/><circle cx="50" cy="58" r="10" fill="#f5c542"/></svg>')
open(os.path.join(OUT,"_redirects"),"w").write("/synastry /compatibility/ 301\n/synastry/ /compatibility/ 301\n")
open(os.path.join(OUT,"404.html"),"w").write(render("/404/","Page Not Found — Human Design Chart","Page not found.",
 "<h1>Page not found</h1><p><a class='cta' href='/'>Get your free chart</a></p>",[]))
print("pages",len(pages))

#!/usr/bin/env python3
"""Multilingual core pages (2026-12-29): es/pt/de/fr/it/nl/pl.
Layered like matrixdestiny.io: each language gets home (real HD calculator),
pricing, types, compatibility, guide hub, matrix page. English site untouched.
"""
from i18n_content_es_pt import CONTENT as _ES_PT
from i18n_content_de_fr import CONTENT as _DE_FR
from i18n_content_it_nl_pl import CONTENT as _IT_NL_PL
from matrix_pages import tool as matrix_tool

CONTENT = {}
for _d in (_ES_PT, _DE_FR, _IT_NL_PL):
    CONTENT.update(_d)
LANG_ORDER = ["en", "es", "pt", "de", "fr", "it", "nl", "pl"]
HREFLANG = {"en": "en", "es": "es", "pt": "pt-BR", "de": "de", "fr": "fr",
            "it": "it", "nl": "nl", "pl": "pl"}
MATRIX_SLUG = {"es": "matriz-del-destino", "pt": "matriz-do-destino",
               "de": "schicksalsmatrix-rechner", "fr": "matrice-du-destin",
               "it": "matrice-del-destino", "nl": "bestemmingsmatrix",
               "pl": "matryca-losu"}
# page key -> path per language (en first)
def page_path(lang, key):
    if lang == "en":
        return {"home": "/", "pricing": "/pricing/", "types": "/types/",
                "compat": "/compatibility/", "guide": "/what-is-human-design/",
                "matrix": "/matrix-of-destiny-calculator/"}[key]
    if key == "home":
        return f"/{lang}/"
    if key == "matrix":
        return f"/{lang}/{MATRIX_SLUG[lang]}/"
    return f"/{lang}/{key}/"

def alternates(key):
    return [(HREFLANG[l], page_path(l, key)) for l in LANG_ORDER] + \
           [("x-default", page_path("en", key))]

TZ = [(-8, "Los Angeles"), (-7, "Denver / Phoenix"), (-6, "Chicago / Mexico City"),
      (-5, "New York / Toronto"), (-4, "Atlantic / Santiago"), (-3, "São Paulo / Buenos Aires"),
      (0, "London / Lisbon"), (1, "Berlin / Paris / Madrid / Rome / Amsterdam / Warsaw"),
      (2, "Athens / Cairo"), (3, "Istanbul"), (4, "Dubai"), (5.5, "India"),
      (7, "Bangkok / Jakarta"), (8, "Beijing / Singapore / Perth"), (9, "Tokyo / Seoul"),
      (10, "Sydney"), (12, "Auckland")]

def _date_fields(f, prefix):
    days = "".join(f'<option value="{d}">{d}</option>' for d in range(1, 32))
    months = "".join(f'<option value="{i+1}">{m}</option>' for i, m in enumerate(f["months"]))
    years = "".join(f'<option value="{y}">{y}</option>' for y in range(2026, 1919, -1))
    return (f'<span class="mx-date">'
            f'<select id="{prefix}d" aria-label="{f["day"]}" required><option value="">{f["day"]}</option>{days}</select>'
            f'<select id="{prefix}m" aria-label="{f["month"]}" required><option value="">{f["month"]}</option>{months}</select>'
            f'<select id="{prefix}y" aria-label="{f["year"]}" required><option value="">{f["year"]}</option>{years}</select></span>')

def _time_fields(f, prefix):
    hours = "".join(f'<option value="{h}"{" selected" if h == 12 else ""}>{h:02d}</option>' for h in range(24))
    mins = "".join(f'<option value="{m}"{" selected" if m == 0 else ""}>{m:02d}</option>' for m in range(0, 60, 5))
    return (f'<span class="mx-date">'
            f'<select id="{prefix}hh" aria-label="{f["hour"]}">{hours}</select>'
            f'<select id="{prefix}mm" aria-label="{f["minute"]}">{mins}</select></span>')

def _tz_select(f, prefix, default=1):
    opts = "".join(f'<option value="{v}"{" selected" if v == default else ""}>{n} (UTC{v:+g})</option>' for v, n in TZ)
    return f'<select id="{prefix}tz">{opts}</select>'

def chart_form(lang):
    f = CONTENT[lang]["form"]
    default_tz = -3 if lang == "pt" else (-6 if lang == "es" else 1)
    return f"""<form id="chart-form" class="tool" data-lang="{lang}">
<label>{f['birth_date']} {_date_fields(f, 'b')}</label>
<label>{f['birth_time']} {_time_fields(f, 'b')}</label>
<label>{f['timezone']} {_tz_select(f, 'b', default_tz)}</label>
<label class="check"><input type="checkbox" id="notime"> {f['notime']}</label>
<button type="submit">{f['submit']}</button>
<p class="fine">{f['fine']}</p>
</form><div id="result" aria-live="polite"></div>"""

def compat_form(lang):
    f = CONTENT[lang]["form"]
    default_tz = -3 if lang == "pt" else (-6 if lang == "es" else 1)
    def person(prefix, label):
        return f"""<fieldset><legend>{label}</legend>
<label>{f['birth_date']} {_date_fields(f, prefix)}</label>
<label>{f['birth_time']} {_time_fields(f, prefix)}</label>
<label>{f['timezone']} {_tz_select(f, prefix, default_tz)}</label></fieldset>"""
    return f"""<form id="compat-form" class="tool" data-lang="{lang}">
{person('a', f['person_a'])}{person('b2', f['person_b'])}
<button type="submit">{f['compat_submit']}</button>
<p class="fine">{f['fine']}</p></form><div id="compat-result" aria-live="polite"></div>"""

def _fill(html, lang):
    return html.replace("{L}compatibility/", f"/{lang}/compat/").replace("{L}", f"/{lang}/")

def _sections(sections, lang):
    return "".join(f'<section class="card"><h2>{h}</h2>{_fill(b, lang)}</section>'
                   for h, b in sections)

def build(add):
    for lang in LANG_ORDER[1:]:
        c = CONTENT[lang]
        hl = HREFLANG[lang]
        # HOME
        h = c["home"]
        points = "".join(f"<li>{p}</li>" for p in h["points"])
        add(page_path(lang, "home"), h["title"], h["desc"],
            f"""<section class="hero"><div class="hero-copy">
<p class="eyebrow">{h['eyebrow']}</p>
<h1>{h['h1']}</h1>
<p class="lede">{h['lede']}</p>
<ul class="hero-points">{points}</ul>
</div><div class="hero-tool">{chart_form(lang)}</div></section>
{_sections(h['sections'], lang)}""",
            h["faq"], lang=hl, alternates=alternates("home"))
        # PRICING
        p = c["pricing"]
        cards = ""
        for name, price, feats, btn, plan, badge in p["cards"]:
            lis = "".join(f"<li>{x}</li>" for x in feats)
            badge_html = f'<span class="badge">{badge}</span>' if badge else ""
            if plan:
                action = f'<button data-buy="{plan}">{btn}</button>'
            else:
                action = f'<a class="cta cta-free" href="/{lang}/">{btn}</a>'
            cards += (f'<div class="plan{" best" if badge else ""}">{badge_html}<h2>{name}</h2>'
                      f'<p class="price">{price}</p><ul>{lis}</ul>{action}</div>')
        add(page_path(lang, "pricing"), p["title"], p["desc"],
            f"""<h1>{p['h1']}</h1><p class="lede">{p['lede']}</p>
<section class="card"><h2>{p['explain_h2']}</h2>{_fill(p['explain'], lang)}<p><span data-pay-note></span></p></section>
<div class="pricing">{cards}</div>""",
            p["faq"], lang=hl, alternates=alternates("pricing"))
        # TYPES
        t = c["types"]
        items = "".join(
            f'<section class="card"><h2>{name}</h2><p class="eyebrow">{share} · {strategy}</p>{_fill(body, lang)}</section>'
            for name, share, strategy, body in t["items"])
        add(page_path(lang, "types"), t["title"], t["desc"],
            f"<h1>{t['h1']}</h1><p class='lede'>{t['lede']}</p>{items}"
            f"<p><a class='cta' href='/{lang}/'>{c['form']['submit']}</a></p>",
            t["faq"], lang=hl, alternates=alternates("types"))
        # COMPAT
        cp = c["compat"]
        add(page_path(lang, "compat"), cp["title"], cp["desc"],
            f"""<section class="hero hero-small"><div class="hero-copy">
<h1>{cp['h1']}</h1><p class="lede">{cp['lede']}</p></div>
<div class="hero-tool">{compat_form(lang)}</div></section>
{_sections(cp['sections'], lang)}""",
            cp["faq"], lang=hl, alternates=alternates("compat"))
        # GUIDE
        g = c["guide"]
        add(page_path(lang, "guide"), g["title"], g["desc"],
            f"<h1>{g['h1']}</h1><p class='lede'>{g['lede']}</p>{_sections(g['sections'], lang)}"
            f"<p><a class='cta' href='/{lang}/'>{c['form']['submit']}</a></p>",
            g["faq"], lang=hl, alternates=alternates("guide"))
        # MATRIX (es/pt already built by matrix_pages)
        m = c.get("matrix")
        if m:
            add(page_path(lang, "matrix"), m["title"], m["desc"],
                f"""<section class="mx-hero"><p class="eyebrow">{m['eyebrow']}</p>
<h1>{m['h1']}</h1><p class="lede">{m['lede']}</p>
{matrix_tool(lang=lang)}
<p class="mx-note">{m['example']}</p></section>
{_sections(m['sections'], lang)}""",
                m["faq"], lang=hl, alternates=alternates("matrix"))

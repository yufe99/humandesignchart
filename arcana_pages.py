#!/usr/bin/env python3
"""Arcana calculator cluster (2026-12-29) — year-end 2027 window.
Reuses matrix.js arcana handler + 22-arcana data. Handwritten per page."""
from matrix_pages import ARCANA, FUNNEL, arcana_table

LINKS = """<nav class="mx-links"><a href="/arcana-calculator/">Arcana calculator</a><a href="/2027-arcana-calculator/">2027 arcana</a><a href="/what-is-my-arcana/">What is my arcana?</a><a href="/arcana-number-calculator/">Arcana number</a><a href="/matrix-of-destiny-calculator/">Matrix of Destiny</a><a href="/matrix-destiny-compatibility/">Compatibility</a><a href="/destiny-matrix-reading/">Reading guide</a><a href="/es/calculadora-de-arcanos/">Español</a><a href="/pt/calculadora-de-arcanos/">Português</a></nav>"""

DMY = {
 "en": ("Day","Month","Year",["January","February","March","April","May","June","July","August","September","October","November","December"],
        "Your birth date","Calculate my arcana","Try the example","Free · no sign-up · calculated in your browser, nothing uploaded."),
 "es": ("Día","Mes","Año",["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"],
        "Tu fecha de nacimiento","Calcular mi arcano","Probar el ejemplo","Gratis · sin registro · se calcula en tu navegador, nada se sube."),
 "pt": ("Dia","Mês","Ano",["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"],
        "Sua data de nascimento","Calcular meu arcano","Testar o exemplo","Grátis · sem cadastro · calculado no seu navegador, nada é enviado."),
}

def tool(lang="en", example="1990-03-14"):
    d = DMY[lang]
    days = "".join(f'<option value="{i}">{i}</option>' for i in range(1,32))
    months = "".join(f'<option value="{i+1}">{m}</option>' for i,m in enumerate(d[3]))
    years = "".join(f'<option value="{y}">{y}</option>' for y in range(2026,1919,-1))
    fields = (f'<span class="mx-date"><select name="d1_d" aria-label="{d[0]}" required><option value="">{d[0]}</option>{days}</select>'
              f'<select name="d1_m" aria-label="{d[1]}" required><option value="">{d[1]}</option>{months}</select>'
              f'<select name="d1_y" aria-label="{d[2]}" required><option value="">{d[2]}</option>{years}</select></span>')
    return (f'<form class="tool mx-tool" data-arcana="{lang}" data-out="arc-result">'
            f'<label>{d[4]} {fields}</label><button type="submit">{d[5]}</button>'
            f'<button type="button" class="mx-example" data-example="{example}">{d[6]} ({example})</button>'
            f'<p class="fine">{d[7]}</p></form><div id="arc-result" aria-live="polite"></div>'
            f'<script src="/matrix.js" defer></script>')

ALTS = [("en","/arcana-calculator/"),("es","/es/calculadora-de-arcanos/"),
        ("pt-BR","/pt/calculadora-de-arcanos/"),("x-default","/arcana-calculator/")]

CROSS_RZ = """<section class="card"><h2>Your arcana is the year. Your sign is the map.</h2>
<p>An arcana tells you the theme of a year; astrology tells you where that theme plays out best. If you have ever wondered whether a different city would suit your chart better, our sister site <a href="https://realzodiactest.com/zodiac-city-match/">RealZodiacTest</a> runs a free Cosmic City Match quiz — your sign plus 18 lifestyle questions against 30 US cities, your #1 match revealed free. Planning 2027 with someone else? Check how your signs actually fit on the free <a href="https://realzodiactest.com/zodiac-compatibility/">zodiac compatibility test</a> (all 78 pairs, love/communication/trust scores), or pull your <a href="https://realzodiactest.com/big-three-calculator/">Sun, Moon and Rising signs</a> from a real ephemeris. Same deal as here: calculations free, deep written reports are the paid part.</p></section>"""

YEAR_TABLE_INTRO = """<section class="card"><h2>All 22 arcanas as a year theme</h2>
<p>Whatever number the calculator gives you for 2027, read it in three passes: the gift first (what the year rewards), the watch-out second (how the same energy trips you), and one concrete practice third. A year arcana is weather, not fate — it describes the prevailing wind, and you still steer.</p></section>"""

# --- Projector page enrichment (2027-01-01) ------------------------------
# /types/projector/ (and the type pages that should link to it) are generated
# by build.py's TYPES loop. That file is outside this task's write scope, so
# the richer Projector body, its FAQ and the cross-links are patched into the
# same page list here, after build.py has registered those pages. Only those
# four pages change; H1, canonical, routes, language and analytics do not.
PROJECTOR_FAQ = [
    ("What is a Human Design Projector?",
     "A Projector is one of the five Human Design types: a chart with no defined Sacral center and no motor connected to the Throat. The strategy is to wait for the invitation, the signature is success and the not-self theme is bitterness. Projectors are the guides and advisers of the system — roughly one in five people."),
    ("How does a Projector make decisions?",
     "By inner authority, not by the mind. Depending on which centers are defined, that means emotional clarity over time (Solar Plexus), splenic intuition in the moment, ego or self-projected authority, or mental and environmental authority when no inner authority is defined. The mind is for processing, not for deciding."),
    ("Why does a Projector feel bitter or exhausted?",
     "Bitterness is the Projector not-self theme: it shows up when guidance is offered before it is asked for, or when a Projector pushes like a Generator to prove their worth. Exhaustion usually means working without recognition or invitation, or running a pace the design was never meant to sustain."),
    ("Can a Projector have a normal career and family life?",
     "Yes — the route is just different. Projectors succeed where their insight is recognised and invited: consulting, coaching, design, strategy, analysis, teaching. At home the same rule applies: advice lands when it is asked for, not when it is pushed."),
    ("What does 'wait for the invitation' actually mean?",
     "It means do not initiate guidance or commit your energy before someone asks. You can still study, train, publish and make yourself easy to find; what you wait for is the request. It is a timing rule for energy and advice, not a rule against having a life."),
]

PROJECTOR_LINKS = {
    "/types/": '<section class="card"><h2>Deep dive: the Projector</h2><p>The <a href="/types/projector/">Human Design Projector</a> page covers strategy, signature and not-self theme, energy management across defined and open centers, relationships, work and the common misconceptions — plus the full FAQ.</p></section>',
    "/chart-reading/": '<section class="card"><h2>Reading a Projector chart</h2><p>For a worked example of the reading order above, see the <a href="/types/projector/">Human Design Projector</a> page: strategy, signature, not-self theme, defined and open centers, work and relationships.</p></section>',
    "/types/generator/": '<section class="card"><h2>See also: Projector</h2><p>This page covers the sacral Generator; its non-sacral counterpart is the <a href="/types/projector/">Human Design Projector</a> — wait for the invitation, success as signature, bitterness as not-self theme. Or browse <a href="/types/">all five types</a>.</p></section>',
}

def _projector_body(esc, v):
    strengths = "".join(f"<li>{esc(s)}</li>" for s in v.get("strengths", []))
    pitfalls = "".join(f"<li>{esc(s)}</li>" for s in v.get("pitfalls", []))
    return f"""<h1>Human Design {esc(v['name'])}</h1><p class="lede">{esc(v['summary'])}</p>
<div class="facts"><div><b>Share</b>{esc(v['share'])}</div><div><b>Strategy</b>{esc(v['strategy'])}</div>
<div><b>Signature</b>{esc(v['signature'])}</div><div><b>Not-self</b>{esc(v['not_self'])}</div><div><b>Aura</b>{esc(v['aura'])}</div></div>
<section class="card"><h2>Strengths</h2><ul>{strengths}</ul>
<h2>Common pitfalls</h2><ul>{pitfalls}</ul></section>
<section class="card"><h2>At work</h2><p>{esc(v['work'])}</p><h2>In relationships</h2><p>{esc(v['relationships'])}</p></section>
<section class="card"><h2>Strategy: wait for the invitation</h2>
<p>The Projector strategy is to wait for the invitation. It is the most misunderstood sentence in Human Design, because "wait" sounds like doing nothing. What it actually means is mechanical: a Projector's aura is focused and absorbing — it takes other people in and sees them more clearly than they see themselves. That insight is real, and it is also why unsolicited guidance so often lands badly. Advice offered before it is asked for reads as pressure, criticism or interference, and the Projector is the one who pays for it in rejection and burnout.</p>
<p>Waiting for the invitation means letting recognition arrive first. You can still study, train, publish, build a reputation, be visible and make yourself easy to find — none of that is initiating. What you hold back is the delivery of guidance and the commitment of your energy until someone asks, hires, books or invites you. The invitation is not a formality; it is the signal that your insight has somewhere to land.</p>
<p>Recognition is the other half of the mechanic. The invitation rarely comes from a stranger who has not noticed you; it comes from someone who has seen how you think. So the practical Projector advice is to become known for one thing and let people come to it, rather than broadcasting in all directions and hoping something sticks.</p></section>
<section class="card"><h2>Signature and not-self theme: success and bitterness</h2>
<p>The Projector signature is <b>success</b> — the felt sense of being recognised, of your guidance being taken up, of energy returning instead of draining. The not-self theme is <b>bitterness</b>: the sour, resentful feeling that builds when you give and give and nobody asked, or when you push like a Generator and meet resistance.</p>
<p>Bitterness is the most useful alarm a Projector has. It is not a personality flaw and not something to argue yourself out of; it is feedback that the timing was wrong — an uninvited offer, a role taken on to prove your worth, or a pace borrowed from someone else's design. When it shows up, ask a mechanical question rather than a moral one: who asked for this? If nobody did, stop offering and wait for the request.</p></section>
<section class="card"><h2>Energy management: defined and open centers</h2>
<p>A Projector has no defined Sacral center and no motor connected to the Throat. That single fact explains most of the energy advice: your energy is not the renewable, all-day battery that sacral types run on. It is focused, penetrative and best spent in concentrated sessions with real recovery between them.</p>
<p>Defined centers are the parts of you that stay consistent — where your reliable authority, your gift and your stamina live, and where you can afford to work from. Open centers are where you take in and amplify other people. For a Projector that matters more than for most, because an open Sacral amplifies the sacral energy around it and does not know when to stop: you can work a long day in a room full of Generators, feel fine, and then crash for a week without seeing the connection.</p>
<ul>
<li><b>Defined centers</b> — work from these. They are what people recognise when they invite you.</li>
<li><b>Open centers</b> — treat what you feel there as information, not obligation. Much of it is borrowed; check whether it is still true when you leave the room.</li>
<li><b>Rest is part of the design, not a failure of it.</b> Projectors are built for depth, not duration. Schedule recovery before you need it.</li>
<li><b>Environment matters more than willpower.</b> An open center will happily amplify a pace you could never sustain alone.</li>
</ul>
<p>This is a reflection tool, not medical advice. If you are tired all the time, that is information about pacing and recognition rather than a diagnosis — and persistent fatigue is worth a doctor's appointment, not a chart.</p></section>
<section class="card"><h2>Projectors in relationships</h2>
<p>In relationships the invitation becomes a daily practice rather than a career strategy. A Projector usually sees what is going on with a partner, a friend or a child quite clearly — and the fastest way to damage the relationship is to say it before it has been asked for. Wait to be invited into the conversation, then say it fully.</p>
<p>The other side of the mechanic is recognition. Projectors thrive with people who value their perspective and ask for it, and wilt with people who hear their advice as nagging or who need constant output to feel loved. Because open centers amplify, a Projector can easily mistake a partner's emotional weather for their own; asking whether a feeling was there before the other person walked in is a simple and surprisingly reliable test.</p>
<p>Projectors also need time that is genuinely theirs. Because the aura absorbs, time alone is not antisocial — it is how borrowed material gets sorted out and handed back.</p></section>
<section class="card"><h2>Projectors at work</h2>
<p>Projectors are the natural guides of the system, but the route to that role runs through recognition rather than through volume of output. The work that suits a Projector is work where insight is the product: consulting, coaching, strategy, design, analysis, teaching, advising — anything where someone is paying for how you see rather than how long you stay.</p>
<ul>
<li><b>Get invited.</b> Apply for the specific role, pitch the specific problem, answer the question that was actually asked. Unsolicited proposals are the classic Projector energy leak.</li>
<li><b>Do not compete on hours.</b> In a workplace built for sacral energy, a Projector who tries to out-work everyone burns out and gets judged for it. Compete on the quality of your insight instead.</li>
<li><b>Build a reputation people can invite.</b> Visible expertise is how recognition arrives; publishing, teaching and doing good work in public is not initiating, it is making the invitation possible.</li>
<li><b>Protect recovery.</b> Deep work in focused blocks, with real gaps between them — that is how this design is meant to run.</li>
</ul></section>
<section class="card"><h2>Common misconceptions about Projectors</h2>
<ul>
<li><b>"Projectors are lazy."</b> No defined Sacral does not mean no energy. It means energy that is focused and non-renewable in the sacral sense — so pushing for long hours costs more and recovers slower.</li>
<li><b>"Waiting for the invitation means doing nothing."</b> You still train, build, publish and make yourself findable. What you hold back is uninvited guidance and premature commitment.</li>
<li><b>"Projectors can't lead."</b> They can, and often do — as guides, managers and advisers. The difference is that the role arrives through recognition, not through taking charge.</li>
<li><b>"Projectors are passive or shy."</b> Type describes mechanics, not personality. A loud, sociable person can be a Projector; a quiet one can be a Generator.</li>
<li><b>"Projectors need permission for everything."</b> The invitation is about guidance and energy commitment. Daily life, small choices and your own projects do not need anyone's approval.</li>
<li><b>"Bitterness means you're a negative person."</b> It is the not-self signal that the timing was wrong — useful information, not a character verdict.</li>
<li><b>"Projectors are the rare type."</b> They are roughly one in five people. The genuinely rare type is the Reflector, at about one percent.</li>
</ul></section>
<section class="card"><h2>Check it on your own chart</h2>
<p>Type is calculated, not guessed: run the <a href="/">free Human Design chart calculator</a> and look at whether the Sacral center is defined and whether a motor reaches the Throat. Then read the result in order with the <a href="/chart-reading/">chart reading guide</a>, and find your decision process on the <a href="/authorities/">inner authority</a> page. Comparing two people? Use the <a href="/compatibility/">compatibility calculator</a>.</p></section>
<p><a class="cta" href="/">Check if this is your type — free chart</a> · <a href="/chart-reading/">Read your chart step by step</a> · <a href="/types/">All five types</a></p>"""

def _enrich_type_pages(add):
    g = getattr(add, "__globals__", None)
    if not isinstance(g, dict):
        return
    pages = g.get("pages")
    types = g.get("TYPES")
    esc = g.get("esc")
    if not isinstance(pages, list) or not isinstance(types, dict) or not callable(esc):
        return
    v = types.get("projector")
    if not isinstance(v, dict):
        return
    updated = []
    for page in pages:
        if not (isinstance(page, tuple) and len(page) == 7):
            updated.append(page)
            continue
        path, title, desc, body, faq, lang, alternates = page
        if path == "/types/projector/":
            updated.append((path, title, desc, _projector_body(esc, v), PROJECTOR_FAQ, lang, alternates))
        elif path in PROJECTOR_LINKS and isinstance(body, str):
            updated.append((path, title, desc, body + PROJECTOR_LINKS[path], faq, lang, alternates))
        else:
            updated.append(page)
    pages[:] = updated

def build(add):
    # 1 MAIN
    add("/arcana-calculator/",
      "Arcana Calculator — Personal & 2027 Arcana, Free",
      "Free arcana calculator: personal, talent, center and 2027 year arcana from your birth date, with gift/shadow readings. No sign-up.",
      f"""<section class="mx-hero"><p class="eyebrow">Free · No sign-up · Full result</p>
<h1>Arcana Calculator</h1>
<p class="lede">One birth date, four numbers that matter: your personal arcana, your talent arcana, your center arcana — and the arcana that colors your 2027. All 22 Major Arcana, calculated in your browser, nothing uploaded.</p>
{tool()}
<p class="mx-note"><b>Example, so you can check us:</b> born 14 March 1990 → personal arcana <b>14 Temperance</b>, talent <b>3 The Empress</b>, center <b>9 The Hermit</b>, and 2027 arcana <b>10 Wheel of Fortune</b> (14 + 3 + 11 = 28 → 2+8 = 10). Run it above and compare.</p>
{LINKS}</section>
<section class="card"><h2>What an arcana calculator actually calculates</h2>
<p>“Arcana” here means the 22 Major Arcana of the tarot, numbered 1 to 22 in the Marseille order used by Natalia Ladini's Matrix of Destiny: 8 is Justice, 11 is Strength, 22 is The Fool. Every position in that system holds one of these numbers, and the arcana calculator is simply the front door — it pulls the positions people ask about most out of the full octagram and shows them first.</p>
<ul>
<li><b>Personal arcana</b> — your birth day, reduced if above 22 (29 → 11, 31 → 4). The energy people meet first, and the one you default to under pressure.</li>
<li><b>Talent arcana</b> — your birth month, as-is. The gift that showed up before anyone trained you.</li>
<li><b>Center arcana</b> — day + month + year-digits + life task, reduced. Your soul-comfort zone; the number the whole <a href="/matrix-of-destiny-calculator/">Matrix of Destiny chart</a> is built around.</li>
<li><b>Year arcana</b> — personal arcana + birth month + the year's digit sum. For 2027 that is +11, because 2+0+2+7 = 11, Strength. Everyone shares the collective 11; your personal result is how that soft-power year lands on your particular birthday.</li>
</ul>
<p>One rule runs through everything: <b>above 22, add the digits</b>. 28 becomes 10, 40 becomes 4, 22 stays 22. Some schools subtract 22 instead (28 → 6), which is why another site may hand you a different number — the arithmetic is published here so you can reproduce ours by hand.</p></section>
<section class="card"><h2>How to read your result without over-reading it</h2>
<p>Start with the center, not the flashy year number. The center is the room you live in; the year arcana is this year's weather outside the window. A Hermit center (9) in a Wheel of Fortune year (10) is not “luck arrives, abandon solitude” — it is closer to “the turns come to you while you are doing deep work, so stay reachable.” Then check the personal arcana for how you will instinctively respond, and the talent for what you can lean on when the year gets loud.</p>
<p>The month-by-month preview and ten-year timeline under your result use the same published formula, rolled forward. Treat them as a planning rhythm — which months ask for visibility, which for repair — not as a forecast. If you want the love and money lines too, they live on the full <a href="/matrix-of-destiny-calculator/">matrix chart</a>; if you are comparing two people, use the <a href="/matrix-destiny-compatibility/">compatibility calculator</a>. New to the vocabulary? <a href="/what-is-my-arcana/">What is my arcana?</a> explains each position in plain language, and the <a href="/2027-arcana-calculator/">2027 arcana page</a> goes deep on the year itself.</p></section>
{YEAR_TABLE_INTRO}
{arcana_table()}
{CROSS_RZ}
{FUNNEL}""",
      [("What is an arcana calculator?","A tool that turns your birth date into Major Arcana numbers (1–22) using Matrix of Destiny arithmetic: personal arcana from the birth day, talent from the month, center from the full date, and a year arcana for a chosen year such as 2027."),
       ("How is my 2027 arcana calculated?","Reduce your birth day to 22 or below, add your birth month, add 11 (2+0+2+7), then reduce again by adding digits if the total is above 22. Example: 14 March → 14+3+11=28 → 10, Wheel of Fortune."),
       ("Do I need my birth time or place?","No. Only the calendar date is used. Time and place change nothing in this system."),
       ("Why did another site give me a different arcana?","Different schools: some subtract 22 instead of adding digits, tarot year-card readers add month+day+year in full, and age-ring readers use 15-month life segments. The formula used here is printed on the page so you can verify it."),
       ("Is the full result free?","Yes — personal, talent, center and 2027 arcanas with gift/shadow readings, the monthly preview and the ten-year timeline are free, no account or email. Paid reports add written Human Design interpretation.")],
      alternates=ALTS)

    # 2 2027 YEAR PAGE
    add("/2027-arcana-calculator/",
      "2027 Arcana Calculator — Your Year Arcana, Free",
      "Your 2027 arcana from your birth date: reduce(day)+month+11, gift/shadow reading, monthly preview, ten-year timeline. Free.",
      f"""<section class="mx-hero"><p class="eyebrow">Free · 2027 year theme · No sign-up</p>
<h1>2027 Arcana Calculator</h1>
<p class="lede">2027 adds up to 11 — Strength, the soft-power arcana — for everyone. Your birth date decides how that year actually lands on you. Enter it and get your personal 2027 arcana, a month-by-month preview, and the next ten years in one line.</p>
{tool(example="1988-04-10")}
<p class="mx-note"><b>Example:</b> born 10 April → 10 + 4 + 11 = 25 → 2+5 = <b>7 The Chariot</b> for 2027: a momentum year. Born 14 March → 14 + 3 + 11 = 28 → <b>10 Wheel of Fortune</b>: a turning year. Same collective Strength underneath, very different personal weather.</p>
{LINKS}</section>
<section class="card"><h2>The 2027 formula, in the open</h2>
<p>Your 2027 arcana = <b>reduce(birth day) + birth month + 11</b>, reduced again if above 22. The 11 is not chosen for drama: it is the digit sum of the year itself, 2+0+2+7. In the Marseille numbering this system uses, 11 is Strength — patience that tames what force cannot — so 2027 collectively rewards steady pressure over heroic pushes. Your personal number is that collective theme filtered through your birthday.</p>
<p>Two honest caveats. First, schools disagree on when a year arcana starts: January 1, or your birthday. We calculate the calendar year, which is what people planning a new year are asking about; if your birthday is late in the year, read the result as the theme that fully arrives then. Second, other methods exist — tarot year cards add month + day + 2027 in full, and the age-ring method reads 15-month segments around the matrix. They will often disagree with this page. That is not an error on either side; they are different instruments. Ours is the Matrix of Destiny personal-year formula, printed above so you can check every digit.</p></section>
<section class="card"><h2>Planning 2027 with your number</h2>
<p>Use the monthly preview under your result as a rhythm section, not a horoscope. Months whose arcana matches your <a href="/arcana-calculator/">personal or center arcana</a> tend to feel like home turf — schedule the visible, ambitious things there. Months that clash in flavor (a Hermit month inside a Sun year, say) are better for repair, study and quiet building. And keep the collective 11 in the background all year: in a Strength year, the person who stays calm and consistent usually outlasts the person who charges.</p>
<p>Want the whole map instead of one year? Your free <a href="/matrix-of-destiny-calculator/">Matrix of Destiny chart</a> adds heart, money line and karmic tail; the <a href="/destiny-matrix-reading/">reading guide</a> shows the order to read them in. The deep written version — your chart interpreted in full, in writing — is the $9.90 report below, the same price as ever; the 2027 calculation itself stays free.</p></section>
{YEAR_TABLE_INTRO}
{arcana_table()}
{CROSS_RZ}
{FUNNEL}""",
      [("What is the collective arcana of 2027?","11, Strength, because 2+0+2+7=11 in the Marseille numbering where 11 is Strength and 8 is Justice. It is the shared background theme; your personal 2027 arcana combines it with your birth day and month."),
       ("When does my 2027 arcana start — January 1 or my birthday?","This calculator uses the calendar year. Some Matrix schools switch on the birthday; if yours falls late in 2027, treat the result as the theme that fully arrives then."),
       ("Can two people share the same 2027 arcana?","Yes — everyone born on the same day and month shares a year arcana, whatever the birth year. Your center and personal arcanas are what make the year feel different person to person."),
       ("Is this a prediction?","No. It is a reflective planning tool from the Matrix of Destiny tradition: a theme to work with, not a forecast of events.")])

    # 3 WHAT IS MY ARCANA
    add("/what-is-my-arcana/",
      "What Is My Arcana? Personal, Talent & Center — Free",
      "What is my arcana? Find your personal, talent and center arcana from your birth date — what each means and how to read them.",
      f"""<section class="mx-hero"><p class="eyebrow">Free · No sign-up · Explained plainly</p>
<h1>What Is My Arcana?</h1>
<p class="lede">Short answer: it is the Major Arcana number your birth date reduces to — and you actually have several, one per position. Find yours below, then read what each one is for.</p>
{tool(example="1996-08-14")}
<p class="mx-note"><b>Example:</b> born 14 August 1996 → personal arcana <b>14 Temperance</b> (the day), talent <b>8 Justice</b> (the month), center <b>4 The Emperor</b>. Three numbers, three different jobs — that is normal, not a contradiction.</p>
{LINKS}</section>
<section class="card"><h2>The three arcanas most people mean</h2>
<p>When someone asks “what is my arcana?”, they usually mean one of three numbers from the Matrix of Destiny, the 22-energy system built by Natalia Ladini on the Major Arcana. The <b>personal arcana</b> comes from your birth day alone: born on the 14th, you carry Temperance as a first impression and a default setting. Days above 22 reduce by adding digits — the 29th becomes 11 Strength, the 31st becomes 4 The Emperor. The <b>talent arcana</b> is your birth month unchanged: August births carry 8 Justice as an early, almost unfair gift for seeing both sides. The <b>center arcana</b> combines day, month, year-digits and the life-task number; it is the comfort zone the whole chart orbits, and experienced readers start there.</p>
<p>There are more positions — heart, money line, karmic tail, family corners — on the full <a href="/matrix-of-destiny-calculator/">Matrix of Destiny chart</a>, and a <a href="/2027-arcana-calculator/">year arcana</a> that changes annually. But if a friend sends you a single number and asks “is this me?”, the personal arcana is almost certainly the one they mean.</p></section>
<section class="card"><h2>Reading yours without a decoder ring</h2>
<p>Each arcana has a gift side and a shadow side, and the same number reads differently by position. Temperance as a personal arcana is the calm blender everyone calls in a crisis; Temperance on the money line is income that arrives through mixing skills; Temperance in the center is someone who only feels safe when life is balanced. So never read a number naked — always ask “in which chair is it sitting?” The table below gives the core flavor of all 22; the calculator above tells you which chairs yours occupy.</p>
<p>One more distinction that saves confusion: this is not your tarot birth card, although the families are related. Birth-card readers add month + day + year in full and reduce to 21 or below; the matrix keeps 22 as The Fool and assigns numbers by position. Both are legitimate traditions; they simply answer slightly different questions. If you want the written, personal version of your chart — Human Design type, authority and profile interpreted in depth — that is the $9.90 report below. The numbers themselves are free, here and on the <a href="/arcana-number-calculator/">arcana number calculator</a>.</p></section>
{arcana_table()}
{FUNNEL}""",
      [("What is my personal arcana?","Your birth day reduced to 22 or below: days 1–22 stay as they are, 23→5, 24→6, 25→7, 26→8, 27→9, 28→10, 29→11, 30→3, 31→4. That number's Major Arcana is your personal arcana."),
       ("Can my arcana change?","Your personal, talent and center arcanas are fixed by your birth date. Your year arcana changes every calendar year — see the 2027 arcana calculator."),
       ("Is my arcana the same as my tarot birth card?","Related but not identical: birth cards add the full date and reduce to 21 or below, while the Matrix of Destiny assigns 1–22 by chart position and keeps 22 as The Fool."),
       ("Which arcana should I read first?","The center. It colors every other position; then personal for first impressions, talent for your easiest gift.")])

    # 4 ARCANA NUMBER
    add("/arcana-number-calculator/",
      "Arcana Number Calculator — Birth Date to 1–22, Free",
      "Arcana number calculator: any birth date to arcana numbers 1–22 — personal, talent, center, 2027 — rule and meanings explained.",
      f"""<section class="mx-hero"><p class="eyebrow">Free · Numbers 1–22 · No sign-up</p>
<h1>Arcana Number Calculator</h1>
<p class="lede">Every birth date hides a small set of numbers between 1 and 22. This calculator extracts them — personal, talent, center and your 2027 year number — and shows the arithmetic, so the result is checkable, not mystical.</p>
{tool(example="1987-11-28")}
<p class="mx-note"><b>Example:</b> born 28 November 1987 → day 28 reduces to <b>10</b>, month is <b>11</b>, year digits 1+9+8+7=25 reduce to <b>7</b>, life task 10+11+7=28 → <b>10</b>, center 10+11+7+10=38 → <b>11 Strength</b>. Your 2027 number: 10 + 11 + 11 = 32 → <b>5 The Hierophant</b>.</p>
{LINKS}</section>
<section class="card"><h2>The one rule: above 22, add the digits</h2>
<p>There are 22 Major Arcana, so every total in this system must land between 1 and 22. The Matrix of Destiny rule is digit addition: 23→5, 28→10, 38→11, 40→4. Twenty-two itself never reduces — it is The Fool, the beginner who starts the cycle again. Learn that single move and you can compute any arcana number on paper: personal number from the day, talent from the month, resource number from the year digits, life task from those three, center from all four.</p>
<p>Why do some sites show different numbers for the same birthday? Because a rival convention subtracts 22 instead of adding digits: 28 becomes 6 there, 10 here, and every downstream number shifts. Neither is “wrong” — they are two schools — but mixing them mid-chart produces nonsense. This calculator follows Ladini's published digit-sum construction throughout, the same convention as our <a href="/matrix-of-destiny-calculator/">full matrix chart</a>, so your numbers here will match your chart there exactly.</p></section>
<section class="card"><h2>What each number is for</h2>
<p>A number without a position is trivia. The <b>personal number</b> (day) is first impressions and default settings. The <b>talent number</b> (month) is the early gift. The <b>center number</b> is the comfort zone everything orbits — read it first. The <b>year number</b> is the annual theme: for 2027 it adds 11, Strength, to your day and month, which is why this winter everyone is suddenly calculating theirs on the <a href="/2027-arcana-calculator/">2027 arcana page</a>. Heart, money and karmic-tail numbers complete the set on the full chart, and the <a href="/what-is-my-arcana/">plain-language guide</a> explains how to read them together.</p>
<p>The table below is the whole vocabulary: 22 numbers, 22 flavors, each with a gift side and a watch-out. Find your numbers in it, then decide what to practice. The written deep-dive report is $9.90 below; the numbers, as always here, are free.</p></section>
{arcana_table()}
{FUNNEL}""",
      [("How do I calculate my arcana number by hand?","Reduce your birth day by adding digits until it is 22 or below — that is your personal arcana number. Talent is your birth month. Center adds day, month, year-digit sum and life task, reducing the same way."),
       ("Why does 22 stay 22 instead of reducing to 4?","Because 22 is itself an arcana — The Fool — in this system. Only totals above 22 reduce."),
       ("What is my arcana number for 2027?","Reduce your birth day, add your birth month and 11 (the digit sum of 2027), then reduce again if above 22. The calculator above does it instantly."),
       ("Are arcana numbers the same as numerology life path numbers?","No. Life path reduces to 1–9 (with master numbers 11/22); arcana numbers run 1–22 and map to Major Arcana cards by chart position.")])

    # 5 ES
    add("/es/calculadora-de-arcanos/",
      "Calculadora de Arcanos — Tu Arcano Personal y tu Arcano de 2027, Gratis",
      "Calculadora de arcanos gratis: fecha de nacimiento y obtén tu arcano personal, de talento, central y tu arcano de 2027, con lecturas de don y sombra, vista mensual y línea de diez años. Sin registro.",
      f"""<section class="mx-hero"><p class="eyebrow">Gratis · Sin registro · Resultado completo</p>
<h1>Calculadora de Arcanos</h1>
<p class="lede">Una fecha de nacimiento, cuatro números que importan: tu arcano personal, tu arcano de talento, tu arcano central y el arcano que colorea tu 2027. Los 22 Arcanos Mayores, calculados en tu navegador, sin subir nada.</p>
{tool("es")}
<p class="mx-note"><b>Ejemplo para comprobarlo:</b> naciste el 14 de marzo de 1990 → arcano personal <b>14 La Templanza</b>, talento <b>3 La Emperatriz</b>, centro <b>9 El Ermitaño</b> y arcano de 2027 <b>10 La Rueda de la Fortuna</b> (14 + 3 + 11 = 28 → 10).</p>
<nav class="mx-links"><a href="/es/calculadora-de-arcanos/">Calculadora de arcanos</a><a href="/es/matriz-del-destino/">Matriz del Destino</a><a href="/arcana-calculator/">English</a><a href="/pt/calculadora-de-arcanos/">Português</a><a href="/es/">Carta de Diseño Humano</a></nav></section>
<section class="card"><h2>Qué calcula exactamente esta calculadora</h2>
<p>“Arcano” aquí son los 22 Arcanos Mayores del tarot, numerados del 1 al 22 en el orden de Marsella que usa la Matriz del Destino de Natalia Ladini: el 8 es La Justicia, el 11 La Fuerza y el 22 El Loco. Cada posición de ese sistema guarda uno de estos números, y esta calculadora es la puerta de entrada: muestra primero las posiciones que la gente más pregunta.</p>
<ul>
<li><b>Arcano personal</b> — tu día de nacimiento, reducido si pasa de 22 (29 → 11, 31 → 4). La energía que los demás conocen primero.</li>
<li><b>Arcano de talento</b> — tu mes de nacimiento, tal cual. El don que apareció antes de que nadie te entrenara.</li>
<li><b>Arcano central</b> — día + mes + dígitos del año + tarea de vida, reducido. Tu zona de comodidad del alma, el centro de toda la <a href="/es/matriz-del-destino/">Matriz del Destino</a>.</li>
<li><b>Arcano del año</b> — arcano personal + mes + suma de dígitos del año. Para 2027 es +11, porque 2+0+2+7 = 11, La Fuerza: un año colectivo de poder suave que aterriza distinto según tu cumpleaños.</li>
</ul>
<p>Una sola regla lo gobierna todo: <b>por encima de 22, se suman los dígitos</b>. El 28 se vuelve 10, el 40 se vuelve 4 y el 22 se queda 22. Otras escuelas restan 22 en vez de sumar, y por eso otro sitio puede darte un número distinto: aquí la fórmula está publicada para que puedas reproducirla a mano.</p></section>
<section class="card"><h2>Cómo leer tu resultado sin sobreinterpretarlo</h2>
<p>Empieza por el centro, no por el número llamativo del año. El centro es la habitación en la que vives; el arcano de 2027 es el clima de este año fuera de la ventana. Un centro Ermitaño (9) en un año Rueda de la Fortuna (10) no significa “llega la suerte, abandona tu soledad”, sino algo más parecido a “los giros te encuentran mientras haces trabajo profundo, así que mantente localizable”. La vista mes a mes y la línea de diez años bajo tu resultado usan la misma fórmula publicada: úsalas como ritmo de planificación, no como predicción.</p>
<p>¿Quieres también las líneas del amor y del dinero? Viven en la <a href="/es/matriz-del-destino/">matriz completa gratuita</a>. Y la versión profunda por escrito — tu carta interpretada en detalle — es el informe de $9.90 de abajo; el cálculo de arcanos, como siempre aquí, es gratis y sin registro.</p></section>
<section class="card"><h2>Tu arcano es el año. Tu signo es el mapa.</h2>
<p>El arcano marca el tema del año; la astrología dice dónde se vive mejor. En nuestro sitio hermano <a href="https://realzodiactest.com/es/city/">RealZodiacTest</a> puedes descubrir gratis tu ciudad ideal según tu signo y tu estilo de vida (tu resultado n.º 1 es gratis), o revisar la <a href="https://realzodiactest.com/es/compat/">compatibilidad de signos</a> con quien compartas tu 2027. Como aquí: los cálculos son gratis, los informes profundos son la parte de pago.</p></section>
<section class="locked"><p class="eyebrow">Profundiza, por escrito</p><h2>Tus números son gratis. La interpretación es donde se vuelve personal.</h2><p>El resultado completo de arriba no cuesta nada y nunca costará. Si quieres esa misma profundidad aplicada a tu carta de Diseño Humano — tipo, autoridad, perfil y cómo te conectas con las personas cercanas — nuestros informes escritos cuestan <b>$9.90 pago único</b> (ilimitados con Pro), sin renovación automática en informes individuales.</p><p><a class="cta" href="/es/pricing/">Ver precios</a> <a class="cta" href="/es/compat/">Compatibilidad</a></p></section>""",
      [("¿Cómo se calcula mi arcano de 2027?","Reduce tu día de nacimiento a 22 o menos, suma tu mes, suma 11 (2+0+2+7) y reduce de nuevo si pasa de 22. Ejemplo: 14 de marzo → 14+3+11=28 → 10, La Rueda de la Fortuna."),
       ("¿Necesito mi hora o lugar de nacimiento?","No. Solo se usa la fecha: día, mes y año."),
       ("¿Por qué otro sitio me dio un arcano distinto?","Otras escuelas restan 22 en vez de sumar dígitos, o usan la carta anual del tarot sumando mes+día+año completo. Aquí la fórmula está publicada para verificarla."),
       ("¿El resultado completo es gratis?","Sí: arcanos personal, de talento, central y de 2027 con don y sombra, vista mensual y línea de diez años, sin cuenta ni correo.")],
      lang="es", alternates=ALTS)

    # 6 PT
    add("/pt/calculadora-de-arcanos/",
      "Calculadora de Arcanos — Seu Arcano Pessoal e seu Arcano de 2027, Grátis",
      "Calculadora de arcanos grátis: data de nascimento e receba seu arcano pessoal, de talento, central e seu arcano de 2027, com leituras de dom e sombra, prévia mensal e linha de dez anos. Sem cadastro.",
      f"""<section class="mx-hero"><p class="eyebrow">Grátis · Sem cadastro · Resultado completo</p>
<h1>Calculadora de Arcanos</h1>
<p class="lede">Uma data de nascimento, quatro números que importam: seu arcano pessoal, seu arcano de talento, seu arcano central e o arcano que colore o seu 2027. Os 22 Arcanos Maiores, calculados no seu navegador, sem enviar nada.</p>
{tool("pt")}
<p class="mx-note"><b>Exemplo para conferir:</b> nasceu em 14 de março de 1990 → arcano pessoal <b>14 A Temperança</b>, talento <b>3 A Imperatriz</b>, centro <b>9 O Eremita</b> e arcano de 2027 <b>10 A Roda da Fortuna</b> (14 + 3 + 11 = 28 → 10).</p>
<nav class="mx-links"><a href="/pt/calculadora-de-arcanos/">Calculadora de arcanos</a><a href="/pt/matriz-do-destino/">Matriz do Destino</a><a href="/arcana-calculator/">English</a><a href="/es/calculadora-de-arcanos/">Español</a><a href="/pt/">Mapa de Desenho Humano</a></nav></section>
<section class="card"><h2>O que esta calculadora realmente calcula</h2>
<p>“Arcano” aqui são os 22 Arcanos Maiores do tarô, numerados de 1 a 22 na ordem de Marselha usada pela Matriz do Destino de Natalia Ladini: o 8 é A Justiça, o 11 A Força e o 22 O Louco. Cada posição desse sistema guarda um desses números, e esta calculadora é a porta de entrada: mostra primeiro as posições que as pessoas mais perguntam.</p>
<ul>
<li><b>Arcano pessoal</b> — seu dia de nascimento, reduzido se passar de 22 (29 → 11, 31 → 4). A energia que os outros conhecem primeiro.</li>
<li><b>Arcano de talento</b> — seu mês de nascimento, como está. O dom que apareceu antes de qualquer treino.</li>
<li><b>Arcano central</b> — dia + mês + dígitos do ano + tarefa de vida, reduzido. Sua zona de conforto da alma, o centro de toda a <a href="/pt/matriz-do-destino/">Matriz do Destino</a>.</li>
<li><b>Arcano do ano</b> — arcano pessoal + mês + soma dos dígitos do ano. Para 2027 é +11, porque 2+0+2+7 = 11, A Força: um ano coletivo de poder suave que pousa diferente em cada aniversário.</li>
</ul>
<p>Uma única regra governa tudo: <b>acima de 22, somam-se os dígitos</b>. O 28 vira 10, o 40 vira 4 e o 22 continua 22. Outras escolas subtraem 22 em vez de somar, e é por isso que outro site pode mostrar um número diferente: aqui a fórmula está publicada para você reproduzir à mão.</p></section>
<section class="card"><h2>Como ler seu resultado sem exagerar</h2>
<p>Comece pelo centro, não pelo número chamativo do ano. O centro é o quarto onde você mora; o arcano de 2027 é o clima deste ano do lado de fora da janela. Um centro Eremita (9) num ano Roda da Fortuna (10) não significa “a sorte chega, abandone a solidão”, e sim algo como “as viradas encontram você enquanto faz trabalho profundo, então continue alcançável”. A prévia mês a mês e a linha de dez anos abaixo do seu resultado usam a mesma fórmula publicada: use como ritmo de planejamento, não como previsão.</p>
<p>Quer também as linhas do amor e do dinheiro? Elas vivem na <a href="/pt/matriz-do-destino/">matriz completa gratuita</a>. E a versão profunda por escrito — seu mapa interpretado em detalhe — é o relatório de $9.90 abaixo; o cálculo de arcanos, como sempre aqui, é grátis e sem cadastro.</p></section>
<section class="card"><h2>Seu arcano é o ano. Seu signo é o mapa.</h2>
<p>O arcano marca o tema do ano; a astrologia diz onde ele se vive melhor. No nosso site irmão <a href="https://realzodiactest.com/pt/city/">RealZodiacTest</a> você descobre grátis sua cidade ideal pelo seu signo e estilo de vida (o resultado n.º 1 é grátis) ou confere a <a href="https://realzodiactest.com/pt/compat/">compatibilidade de signos</a> com quem vai dividir seu 2027. Como aqui: os cálculos são grátis, os relatórios profundos são a parte paga.</p></section>
<section class="locked"><p class="eyebrow">Aprofunde, por escrito</p><h2>Seus números são grátis. A interpretação é onde fica pessoal.</h2><p>O resultado completo acima não custa nada e nunca custará. Se você quer a mesma profundidade aplicada ao seu mapa de Desenho Humano — tipo, autoridade, perfil e como você se conecta com as pessoas próximas — nossos relatórios escritos custam <b>$9.90 pagamento único</b> (ilimitados com o Pro), sem renovação automática em relatórios individuais.</p><p><a class="cta" href="/pt/pricing/">Ver preços</a> <a class="cta" href="/pt/compat/">Compatibilidade</a></p></section>""",
      [("Como calculo meu arcano de 2027?","Reduza seu dia de nascimento a 22 ou menos, some seu mês, some 11 (2+0+2+7) e reduza de novo se passar de 22. Exemplo: 14 de março → 14+3+11=28 → 10, A Roda da Fortuna."),
       ("Preciso da hora ou do local de nascimento?","Não. Só a data é usada: dia, mês e ano."),
       ("Por que outro site mostrou um arcano diferente?","Outras escolas subtraem 22 em vez de somar dígitos, ou usam a carta anual do tarô somando mês+dia+ano completo. Aqui a fórmula está publicada para conferir."),
       ("O resultado completo é grátis?","Sim: arcanos pessoal, de talento, central e de 2027 com dom e sombra, prévia mensal e linha de dez anos, sem conta nem e-mail.")],
      lang="pt-BR", alternates=ALTS)

    _enrich_type_pages(add)

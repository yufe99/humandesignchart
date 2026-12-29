#!/usr/bin/env python3
"""Matrix of Destiny inner-page cluster (2026-12-29). Handwritten, unique per page."""
ARCANA=[
(1,"The Magician","turning an idea into something people can touch","performing cleverness instead of finishing"),
(2,"The High Priestess","knowing things before you can explain them","withdrawing until nobody can reach you"),
(3,"The Empress","making environments where people and projects grow","overgiving until comfort becomes control"),
(4,"The Emperor","structure, standards and calm authority","rigidity that mistakes rules for safety"),
(5,"The Hierophant","teaching what you have lived, not just read","dogma — other people's rules worn as your own"),
(6,"The Lovers","choosing people and paths with your whole heart","keeping every option open and choosing none"),
(7,"The Chariot","momentum: a target, a plan, forward motion","pushing so hard the wheels come off"),
(8,"Justice","clear-eyed fairness, cause and effect","score-keeping dressed up as principle"),
(9,"The Hermit","depth found in deliberate solitude","isolation that quietly becomes avoidance"),
(10,"Wheel of Fortune","timing — sensing when the wheel is turning your way","waiting for luck to do your job"),
(11,"Strength","soft power: patience that tames what force cannot","swallowing anger until it leaks sideways"),
(12,"The Hanged Man","the pause that reveals a different angle","martyrdom, waiting to be rescued"),
(13,"Death","clean endings and honest renewal","clinging to a chapter that already closed"),
(14,"Temperance","blending opposites into something livable","endless balancing that never commits"),
(15,"The Devil","desire named out loud and put to work","loops you swore you were done with"),
(16,"The Tower","demolishing what was false, fast","chaos as a lifestyle, bridges burned for warmth"),
(17,"The Star","quiet hope that other people borrow","dreaming beautifully and shipping nothing"),
(18,"The Moon","intuition, dreams, the unseen layer","anxiety wearing intuition's clothes"),
(19,"The Sun","warmth, clarity, being gladly seen","needing applause to feel real"),
(20,"Judgement","hearing the call and actually answering","self-doubt that mutes the call for years"),
(21,"The World","completion, wholeness, at home anywhere","restlessness that never lets anything finish"),
(22,"The Fool","beginner energy and the courage to leap","recklessness rebranded as freedom"),
]
LINKS_EN="""<nav class="mx-links"><a href="/matrix-of-destiny-calculator/">Calculator</a><a href="/matrix-of-destiny-chart/">The chart explained</a><a href="/matrix-destiny-compatibility/">Compatibility</a><a href="/destiny-matrix-reading/">How to read yours</a><a href="/arcana-calculator/">Arcana calculator</a><a href="/2027-arcana-calculator/">2027 arcana</a><a href="/es/matriz-del-destino/">Español</a><a href="/pt/matriz-do-destino/">Português</a><a href="/">Human Design chart</a></nav>"""
FUNNEL="""<section class="locked"><p class="eyebrow">Go deeper, in writing</p><h2>Your numbers are free. The interpretation is where it gets personal.</h2><p>The full matrix above costs nothing and never will. If you want the same kind of depth applied to your Human Design chart — type, authority, profile and how you connect with the people closest to you — our written reports are <b>$9.90 one-time</b> (unlimited with Pro), no auto-renewal on single reports.</p><p><a class="cta" href="/pricing/">See pricing</a> <a class="cta" href="/relationships/">Relationship reports</a></p></section>"""
def tool(lang="en",compat=False,example="1990-05-17",example2="1992-03-08"):
    T={"en":("Your birth date","Partner's birth date","Calculate my matrix","Try the example","Free · no sign-up · calculated in your browser, nothing uploaded."),
       "es":("Tu fecha de nacimiento","Fecha de nacimiento de tu pareja","Calcular mi matriz","Probar el ejemplo","Gratis · sin registro · se calcula en tu navegador, nada se sube."),
       "pt":("Sua data de nascimento","Data de nascimento do parceiro","Calcular minha matriz","Testar o exemplo","Grátis · sem cadastro · calculado no seu navegador, nada é enviado."),
       "de":("Dein Geburtsdatum","Geburtsdatum des Partners","Meine Matrix berechnen","Beispiel testen","Kostenlos · ohne Anmeldung · im Browser berechnet, nichts wird hochgeladen."),
       "fr":("Ta date de naissance","Date de naissance du partenaire","Calculer ma matrice","Essayer l'exemple","Gratuit · sans inscription · calculé dans ton navigateur, rien n'est envoyé."),
       "it":("La tua data di nascita","Data di nascita del partner","Calcola la mia matrice","Prova l'esempio","Gratis · senza registrazione · calcolato nel browser, nulla viene caricato."),
       "nl":("Je geboortedatum","Geboortedatum van je partner","Bereken mijn matrix","Probeer het voorbeeld","Gratis · zonder registratie · berekend in je browser, niets wordt geüpload."),
       "pl":("Twoja data urodzenia","Data urodzenia partnera","Oblicz moją matrycę","Wypróbuj przykład","Za darmo · bez rejestracji · obliczane w przeglądarce, nic nie jest wysyłane.")}[lang]
    # Custom Day/Month/Year selects: a native <input type=date> renders its
    # segment labels (e.g. 年/月/日) in the visitor's browser language,
    # which leaked Chinese into the es/pt pages. Selects stay localized.
    DMY={"en":("Day","Month","Year",["January","February","March","April","May","June","July","August","September","October","November","December"]),
         "es":("Día","Mes","Año",["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]),
         "pt":("Dia","Mês","Ano",["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]),
         "de":("Tag","Monat","Jahr",["Januar","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"]),
         "fr":("Jour","Mois","Année",["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"]),
         "it":("Giorno","Mese","Anno",["gennaio","febbraio","marzo","aprile","maggio","giugno","luglio","agosto","settembre","ottobre","novembre","dicembre"]),
         "nl":("Dag","Maand","Jaar",["januari","februari","maart","april","mei","juni","juli","augustus","september","oktober","november","december"]),
         "pl":("Dzień","Miesiąc","Rok",["styczeń","luty","marzec","kwiecień","maj","czerwiec","lipiec","sierpień","wrzesień","październik","listopad","grudzień"])}[lang]
    def date_fields(name):
        days="".join(f'<option value="{d}">{d}</option>' for d in range(1,32))
        months="".join(f'<option value="{i+1}">{m}</option>' for i,m in enumerate(DMY[3]))
        years="".join(f'<option value="{y}">{y}</option>' for y in range(2026,1919,-1))
        return (f'<span class="mx-date">'
          f'<select name="{name}_d" aria-label="{DMY[0]}" required><option value="">{DMY[0]}</option>{days}</select>'
          f'<select name="{name}_m" aria-label="{DMY[1]}" required><option value="">{DMY[1]}</option>{months}</select>'
          f'<select name="{name}_y" aria-label="{DMY[2]}" required><option value="">{DMY[2]}</option>{years}</select></span>')
    second=f'<label>{T[1]} {date_fields("d2")}</label>' if compat else ""
    ex2=f' data-example2="{example2}"' if compat else ""
    return (f'<form class="tool mx-tool" data-mx="{lang}" data-out="mx-result">'
      f'<label>{T[0]} {date_fields("d1")}</label>{second}'
      f'<button type="submit">{T[2]}</button>'
      f'<button type="button" class="mx-example" data-example="{example}"{ex2}>{T[3]} ({example})</button>'
      f'<p class="fine">{T[4]}</p></form><div id="mx-result" aria-live="polite"></div>'
      f'<script src="/matrix.js" defer></script>')
def arcana_table():
    rows="".join(f"<tr><td><b>{n}</b></td><td>{name}</td><td>{gift}</td><td>{shadow}</td></tr>" for n,name,gift,shadow in ARCANA)
    return f"""<section class="card"><h2>The 22 arcana at a glance</h2><p>Every position in the matrix holds one of these numbers. The same arcanum reads differently by position — a 7 in the center is your comfort zone, a 7 on the money line is how income likes to arrive — but the core flavor stays:</p><table><tr><th>#</th><th>Arcanum</th><th>In flow</th><th>Watch-out</th></tr>{rows}</table></section>"""
ALTS=[("en","/matrix-of-destiny-calculator/"),("es","/es/matriz-del-destino/"),("pt-BR","/pt/matriz-do-destino/"),("de","/de/schicksalsmatrix-rechner/"),("fr","/fr/matrice-du-destin/"),("it","/it/matrice-del-destino/"),("nl","/nl/bestemmingsmatrix/"),("pl","/pl/matryca-losu/"),("x-default","/matrix-of-destiny-calculator/")]

def build(add):
    # 1 MAIN CALCULATOR
    add("/matrix-of-destiny-calculator/",
      "Matrix of Destiny Calculator — Free Chart, Center, Heart & Money Numbers",
      "Free Matrix of Destiny calculator: enter your birth date for the full 22-arcana octagram — center, heart, money line and karmic tail. No sign-up, calculated in your browser.",
      f"""<section class="mx-hero"><p class="eyebrow">Free · No sign-up · Full chart</p>
<h1>Matrix of Destiny Calculator</h1>
<p class="lede">Your birth date, turned into a map: one center number for who you are when life feels safe, a heart number for love, a money number for how income wants to reach you — plus the three-number karmic tail most people come here to understand.</p>
{tool()}
<p class="mx-note"><b>Example, so you can check us:</b> born 17 May 1990 → portrait 17, talent 5, resource 19, life task 5, <b>center 10 (Wheel of Fortune), heart 5 (The Hierophant), money 19 (The Sun)</b>, karmic tail 15–20–5. Run it above and compare — the arithmetic is published below, nothing is a black box.</p>
{LINKS_EN}</section>
<section class="card"><h2>How the calculation actually works</h2>
<p>The Matrix of Destiny comes from Natalia Ladini's 22-energy method. It needs only your birth date — no birth time, no birthplace, no name. One rule runs through everything: <b>if a total is above 22, add its digits</b> (29 → 11, 40 → 4), because there are 22 Major Arcana and every position must land on one of them. 22 itself stays 22, The Fool.</p>
<ol>
<li><b>Left (portrait)</b> — your birth day, reduced if above 22. How people meet you first.</li>
<li><b>Top (talent)</b> — your birth month, as-is. The gift that showed up early.</li>
<li><b>Right (resource)</b> — the digits of your birth year added, then reduced. What you draw on for health, money and stamina.</li>
<li><b>Bottom (life task)</b> — left + top + right, reduced. The lesson that keeps enrolling you.</li>
<li><b>Center</b> — all four added, reduced. Your soul-comfort zone; start every reading here.</li>
<li><b>Corners and inner points</b> — each corner adds its two neighbours; each inner point adds its outer point to the center. Two squares emerge: the personal square (day–month–year–task) and the ancestral square (the four corners).</li>
<li><b>Heart and money</b> — on the bottom-right diagonal: the point beside the center on the task ray and the point beside the center on the resource ray meet in a shared point; heart branches toward the task side, money toward the resource side. That geometry is the system's whole claim in one picture: love and money grow from the same root, then diverge.</li>
<li><b>Karmic tail</b> — three numbers down the bottom ray, from near the center to the tip. Read as a recurring pattern to practice with, not a debt you owe.</li>
</ol>
<p>Schools differ on one detail: some subtract 22 instead of adding digits (28 → 6 rather than 10). We follow Ladini's published digit-sum construction, the same convention as the worked examples on this page, so you can reproduce every number by hand.</p></section>
<section class="card"><h2>Reading your result in the right order</h2>
<p>New readers usually start at the flashy corners. Don't. Start at the <b>center</b> — it colors everything else. Then the <b>heart</b> and <b>money</b> numbers, because those are the two questions people actually bring. Then the <b>karmic tail</b>, slowly: it describes the pattern underneath the pattern. The corners (family lines) and the small inner circles are seasoning, not the meal. Our <a href="/destiny-matrix-reading/">step-by-step reading guide</a> walks a real chart in that order, and <a href="/matrix-of-destiny-chart/">the chart anatomy page</a> labels every ray if you want the geometry first.</p>
<p>Comparing two people? The <a href="/matrix-destiny-compatibility/">compatibility calculator</a> builds a combined matrix from two birth dates. And if you like birth-date systems generally, your free <a href="/">Human Design chart</a> is the companion map — type, strategy and authority from the same birthday.</p></section>
{arcana_table()}
{FUNNEL}""",
      [("What is the Matrix of Destiny?","A self-reflection system by Natalia Ladini that turns a birth date into an eight-pointed chart of 22 Major Arcana numbers: center, heart, money line, karmic tail and family corners. It is a contemplative tool, not a science and not a prediction."),
       ("Do I need my birth time?","No. Only the calendar date is used — day, month and year. Time and place change nothing in this system."),
       ("Why did another site give me different numbers?","Usually the reduction rule: some schools subtract 22 from totals above 22, we add digits following Ladini's published method. 28 becomes 10 here, 6 there, and everything downstream shifts."),
       ("Is the full chart really free?","Yes — the complete octagram with center, heart, money and karmic tail readings is free, no account or email. Paid reports on this site add written Human Design interpretation."),
       ("What is the karmic tail?","The three numbers on the bottom ray of the chart. In this tradition they describe a recurring life pattern — read them as something to practice, not a punishment or a debt.")],
      alternates=ALTS)
    # 2 CHART ANATOMY
    add("/matrix-of-destiny-chart/",
      "Matrix of Destiny Chart Explained — Every Position, Ray and Square",
      "What each position on a Matrix of Destiny chart means: personal and ancestral squares, center, heart and money diagonal, karmic tail, with a worked example you can verify.",
      f"""<section class="mx-hero"><p class="eyebrow">Free chart · Anatomy guide</p>
<h1>The Matrix of Destiny Chart, Position by Position</h1>
<p class="lede">Two squares, eight rays, one center. Once you see how the chart is built, you can read any matrix — including your own — without a decoder ring.</p>
{tool(example="1990-06-15")}
<p class="mx-note"><b>Worked example:</b> 15 June 1990 → portrait 15, talent 6, resource 19, task 4, center 8 (Strength), heart 6, money 3, tail 12–16–4. Corners: 21, 7, 5, 19. Check each against the rules below.</p>
{LINKS_EN}</section>
<section class="card"><h2>The personal square: the diamond</h2>
<p>The four points of the diamond — left, top, right, bottom — are you. <b>Left</b> is the portrait: the energy people meet in the first five minutes. <b>Top</b> is talent: what came easily before anyone trained you. <b>Right</b> is resource: the reserve you spend on health, work and money, and how you refill it. <b>Bottom</b> is the life task, the one number that is calculated rather than given (day + month + year), which is exactly why it feels less like a trait and more like an assignment.</p>
<p>Notice the opposites. Portrait faces resource: how you appear versus what sustains you — when those two numbers clash in flavor, people often feel "misread." Talent faces task: your easiest gift pointed at your hardest lesson. A reading that ignores those two axes is just a list of numbers.</p></section>
<section class="card"><h2>The ancestral square: the corners</h2>
<p>Rotate 45 degrees and a second square appears, its corners each the sum of two neighbouring diamond points. Tradition reads the upper-left to lower-right diagonal as the paternal line and the other as the maternal line. Treat that literally or as metaphor — either way, the corners describe patterns that feel inherited: the family rules about money, visibility, anger, rest. In practice we read corners last and lightly. A number cannot know your parents; it can only point at a theme worth asking about.</p></section>
<section class="card"><h2>The center and the inner circles</h2>
<p>The big number in the middle is the sum of the whole diamond, reduced. Readers call it the comfort zone or soul number: the energy you default to when nothing is being demanded of you. Every ray carries two smaller circles between tip and center — the one nearer the center adds tip + center, the one nearer the tip adds tip + that result. They are transitional energies: how the outer trait behaves as it moves inward. You do not need them for a first reading; they earn their keep when two big numbers seem to contradict each other and you want the bridge.</p></section>
<section class="card"><h2>The bottom-right diagonal: where love and money split</h2>
<p>This is the most-read corner of the chart, and the geometry is elegant. Two inner points — one on the task ray, one on the resource ray — combine into a shared point. From there, the <b>heart</b> number branches back toward the task side and the <b>money</b> number toward the resource side. The teaching embedded in the drawing: relationships and income are not separate departments. Both grow from how you handle your core task and your core resource, then specialize. When a client's love life and finances stall in the same season, this diagonal is where a reader looks first.</p></section>
<section class="card"><h2>The karmic tail and the age ring</h2>
<p>Down the bottom ray sit three numbers, read from near the center outward to the tip: the <b>karmic tail</b>. Schools name famous tails (18–6–6 is the classic "love magic" tail in the Russian literature), but the honest use is simpler: it is the pattern that repeats across jobs and partners until you practice it differently. Around the outside, some charts add an age timeline — the eight outer points mark decades, subdivided into smaller periods. We keep the free chart focused on the core positions; the <a href="/destiny-matrix-reading/">reading guide</a> shows how to work the tail without turning it into a curse.</p>
<p>Generate yours with the <a href="/matrix-of-destiny-calculator/">calculator</a>, or put two charts together in <a href="/matrix-destiny-compatibility/">compatibility</a>.</p></section>
{FUNNEL}""",
      [("What do the two squares mean?","The diamond (day, month, year, task) is the personal square — your own energies. The rotated square of four corners is the ancestral square, read as inherited family patterns."),
       ("Which number matters most?","The center. It is the sum of the whole personal square and colors every other position. Read it first, then heart and money, then the karmic tail."),
       ("What are the small circles on each ray?","Inner points: tip + center, then tip + that result. They describe how an outer trait transforms as it moves toward your core."),
       ("Why do heart and money sit on one diagonal?","By construction both branch from a shared point between the task and resource rays — the system's way of saying love and income share a root.")])
    # 3 COMPATIBILITY
    add("/matrix-destiny-compatibility/",
      "Matrix Destiny Compatibility Calculator — Two Birth Dates, One Combined Chart",
      "Free Matrix of Destiny compatibility: enter two birth dates to build the combined matrix — shared center, heart pair, money pair and both karmic tails. No sign-up.",
      f"""<section class="mx-hero"><p class="eyebrow">Free · Two birth dates · No sign-up</p>
<h1>Matrix Destiny Compatibility</h1>
<p class="lede">Every couple, co-founder pair and parent–child duo has a third chart: the one that exists only between them. Enter both birth dates and we will build it — shared center, heart pair, money pair, and the two karmic tails you each bring to the table.</p>
{tool(compat=True,example="1990-05-17",example2="1992-03-08")}
<p class="mx-note"><b>Example pair:</b> 17 May 1990 (center 10, heart 5, money 19) with 8 March 1992 (center 10, heart 7, money 5). The combined chart sums corresponding positions — portrait + portrait, talent + talent, and so on — then derives heart, money and tail the same way as a personal chart. Method disclosed, arithmetic checkable.</p>
{LINKS_EN}</section>
<section class="card"><h2>How to read a combined matrix without fooling yourself</h2>
<p><b>Start with the two centers, not the combined one.</b> If one partner's comfort zone is 9 (The Hermit) and the other's is 19 (The Sun), no combined number will erase the basic negotiation: one recharges alone, one recharges in company. The combined center then tells you what the relationship itself defaults to — the weather you make together. A combined 14 (Temperance) between a Hermit and a Sun is a genuinely hopeful sign: the pair's own energy is blending. A combined 16 (The Tower) does not doom anyone; it says this pairing periodically demolishes arrangements that stopped being true, and couples who schedule honest rebuilds do better than couples who wait for explosions.</p>
<p><b>Heart pair next.</b> Your heart numbers describe what each of you needs to feel chosen. Same number: you speak the same love language and may also share the same blind spot. Numbers that sum to a soft combined heart (6, 14, 17) usually translate easily. A heart 18 (The Moon) with a heart 8 (Justice) is the classic friction: one needs reassurance through feeling, the other through fairness and facts — both are love, neither feels like it to the other until translated.</p>
<p><b>Money pair, honestly.</b> This is where compatibility readings earn their fee. A money 10 (Wheel of Fortune) partner earns in waves; a money 4 (The Emperor) partner builds in straight lines. Together that can be a portfolio — wave income smoothed by structure — or a monthly argument about risk. The combined money number suggests the joint style that works: build the system that number describes, not the one either of you would build alone.</p>
<p><b>Tails last, and gently.</b> If both karmic tails share a number, expect that theme to be the relationship's recurring curriculum — the argument that is never really about the dishes. Shared tail numbers are not a warning label; they are the syllabus. Couples who can name the pattern mid-argument ("this is the 18 again") recover faster than couples who relitigate the surface.</p></section>
<section class="card"><h2>What compatibility cannot tell you</h2>
<p>No chart measures kindness, timing, or whether someone does the dishes and apologizes properly. Use the combined matrix as a conversation map: where will we spark, where will we mistranslate each other, what system should our money follow. For the same two people through a different lens, run the free <a href="/human-design-compatibility-chart/">Human Design compatibility chart</a> — electromagnetic channels there, heart and money lines here, and the overlap is often startling. Single chart first? Start with the <a href="/matrix-of-destiny-calculator/">calculator</a>.</p></section>
{FUNNEL}""",
      [("How is the combined matrix calculated?","Corresponding positions of the two personal charts are added and reduced to 1–22 (portrait+portrait, talent+talent, resource+resource, task+task); center, heart, money and tail are then derived with the same formulas as a personal chart."),
       ("Is a 'bad' combined number a deal-breaker?","No. Numbers describe dynamics, not verdicts. A Tower or Devil combined center usually means intensity that needs conscious handling, not incompatibility."),
       ("Does this work for business partners or parent and child?","Yes — read the money pair as working style for partners, and the heart pair as how each person feels cared for in family pairs."),
       ("Do we need birth times?","No, only both birth dates.")])
    # 4 READING GUIDE
    add("/destiny-matrix-reading/",
      "Destiny Matrix Reading — A Step-by-Step Guide With a Worked Example",
      "How to read your Destiny Matrix in order: center, heart, money, karmic tail, corners — with a full worked example, gift/shadow method and a 7-day practice.",
      f"""<section class="mx-hero"><p class="eyebrow">Free guide · Worked example</p>
<h1>How to Read Your Destiny Matrix</h1>
<p class="lede">A chart with twenty-five numbers can say anything, which means a careless reading says nothing. This guide fixes an order — center, heart, money, tail, corners — and walks one real chart through it, so your own reading stays honest.</p>
{tool(example="1996-08-14")}
<p class="mx-note"><b>Our worked example:</b> born 14 August 1996 → portrait 14, talent 8, resource 7, task 11, <b>center 4 (The Emperor), heart 5, money 19</b>, karmic tail 15–8–11. Generate it above and follow along.</p>
{LINKS_EN}</section>
<section class="card"><h2>Step 1 — The center: who you are at rest</h2>
<p>Center 4, The Emperor. In flow: structure, standards, the calm of a person who builds systems other people relax inside. Watch-out: rigidity, control for its own sake. A good reading never stops at the label; it asks where this shows up uninvited. For our example person, the Emperor center predicts someone who organizes the group trip spreadsheet and genuinely enjoys it — and who feels a low-grade irritation in chaotic environments that others find fun. If that sentence lands, the chart has your attention honestly. If it does not, note the miss and keep going; a reading you cannot disagree with is entertainment, not insight.</p></section>
<section class="card"><h2>Step 2 — Heart and money: the two questions you brought</h2>
<p>Heart 5, The Hierophant: love through shared values, teaching and being taught, rituals that mean something. Its shadow is dogma — loving the rulebook of how a relationship should look. Money 19, The Sun: income through visibility, warmth, being gladly seen; shadow, needing applause to feel solvent. Put the three numbers together and a person appears: an Emperor core who loves like a teacher and earns like a performer. The tension is the reading — structure at the center, sunshine on the money line. Careers that fit both (running a visible, well-built practice; leading a team in public) will feel easier than careers that feed only one.</p>
<p>That is the method: <b>gift and shadow for every number, then the tension between numbers.</b> Any single arcanum can be flattered into a compliment. The friction between positions is where a chart earns its keep.</p></section>
<section class="card"><h2>Step 3 — The karmic tail: pattern, not punishment</h2>
<p>Tail 15–8–11: The Devil, Justice, Strength. Read from near the center outward: desire and appetite (15) meeting score-keeping fairness (8) over a base of suppressed force (11). A careful reader phrases it as a recurring loop to watch — wanting intensely, then judging the wanting, then swallowing the anger about the judgement — and asks where that loop has actually run: money, food, ambition, a particular kind of partner. The tail is the part of the reading most often abused by fear-based marketing ("your tail is cursed, pay to clear it"). It is not cursed. It is a habit description with unusually good PR.</p></section>
<section class="card"><h2>Step 4 — Corners and inner points: seasoning</h2>
<p>Only now glance at the ancestral corners (here 22, 15, 18, 7) and the small inner circles. They refine; they do not lead. A corner 18 (The Moon) on a family line suggests unspoken things were the family weather — worth one journal paragraph, not a life sentence.</p>
<h2>Step 5 — Close with a 7-day practice, not a prophecy</h2>
<p>Every reading on this site ends in behavior. For center 4 with a 15-led tail: this week, build one small system that serves a desire instead of policing it — a budget line literally named "wanting," funded first. Then journal two questions: <i>Where did structure feel like care this week, and where did it feel like control? What did I want that I immediately judged?</i> Seven days of that teaches more than a year of collecting interpretations. When you are ready for the companion map, your free <a href="/">Human Design chart</a> reads the same birthday through type, strategy and authority — and the <a href="/matrix-of-destiny-calculator/">calculator</a> is where to regenerate this chart anytime.</p></section>
{FUNNEL}""",
      [("In what order should I read my chart?","Center first, then heart and money, then the karmic tail, then corners and inner points. Close with one concrete practice for the week."),
       ("What does gift and shadow mean?","Every arcanum has a flowing expression and a stressed one. Reading both keeps the chart honest instead of flattering."),
       ("Can a reading predict my future?","No. The Matrix of Destiny is a self-reflection system. It describes patterns and tendencies; it does not forecast events."),
       ("How often should I re-read my chart?","The numbers never change — they come from your birth date. Re-read when life changes: a new relationship, career move or a pattern you keep repeating.")])
    # 5 SPANISH
    add("/es/matriz-del-destino/",
      "Matriz del Destino — Calculadora Gratis: Centro, Corazón y Línea del Dinero",
      "Calculadora gratuita de la Matriz del Destino: tu fecha de nacimiento convertida en el octagrama de 22 arcanos — centro, corazón, dinero y cola kármica. Sin registro.",
      f"""<section class="mx-hero"><p class="eyebrow">Gratis · Sin registro · Carta completa</p>
<h1>Calculadora de la Matriz del Destino</h1>
<p class="lede">Tu fecha de nacimiento como mapa: un número central para quién eres cuando la vida se siente segura, un número del corazón para el amor, un número del dinero para cómo quiere llegarte el ingreso — y la cola kármica de tres números que casi todos vienen a entender.</p>
{tool(lang="es")}
<p class="mx-note"><b>Ejemplo verificable:</b> 17 de mayo de 1990 → retrato 17, talento 5, recurso 19, tarea 5, <b>centro 10 (La Rueda de la Fortuna), corazón 5 (El Hierofante), dinero 19 (El Sol)</b>, cola kármica 15–20–5. Pruébalo arriba: la aritmética está publicada, nada es caja negra.</p>
<nav class="mx-links"><a href="/matrix-of-destiny-calculator/">English</a><a href="/pt/matriz-do-destino/">Português</a><a href="/matrix-destiny-compatibility/">Compatibilidad (EN)</a><a href="/">Carta de Diseño Humano</a></nav></section>
<section class="card"><h2>Cómo se calcula, sin misterio</h2>
<p>La Matriz del Destino viene del método de las 22 energías de Natalia Ladini y solo necesita tu fecha de nacimiento: ni hora, ni lugar, ni nombre. Una regla lo gobierna todo: <b>si un total supera 22, se suman sus dígitos</b> (29 → 11, 40 → 4), porque hay 22 arcanos mayores y cada posición debe caer en uno. El 22 se queda 22: El Loco.</p>
<ol>
<li><b>Izquierda (retrato)</b> — tu día de nacimiento, reducido si pasa de 22. Cómo te conoce la gente al principio.</li>
<li><b>Arriba (talento)</b> — tu mes, tal cual. El don que apareció temprano.</li>
<li><b>Derecha (recurso)</b> — los dígitos de tu año sumados y reducidos. De dónde sacas salud, dinero y aguante.</li>
<li><b>Abajo (tarea de vida)</b> — izquierda + arriba + derecha, reducido. La lección que te sigue inscribiendo.</li>
<li><b>Centro</b> — los cuatro sumados y reducidos. Tu zona de comodidad del alma; toda lectura empieza aquí.</li>
<li><b>Corazón y dinero</b> — en la diagonal inferior derecha: el punto junto al centro en el rayo de la tarea y el punto junto al centro en el rayo del recurso se unen en un punto compartido; el corazón se ramifica hacia la tarea y el dinero hacia el recurso. Amor e ingreso nacen de la misma raíz y luego se especializan: esa es la idea entera del dibujo.</li>
<li><b>Cola kármica</b> — tres números por el rayo inferior. Léelos como un patrón recurrente para practicar, no como una deuda.</li>
</ol>
<p>Algunas escuelas restan 22 en vez de sumar dígitos (28 → 6 en lugar de 10). Seguimos la construcción publicada por Ladini, la misma de los ejemplos de esta página, para que puedas reproducir cada número a mano.</p></section>
<section class="card"><h2>En qué orden leer tu resultado</h2>
<p>Primero el <b>centro</b>, porque tiñe todo lo demás. Después <b>corazón</b> y <b>dinero</b>, que son las dos preguntas que de verdad traes. Luego la <b>cola kármica</b>, despacio: es el patrón debajo del patrón. Las esquinas (líneas familiares) y los círculos pequeños son condimento, no el plato. Cada arcano tiene una cara en flujo y una sombra: un 7 en el centro es impulso con rumbo; su sombra es empujar hasta quemarte. Una lectura honesta nombra ambas y busca la tensión entre posiciones — ahí es donde la carta se gana el respeto.</p>
<p>¿Quieres comparar dos personas? La <a href="/matrix-destiny-compatibility/">calculadora de compatibilidad</a> construye la matriz combinada de dos fechas. Y si te gustan los sistemas basados en la fecha de nacimiento, tu <a href="/">carta gratuita de Diseño Humano</a> es el mapa compañero: tipo, estrategia y autoridad desde el mismo cumpleaños.</p></section>
{FUNNEL}""",
      [("¿Qué es la Matriz del Destino?","Un sistema de autorreflexión de Natalia Ladini que convierte tu fecha de nacimiento en una carta de ocho puntas con los 22 arcanos mayores: centro, corazón, línea del dinero y cola kármica. Es una herramienta contemplativa, no una ciencia ni una predicción."),
       ("¿Necesito mi hora de nacimiento?","No. Solo se usa la fecha: día, mes y año."),
       ("¿Por qué otro sitio me dio números distintos?","Casi siempre por la regla de reducción: algunas escuelas restan 22; nosotros sumamos dígitos según el método publicado de Ladini."),
       ("¿La carta completa es gratis?","Sí: el octagrama completo con centro, corazón, dinero y cola kármica es gratis, sin cuenta ni correo.")],
      lang="es", alternates=ALTS)
    # 6 PORTUGUESE
    add("/pt/matriz-do-destino/",
      "Matriz do Destino — Calculadora Grátis: Centro, Coração e Linha do Dinheiro",
      "Calculadora gratuita da Matriz do Destino: sua data de nascimento no octagrama dos 22 arcanos — centro, coração, dinheiro e cauda cármica. Sem cadastro.",
      f"""<section class="mx-hero"><p class="eyebrow">Grátis · Sem cadastro · Mapa completo</p>
<h1>Calculadora da Matriz do Destino</h1>
<p class="lede">Sua data de nascimento como mapa: um número central para quem você é quando a vida parece segura, um número do coração para o amor, um número do dinheiro para como a renda quer chegar até você — e a cauda cármica de três números que quase todo mundo vem entender.</p>
{tool(lang="pt")}
<p class="mx-note"><b>Exemplo verificável:</b> 17 de maio de 1990 → retrato 17, talento 5, recurso 19, tarefa 5, <b>centro 10 (A Roda da Fortuna), coração 5 (O Hierofante), dinheiro 19 (O Sol)</b>, cauda cármica 15–20–5. Teste acima: a aritmética está publicada, nada é caixa-preta.</p>
<nav class="mx-links"><a href="/matrix-of-destiny-calculator/">English</a><a href="/es/matriz-del-destino/">Español</a><a href="/matrix-destiny-compatibility/">Compatibilidade (EN)</a><a href="/">Mapa de Desenho Humano</a></nav></section>
<section class="card"><h2>Como o cálculo funciona, sem mistério</h2>
<p>A Matriz do Destino vem do método das 22 energias de Natalia Ladini e só precisa da sua data de nascimento: sem hora, sem lugar, sem nome. Uma regra governa tudo: <b>se um total passa de 22, somam-se os dígitos</b> (29 → 11, 40 → 4), porque são 22 arcanos maiores e cada posição precisa cair em um deles. O 22 continua 22: O Louco.</p>
<ol>
<li><b>Esquerda (retrato)</b> — seu dia de nascimento, reduzido se passar de 22. Como as pessoas te conhecem primeiro.</li>
<li><b>Topo (talento)</b> — seu mês, como está. O dom que apareceu cedo.</li>
<li><b>Direita (recurso)</b> — os dígitos do seu ano somados e reduzidos. De onde você tira saúde, dinheiro e fôlego.</li>
<li><b>Base (tarefa de vida)</b> — esquerda + topo + direita, reduzido. A lição que continua te matriculando.</li>
<li><b>Centro</b> — os quatro somados e reduzidos. Sua zona de conforto da alma; toda leitura começa aqui.</li>
<li><b>Coração e dinheiro</b> — na diagonal inferior direita: o ponto junto ao centro no raio da tarefa e o ponto junto ao centro no raio do recurso se unem num ponto compartilhado; o coração ramifica para o lado da tarefa e o dinheiro para o lado do recurso. Amor e renda nascem da mesma raiz e depois se especializam — essa é a ideia inteira do desenho.</li>
<li><b>Cauda cármica</b> — três números pelo raio inferior. Leia como um padrão recorrente para praticar, não como uma dívida.</li>
</ol>
<p>Algumas escolas subtraem 22 em vez de somar dígitos (28 → 6 em vez de 10). Seguimos a construção publicada por Ladini, a mesma dos exemplos desta página, para você reproduzir cada número à mão.</p></section>
<section class="card"><h2>Em que ordem ler o seu resultado</h2>
<p>Primeiro o <b>centro</b>, porque ele colore todo o resto. Depois <b>coração</b> e <b>dinheiro</b>, que são as duas perguntas que você realmente trouxe. Em seguida a <b>cauda cármica</b>, devagar: é o padrão embaixo do padrão. Os cantos (linhas familiares) e os círculos pequenos são tempero, não o prato principal. Cada arcano tem um lado em fluxo e uma sombra: um 7 no centro é impulso com rumo; a sombra é empurrar até esgotar. Uma leitura honesta nomeia os dois e procura a tensão entre as posições — é aí que o mapa ganha respeito.</p>
<p>Quer comparar duas pessoas? A <a href="/matrix-destiny-compatibility/">calculadora de compatibilidade</a> monta a matriz combinada de duas datas. E se você gosta de sistemas baseados na data de nascimento, seu <a href="/">mapa gratuito de Desenho Humano</a> é o mapa companheiro: tipo, estratégia e autoridade a partir do mesmo aniversário.</p></section>
{FUNNEL}""",
      [("O que é a Matriz do Destino?","Um sistema de autorreflexão de Natalia Ladini que transforma sua data de nascimento num mapa de oito pontas com os 22 arcanos maiores: centro, coração, linha do dinheiro e cauda cármica. É uma ferramenta contemplativa, não uma ciência nem uma previsão."),
       ("Preciso do meu horário de nascimento?","Não. Só a data é usada: dia, mês e ano."),
       ("Por que outro site me deu números diferentes?","Quase sempre pela regra de redução: algumas escolas subtraem 22; nós somamos os dígitos, seguindo o método publicado de Ladini."),
       ("O mapa completo é grátis mesmo?","Sim: o octagrama completo com centro, coração, dinheiro e cauda cármica é grátis, sem conta nem e-mail.")],
      lang="pt-BR", alternates=ALTS)

#!/usr/bin/env python3
"""Tarot + Rave New Year cluster (2027-01-01).
Rider-Waite numbering here (8 Strength, 11 Justice) — deliberately different
from the Matrix of Destiny Marseille numbering (8 Justice, 11 Strength);
pages explain the difference instead of blending the systems."""
from matrix_pages import FUNNEL

LINKS = """<nav class="mx-links"><a href="/tarot-birth-card-calculator/">Tarot birth card calculator</a><a href="/2027-tarot-card-of-the-year/">2027 tarot card of the year</a><a href="/rave-new-year-2027/">Rave New Year 2027</a><a href="/2027-arcana-calculator/">2027 arcana calculator</a><a href="/arcana-calculator/">Arcana calculator</a><a href="/matrix-of-destiny-calculator/">Matrix of Destiny</a><a href="/transits/">Transits today</a></nav>"""

MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"]

def date_fields(prefix, with_year=True):
    months = "".join(f'<option value="{i+1}">{m}</option>' for i, m in enumerate(MONTHS))
    days = "".join(f'<option value="{i}">{i}</option>' for i in range(1, 32))
    years = "".join(f'<option value="{y}">{y}</option>' for y in range(2027, 1919, -1))
    html = (f'<span class="mx-date"><select id="{prefix}_m" aria-label="Birth month" required>'
            f'<option value="">Month</option>{months}</select>'
            f'<select id="{prefix}_d" aria-label="Birth day" required>'
            f'<option value="">Day</option>{days}</select>')
    if with_year:
        html += (f'<select id="{prefix}_y" aria-label="Birth year" required>'
                 f'<option value="">Year</option>{years}</select>')
    return html + "</span>"

CARDS_JS = """var TAROT={1:["I The Magician","Skill, focus and making something real from what is already on the table."],
2:["II The High Priestess","Intuition, patience and knowledge that arrives quietly rather than on demand."],
3:["III The Empress","Growth, care and abundance built by tending things over time."],
4:["IV The Emperor","Structure, boundaries and the discipline to hold a plan together."],
5:["V The Hierophant","Tradition, teaching and learning the rules before you bend them."],
6:["VI The Lovers","Choice, values and the relationships that reveal what you actually want."],
7:["VII The Chariot","Direction, willpower and momentum once you pick a lane."],
8:["VIII Strength","Gentle persistence — influence through calm rather than force."],
9:["IX The Hermit","Solitude, study and finding your own light before sharing it."],
10:["X Wheel of Fortune","Turning points, cycles and luck meeting preparation."],
11:["XI Justice","Truth, fairness and consequences weighed honestly."],
12:["XII The Hanged Man","Pause, surrender and seeing the same situation from a new angle."],
13:["XIII Death","Endings that clear ground; a chapter closing so another can open."],
14:["XIV Temperance","Balance, moderation and blending opposites into something workable."],
15:["XV The Devil","Attachment, appetite and the habits that quietly run the show."],
16:["XVI The Tower","Sudden change that breaks a structure which could not hold."],
17:["XVII The Star","Hope, healing and a longer view after a hard stretch."],
18:["XVIII The Moon","Dreams, uncertainty and feelings that need time to become clear."],
19:["XIX The Sun","Clarity, vitality and things working in the open."],
20:["XX Judgement","Awakening, reckoning and answering a call you can no longer ignore."],
21:["XXI The World","Completion, integration and a cycle finished well."],
22:["0 The Fool","Beginnings, openness and the courage to start before you feel ready."]};
function digitSum(n){var s=0;String(n).split("").forEach(function(c){s+=parseInt(c,10)});return s}
function reduceTo(n,limit){var steps=[n];while(n>limit){n=digitSum(n);steps.push(n)}return{value:n,steps:steps}}
function cardHtml(label,r,note){var c=TAROT[r.value];
return "<section class='card'><p class='eyebrow'>"+label+"</p><h3>"+c[0]+"</h3><p>"+c[1]+"</p>"+
"<p class='fine'>Arithmetic: "+r.steps.join(" → ")+". "+note+"</p></section>"}"""

BIRTH_JS = """<script>""" + CARDS_JS + """
document.getElementById("birth-card-form").addEventListener("submit",function(e){
e.preventDefault();
var m=parseInt(document.getElementById("bc_m").value,10),
    d=parseInt(document.getElementById("bc_d").value,10),
    y=parseInt(document.getElementById("bc_y").value,10),
    out=document.getElementById("birth-card-result");
var dim=new Date(y,m,0).getDate();
if(!m||!d||!y||d>dim){out.innerHTML="<section class='card'><p>That date does not exist — please check the day and month.</p></section>";return}
var p=reduceTo(m+d+y,22);
var soulSteps=[p.value],s=p.value;while(s>9){s=digitSum(s);soulSteps.push(s)}
var yr=reduceTo(m+d+2027,22);
out.innerHTML="<h2>Your cards</h2>"+
cardHtml("Personality Card",p,"Month + day + year = "+m+" + "+d+" + "+y+" = "+(m+d+y)+", then digits added until 22 or below (22 is The Fool).")+
cardHtml("Soul Card",{value:s,steps:soulSteps},s===p.value?"Your Personality Card is already a single digit, so it is also your Soul Card.":"The Personality Card reduced once more to a single digit — the quieter theme underneath.")+
cardHtml("Your 2027 Year Card",yr,"Greer year-card method: month + day + 2027 = "+m+" + "+d+" + 2027 = "+(m+d+2027)+", digits added until 22 or below. Read it on the <a href='/2027-tarot-card-of-the-year/'>2027 card of the year page</a>.");
out.scrollIntoView({behavior:"smooth",block:"start"});
});</script>"""

YEAR_JS = """<script>""" + CARDS_JS + """
document.getElementById("year-card-form").addEventListener("submit",function(e){
e.preventDefault();
var m=parseInt(document.getElementById("yc_m").value,10),
    d=parseInt(document.getElementById("yc_d").value,10),
    out=document.getElementById("year-card-result");
var dim=[31,29,31,30,31,30,31,31,30,31,30,31][m-1];
if(!m||!d||d>dim){out.innerHTML="<section class='card'><p>That date does not exist — please check the day and month.</p></section>";return}
var yr=reduceTo(m+d+2027,22);
out.innerHTML=cardHtml("Your personal 2027 Year Card",yr,
"Month + day + 2027 = "+m+" + "+d+" + 2027 = "+(m+d+2027)+". Find this card in the thirteen readings below. "+
"Your lifelong Personality and Soul Cards are on the <a href='/tarot-birth-card-calculator/'>birth card calculator</a>.");
});</script>"""

DISCLAIMER = """<section class="card"><h2>A note on how to use this</h2>
<p>Tarot birth cards and year cards are a reflective tradition, not a measurement and not a prediction. Nothing on this page can tell you what will happen in 2027, and no card — however dramatic its name — is a verdict on your health, money or relationships. The honest use is smaller and, we think, better: a card gives you a theme to notice, a question to carry into decisions you were going to make anyway, and a vocabulary for talking about a year while it is still unfolding. If a reading ever pushes you toward a choice your own judgement resists, trust the judgement and put the card down.</p></section>"""

def build(add):
    # 1 TAROT BIRTH CARD CALCULATOR
    add("/tarot-birth-card-calculator/",
      "Tarot Birth Card Calculator — Personality, Soul & 2027 Year Card",
      "Free tarot birth card calculator: Personality Card, Soul Card and your 2027 Year Card from your birth date, with the arithmetic shown. No sign-up.",
      f"""<section class="mx-hero"><p class="eyebrow">Free · No sign-up · Arithmetic shown</p>
<h1>Tarot Birth Card Calculator</h1>
<p class="lede">Two websites, two different birth cards, and suddenly you are not sure who you are supposed to be. It happens constantly with this calculation — and it almost never means you typed your birthday wrong. This tarot birth card calculator uses Mary K. Greer's method, prints every step, and explains below exactly where the other answers come from, so you can stop re-running your own date of birth at 1 a.m. hoping it settles.</p>
<form id="birth-card-form" class="tool">
<label>Your birth date {date_fields("bc")}</label>
<button type="submit">Calculate my birth cards</button>
<p class="fine">Free · no sign-up · no email · calculated in your browser, nothing uploaded. No birth time or place needed — only the calendar date.</p>
</form>
<p class="mx-note"><b>Check us by hand:</b> born 14 March 1990 → 3 + 14 + 1990 = 2007 → 2+0+0+7 = <b>9 The Hermit</b>, Personality and Soul Card in one. Your 2027 Year Card: 3 + 14 + 2027 = 2044 → <b>10 Wheel of Fortune</b>. Run it above and compare.</p>
{LINKS}</section>
<div id="birth-card-result" aria-live="polite"></div>
<section class="card"><h2>“But another site said I was The Sun”</h2>
<p>Take a real birthday: 29 January 1960. Feed it to three calculators and you can collect three different identities before your coffee cools. Our method adds month, day and year as whole numbers — 1 + 29 + 1960 = 1990, then 1+9+9+0 = <b>19, The Sun</b>. A second school adds every digit of the date separately: 2+9+0+1+1+9+6+0 = 28, then 2+8 = <b>10, Wheel of Fortune</b>. A third school, borrowed from Matrix of Destiny arithmetic, takes that same 28 and subtracts 22 instead of adding digits, landing on <b>6, The Lovers</b>. Sun, Wheel, Lovers. Same person, same birthday, three mirrors.</p>
<p>So which one is <i>you</i>? Honestly: whichever lineage you choose to work with, consistently. There is no laboratory result hiding behind any of these. What Greer's whole-number method has going for it is that it is the version most English-language tarot books teach, it treats your birth day as a day (the 29th counts as twenty-nine, not as a 2 and a 9 that never met), and it produces the Personality/Soul pair this whole tradition is built around. That is a reason to pick it. It is not proof the others are fake. The real mistake is mixing schools mid-stream — taking your Personality Card from one site, your Soul Card from another, and a Marseille deck's numbering from a third, then wondering why the reading feels like a stranger's coat.</p>
<p>One more quiet source of “wrong” cards: numbering. We use Rider–Waite order, VIII Strength and XI Justice. Older Marseille decks swap them — VIII Justice, XI Strength — and the Matrix of Destiny follows Marseille. If your card is an 8 or an 11 and another site names the other card, nobody miscalculated. They just shelved the same number in a different lineage.</p></section>
<section class="card"><h2>Do it on paper: three birthdays, including the awkward ones</h2>
<p>The recipe is short. Add month + day + year. Add the digits of that total. If you are still above 22, add digits again. Stop at 22 or below: that is your <b>Personality Card</b>, the style you lead with. Then reduce that number once more to a single digit for your <b>Soul Card</b>, the theme running underneath. Your <b>Year Card</b> is the same recipe with 2027 swapped in for your birth year — for 2027 it can only land between 5 and 17, and all thirteen are read on the <a href="/2027-tarot-card-of-the-year/">2027 tarot card of the year</a> page.</p>
<p><b>The ordinary case.</b> Born 14 March 1990: 3 + 14 + 1990 = 2007 → 9. Already a single digit, so The Hermit does both jobs. People sometimes feel short-changed by this — one card instead of a pair, as if the calculator ran out. Read it the other way: outer and inner theme pointing the same direction. The Hermit who needs solitude to think, and underneath, the same Hermit. No translation layer. Plenty of people with two cards envy that.</p>
<p><b>The sum that overshoots.</b> Born 15 August 1965: 8 + 15 + 1965 = 1988 → 1+9+8+8 = 26. There is no card 26, and this is where people panic or invent one. You just keep going: 2+6 = 8, Strength, Personality and Soul together. Any first digit-sum between 23 and 29 works the same way — it is a doorway, not a destination.</p>
<p><b>The Fool boundary.</b> Born 31 December 1950: 12 + 31 + 1950 = 1993 → 1+9+9+3 = 22. Stop. Twenty-two is The Fool (numbered 0 on the card), and you do <i>not</i> reduce it to 4 for the Personality Card — that reduction is only for the Soul Card, which is indeed 4, The Emperor. The beginner on the surface, building something solid underneath. It is one of the most recognisable pairings in the system, and it only exists if you respect the boundary. Same rule at 19, 20 and 21: The Sun, Judgement and The World stay themselves as Personality Cards. Reducing everything to a single digit immediately is numerology's habit, not this tradition's.</p>
<p>Leap-day babies: use 29, as written. February 29 is your date; the arithmetic does not need it to exist every year. And if your birth date itself is uncertain — adoption records, a wartime registry, a family story that shifts — use the date you have lived by, and hold the result lightly. A mirror you choose beats a verdict you cannot verify.</p></section>
<section class="card"><h2>When your two cards seem to argue</h2>
<p>The pair is where this gets personal, because the two cards frequently pull in opposite directions, and that friction is usually the part people recognise. Read it as a sentence with a tension in it: <i>on the surface I keep doing X; underneath, life keeps asking Y of me.</i></p>
<p>Say you are <b>16 The Tower over 7 The Chariot</b>. On paper: sudden change outside, direction underneath. In a life it can look like this — every few years something structural gives way. A company folds, a landlord sells, a relationship ends in one conversation instead of ten. Friends call you “resilient,” which is true and also exhausting, because nobody asks whether you wanted to rebuild again. The Chariot underneath is not asking for more resilience. It is asking whether you ever get to <i>choose</i> the direction before the floor moves: the move you plan, the resignation you time, the city you pick on purpose. Tower people often discover their agency arrives the moment they stop waiting for the collapse to decide for them.</p>
<p>Or <b>15 The Devil over 6 The Lovers</b>. Surface: appetite, attachment, the 11 p.m. text you know you should not send, the tab you keep open, the job whose money you love and whose terms you hate. Underneath, The Lovers is not about romance here — it is about choosing by values instead of by craving. The useful question is rarely “how do I stop wanting this?” It is “what do I actually want, underneath the wanting?” Sometimes the answer is rest. Sometimes it is to be chosen back. The Devil names the hook; The Lovers asks what the hook is attached to.</p>
<p>Or the quieter mismatch, <b>18 The Moon over 9 The Hermit</b>: a night-shift nurse, say, or anyone whose work runs on other people's emergencies and unclear signals, who then needs total solitude to hear herself think — and feels guilty taking it, because the Moon side of her is so attuned to everyone else's weather. The Hermit underneath is not selfishness. It is maintenance. Without the cave, the intuition she relies on at work turns to static.</p>
<p>Try this with your own pair, in writing, badly, for five minutes: “People see me as someone who… The thing that keeps coming back, whatever I do, is…” If the second sentence surprises you slightly, you have probably found the Soul Card's territory. The full set of pairings is below — Personality Cards 1–9 are their own Soul Card, and 22 The Fool sits over 4 The Emperor.</p>
<table><thead><tr><th>Personality Card</th><th>Soul Card</th><th>How the tension often feels</th></tr></thead><tbody>
<tr><td>10 Wheel of Fortune</td><td>1 The Magician</td><td>Life keeps turning; underneath, learning which levers are actually yours to pull.</td></tr>
<tr><td>11 Justice</td><td>2 The High Priestess</td><td>You keep the accounts fair in public. Privately, you knew before you could prove it.</td></tr>
<tr><td>12 The Hanged Man</td><td>3 The Empress</td><td>Long pauses that look like doing nothing — while something is quietly being grown.</td></tr>
<tr><td>13 Death</td><td>4 The Emperor</td><td>Chapters end cleanly around you; the work is building what survives the ending.</td></tr>
<tr><td>14 Temperance</td><td>5 The Hierophant</td><td>You blend and mediate for everyone, and still want one teacher or tradition to trust.</td></tr>
<tr><td>15 The Devil</td><td>6 The Lovers</td><td>Appetite runs the surface. Values are the argument underneath it.</td></tr>
<tr><td>16 The Tower</td><td>7 The Chariot</td><td>Structures fall; the lesson is choosing a direction before they do.</td></tr>
<tr><td>17 The Star</td><td>8 Strength</td><td>Hope people can see, held up by patience they cannot.</td></tr>
<tr><td>18 The Moon</td><td>9 The Hermit</td><td>Tuned to everyone's weather, restored only by being alone with your own.</td></tr>
<tr><td>19 The Sun</td><td>1 The Magician</td><td>Warmth and visibility outside; a private apprenticeship in real skill.</td></tr>
<tr><td>20 Judgement</td><td>2 The High Priestess</td><td>Big reckonings in public, answered first by listening in private.</td></tr>
<tr><td>21 The World</td><td>3 The Empress</td><td>You finish things beautifully. Tending things slowly is the harder art.</td></tr>
</tbody></table>
<p>Notice that each Soul Card sits under two or three Personality Cards. So the friend who shares your Soul Card but leads completely differently in public is not a contradiction — in this tradition you are working the same underlying theme with different equipment. Comparing pairs with a partner is often more revealing than comparing sun signs, precisely because it names the friction instead of the label.</p></section>
<section class="card"><h2>Five misreadings worth dropping</h2>
<p><b>“Death / The Devil / The Tower means something bad is coming.”</b> No. A birth card is a lifelong theme, not an event forecast. Death as a Personality Card describes someone who ends chapters cleanly and reinvents; it says nothing about anyone's lifespan. If a reading leaves you frightened about your health or safety, it has been misused — put it down.</p>
<p><b>“My card doesn't sound like me, so I must have calculated wrong.”</b> Sometimes the card describes the role you were handed, not the one you would pick — the family mediator with Temperance, the eldest child with The Emperor. Sometimes it describes who you are at work and not at home. Give it a month of noticing before you reject it; and if it still fits like someone else's shoes, you are allowed to leave it on the shelf. It is a mirror on offer, not an identity assigned.</p>
<p><b>“We have incompatible birth cards.”</b> There is no compatibility table in this tradition, whatever the internet has invented since. Two pairs can describe a dynamic — a Tower person and an Emperor person will negotiate change differently — but that is a conversation starter, not a verdict on a relationship.</p>
<p><b>“I need my birth time, like astrology.”</b> You don't. Time and place change nothing here, which is exactly why this is the calculation people with unknown birth times can still use. (If that is you and you also want a Human Design chart, our <a href="/unknown-birth-time/">unknown birth time checker</a> shows which parts of a chart hold steady across the day.)</p>
<p><b>“My Matrix of Destiny numbers don't match, so one of them is broken.”</b> They are different instruments. The <a href="/matrix-of-destiny-calculator/">matrix</a> assigns arcana by position — day, month, center, each read where it sits — in Marseille numbering. Birth cards collapse the whole date into one pair, Rider–Waite style. A map with many rooms versus the name on the front door. Your <a href="/arcana-calculator/">arcana</a> and your birth cards disagreeing is the normal state of affairs, and comparing your <a href="/2027-arcana-calculator/">2027 arcana</a> with your 2027 Year Card above is a genuinely interesting way to see two traditions circle the same year.</p>
<p>If you want this kind of written depth for your Human Design chart — type, strategy, authority and profile interpreted properly — that is our $9.90 report, one-time, no auto-renewal on single reports; unlimited with Pro ($6.99/mo or $49/yr). The cards above stay free either way. See <a href="/pricing/">pricing</a>, or start with your <a href="/">free Human Design chart</a>.</p></section>
{DISCLAIMER}
{FUNNEL}
{BIRTH_JS}""",
      [("How do I calculate my tarot birth card?",
        "Add your birth month, day and year as whole numbers, then add the digits of the total until you reach 22 or below. That is your Personality Card (22 is The Fool). Reduce it once more to a single digit for your Soul Card. Example: 14 March 1990 → 3+14+1990=2007 → 9, The Hermit for both."),
       ("What is the difference between the Personality Card and the Soul Card?",
        "The Personality Card describes your outer style and coping strategies; the Soul Card, its single-digit reduction, describes the underlying theme or lesson. If the Personality Card is already a single digit, one card serves as both."),
       ("Do I need my birth time or place?",
        "No. Birth cards use only the calendar date. Time and place change nothing in this system."),
       ("Why did another site give me a different birth card?",
        "Three common reasons: some schools add every digit of the date separately, some subtract 22 from totals above 22 (Matrix of Destiny style), and Marseille-numbered decks swap Strength (VIII) and Justice (XI) compared with Rider–Waite. This page uses Mary K. Greer's whole-number method and prints its arithmetic so you can see where methods part."),
       ("What if my digit sum is more than 22, like 26?",
        "Keep adding digits: 26 becomes 8. Only stop at 22 or below. And stop at exactly 22 — that is The Fool as Personality Card, with 4 The Emperor as its Soul Card."),
       ("Is my birth card the same as my Matrix of Destiny arcana?",
        "No. The matrix assigns arcana numbers by position (day, month, center and more) in Marseille numbering, while birth cards reduce the whole date to one Personality/Soul pair in Rider–Waite numbering. Different questions, different arithmetic — both can be used side by side."),
       ("What is my 2027 Year Card?",
        "Month + day + 2027, digits added until 22 or below. For 2027 the result always falls between 5 and 17. The calculator above gives yours, and the 2027 card of the year page reads all thirteen possibilities.")])

    # 2 2027 TAROT CARD OF THE YEAR
    add("/2027-tarot-card-of-the-year/",
      "2027 Tarot Card of the Year — XI Justice & Your Personal Year Card",
      "The collective tarot card of 2027 is XI Justice (2+0+2+7=11), with II The High Priestess beneath. Find your personal 2027 Year Card and read all thirteen possibilities.",
      f"""<section class="mx-hero"><p class="eyebrow">2027 · Collective card XI Justice · Personal card below</p>
<h1>2027 Tarot Card of the Year</h1>
<p class="lede">Maybe your 2027 card came up Death, The Tower or The Devil and you screenshotted it to a friend with “great, thanks.” Or it came up Temperance and you felt a small, guilty yawn — is that it? Both reactions miss what a year card is for. The collective 2027 tarot card of the year is <b>XI Justice</b> (2+0+2+7 = 11), with <b>II The High Priestess</b> underneath (1+1 = 2). Your personal card is where that weather lands. Neither one is a forecast, and the “boring” ones are usually the years that quietly change everything.</p>
<form id="year-card-form" class="tool">
<label>Your birth month and day {date_fields("yc", with_year=False)}</label>
<button type="submit">Find my 2027 Year Card</button>
<p class="fine">Free · no sign-up · calculated in your browser. Birth year is not needed for a year card. For your lifelong Personality and Soul Cards, use the <a href="/tarot-birth-card-calculator/">birth card calculator</a>.</p>
</form>
{LINKS}</section>
<div id="year-card-result" aria-live="polite"></div>
<section class="card"><h2>Justice is not abstract. It looks like four ordinary decisions</h2>
<p>Forget scales and swords for a minute. In an actual life, a Justice year tends to show up at a desk, in a group chat, or across a kitchen table — in moments where something has been vaguely unfair for a while and the vagueness stops working.</p>
<p><b>The contract you keep meaning to read.</b> A freelance designer signs a client's standard agreement in February because the project starts Monday and the PDF is fourteen pages. Buried in it: unlimited revisions, and ownership of everything she makes during the engagement, including her Sunday side project. Justice asks a plainer question: did you agree to this, or did you just not look? Read the clause, ask for the change in writing, keep the email. Boring — and the difference between a bad month and a bad year.</p>
<p><b>The split nobody wants to calculate.</b> Three siblings, a parent's house, one of them lived nearby and did the hospital runs for six years. Or simpler: two flatmates, one always covering the deposit, the cleaning, the landlord calls. Justice years have a way of making the unspoken ledger audible. The work is not winning the argument; it is putting real numbers and real hours on the table before resentment does it for you, less accurately.</p>
<p><b>The apology sitting in your drafts.</b> You know the one. Typed in November, edited four times, never sent because the timing was never right. Justice is unimpressed by timing. A clean apology — what happened, what it cost them, what you are doing differently, no paragraph of self-defence — is this card in its most usable form. Notice how different it feels from an apology designed to make <i>you</i> feel better. The scales can tell.</p>
<p><b>The boundary you have hinted at for a year.</b> The parent who calls during work. The manager who messages at 10 p.m. The friend whose crises always land on your one free evening. Hinting is not fairness to anyone, including them — they cannot respect a line they cannot see. Stated once, kindly, in daylight: that is the whole technique.</p>
<p>Try the daylight test on whichever of these is yours. Write the decision in one sentence, as if you had to read it aloud to everyone it affects. Then two columns: what is actually true here, with evidence; and what is merely convenient for me to believe. Then wait 48 hours before acting — that pause is the High Priestess underneath Justice, the part of 2027 that says not everything true needs announcing today, and not every decision improves by being crowdsourced in the group chat. Justice weighs what can be shown. She guards what is not ready to be shown. A year asking for both punishes snap judgement, including — especially — your own.</p>
<p>One numbering note, because it causes real confusion every January. Rider–Waite decks number Justice XI and Strength VIII; older Marseille decks reverse the pair. So a Marseille reader will call 2027 a Strength year, and our <a href="/2027-arcana-calculator/">2027 arcana calculator</a>, which follows Matrix of Destiny numbering, says the same. Not rival prophecies — two lineages reading the number 11. Held together they make a decent brief: tell the truth, settle the account, steady hand, no raised voice.</p></section>
<section class="card"><h2>When your personal card and the collective card disagree</h2>
<p>Your personal Year Card — month + day + 2027, digits added down to 22 or below — can only land between 5 and 17 this year. Thirteen cards. Nobody draws The Fool or The World for 2027; the arithmetic does not reach them. Which raises the question people actually ask us: <i>my card says one thing, Justice says another — which one wins?</i></p>
<p>Neither. They answer different questions. Think of Justice as the year's weather and your card as the room you will mostly be standing in. A <b>Star year (17)</b> inside a Justice year is not “hope, cancelled by paperwork.” It is recovery that holds this time because it is built on truthful ground — the honest budget under the hopeful plan, the real conversation under the fresh start. A <b>Tower year (16)</b> inside Justice usually reads less like random disaster and more like a structure finally failing an audit it was always going to fail; the question shifts from “why is this falling?” to “what was it standing on?” And a <b>Hermit year (9)</b> inside Justice is the interesting friction: the collective mood says settle accounts in the open, your card says go quiet and study. The resolution is sequencing, not surrender — do the one honest conversation, sign the one document, then take your solitude with a clear conscience instead of using it as a hiding place.</p>
<p>Two practical conventions, pick one and keep it. This page switches your Year Card on January 1; some readers switch on your birthday, which makes the card run birthday-to-birthday. Either is defensible, switching conventions mid-year because you prefer the other card is not. And if your <a href="/2027-arcana-calculator/">2027 arcana</a> names a different card entirely — different formula, Marseille numbering — that is two lenses, not an error. Where they rhyme, take notes. Where they clash, you have been given two questions instead of one, which in a Justice year is arguably the point.</p></section>
<section class="card"><h2>The thirteen possible 2027 Year Cards, in four kinds of year</h2>
<p>Find yours. Each one gets a scene instead of a horoscope, because a scene is something you can recognise in March, when January's intentions have worn off.</p>
<h3>Years that ask you to sign up for something</h3>
<p><b>5 — V The Hierophant.</b> The year you finally take the course, join the guild, sit under a teacher instead of collecting free videos about the thing. A nurse finally taking the certification she has dodged for three years; a couple deciding what their relationship actually is, in words. Institutions will frustrate you and also, this year, mostly work — if you learn how they actually operate. <i>Reminder: whose teaching are you ready to take seriously?</i></p>
<p><b>6 — VI The Lovers.</b> Not primarily romance — a fork. Two job offers, two cities, the relationship as it is versus the life you keep describing. Only one option survives the question “which can I say out loud without flinching?” In a Justice year, the choice that requires keeping a secret from yourself is the wrong one. <i>Reminder: stop keeping every option open and see what you actually choose.</i></p>
<p><b>7 — VII The Chariot.</b> Momentum, finally — two horses pulling in different directions, held by one driver. The year works when you pick the lane and stop carrying the other life as a spare: a move, a launch, a training block. Speed is fine; speed used to dodge the Justice question — is this route defensible, who pays for it — is how Chariot years crash. <i>Reminder: name the destination in one sentence.</i></p>
<h3>Years that ask you to slow down on purpose</h3>
<p><b>8 — VIII Strength.</b> The difficult colleague, the long negotiation, the teenager, the parent who will not be hurried. Force will be available all year and will keep backfiring; calm, repeated, kind pressure is what moves things. This is also the year people quietly get strong in the literal sense — the unglamorous rehab exercises, done daily, that nobody applauds. <i>Reminder: where are you gripping harder when you should be breathing slower?</i></p>
<p><b>9 — IX The Hermit.</b> Two protected hours a week — that is the whole assignment, and it will feel like falling behind because everyone else's year looks louder. Research, writing, the deep skill. Hermit years are where the next decade gets decided, in private. Tell people you are in a study season so the quiet is not misread as a sulk. <i>Reminder: what would you know by December if you protected the hours?</i></p>
<p><b>12 — XII The Hanged Man.</b> The project stalls, the visa waits, the house sale hangs. You can refresh your inbox all year, or notice the pause is showing you the situation upside down — from your partner's chair, the chair of the person you keep calling difficult. Something you surrender — a timeline, a title, being right — turns out to be the price of the next thing, and cheaper than you feared. <i>Reminder: what does this look like from the other chair?</i></p>
<p><b>14 — XIV Temperance.</b> The “boring” card, often the most consequential. Blending work and rest, ambition and a body that has opinions, two people's habits into one household. The alchemy is in the proportions, adjusted weekly — not one heroic January overhaul that collapses by February. If your last three years were extremes, this is the first sustainable one. <i>Reminder: the middle path is a path, not a failure to commit.</i></p>
<h3>Years when the floor moves</h3>
<p><b>10 — X Wheel of Fortune.</b> A phase ends and another begins, and timing does half the work. The industry reshuffles, the role you wanted opens because someone else left, the relationship changes gear. You cannot control the wheel; you can be ready at the floor it pauses on — documents in order, skills warm, savings not entirely theoretical. Treat “permanent” arrangements, good and bad, as phases with good PR. <i>Reminder: what have you been calling permanent that is actually a season?</i></p>
<p><b>13 — XIII Death.</b> Read this plainly: a chapter finishes. A job, a role, an identity — “the one who always hosts” — stops being yours. Not a prediction about anyone's health; anyone who reads it that way is misusing the card. Grieve it properly, even if you chose it, and it frees surprising energy. Keep it alive out of habit and the whole year smells of it. <i>Reminder: what has already ended that you are still watering?</i></p>
<p><b>16 — XVI The Tower.</b> The structure that could not hold, doesn't: a restructure, an exit, a truth landing in a family group chat at 9 p.m. In retrospect it is usually clarifying — the crack was visible for a long time and everyone was politely not looking. In a Justice year, build back only on what passes the daylight test, and keep documents, savings and friendships in good order; they are the scaffolding for what comes next. <i>Reminder: which of your structures is load-bearing, and which is only familiar?</i></p>
<h3>Years that put a spotlight on truth and appetite</h3>
<p><b>11 — XI Justice.</b> Your card matches the collective card: a double dose. Expect the year to keep presenting the same exam in different rooms — the contract, the split, the apology, the boundary — until the honest version becomes your default rather than your effort. People with this card often report that things they fudged for years suddenly require precision. That is not punishment. It is the year agreeing to take you seriously. <i>Reminder: decide as if you had to explain it, in full, to everyone it affects.</i></p>
<p><b>15 — XV The Devil.</b> Also not a doom card — an inventory card. What owns a slice of you: the habit, the debt, the dynamic, the feed. Desire is information, not instruction; chemistry is sometimes compulsion with good lighting. In a Justice year the move is daylight, not shame — write down what the habit costs in hours and money and look at the number. Most people have never seen it in one place. <i>Reminder: what would you do with what this quietly consumes?</i></p>
<h3>And the year after the hard years</h3>
<p><b>17 — XVII The Star.</b> Hope, unsentimental kind: the long view returning after a stretch where you could only see the next bill, the next shift. Plant things whose harvest is years away; be seen as you actually are. Do not rush to fill the quiet with a new emergency — recovery is allowed to be the project. <i>Reminder: if you believed recovery was real, what would you start now?</i></p></section>
<section class="card"><h2>How to carry a year card without dreading it</h2>
<p>Put the card where you will trip over it in April — a note in your phone, the first page of a notebook — with one sentence: what would count, by December, as having lived this theme well? Not a goal. Evidence. For a Hermit year: “I know the thing I set out to study.” For Justice: “No unsent apologies, no unread contracts.” Then check it four times a year, briefly, the way you would check a compass rather than a scoreboard. If the card was frightening in January, notice how ordinary its actual arrivals were. If it was boring, notice what it quietly built. That noticing is the entire practice; the card is just the excuse to do it.</p>
<p>For the layer underneath the yearly one — your Human Design type, strategy and authority, interpreted in writing — our full report is $9.90 one-time, unlimited with Pro ($6.99/mo or $49/yr), no auto-renewal on single reports. Start with the <a href="/">free chart</a>, or see <a href="/pricing/">pricing</a>.</p></section>
{DISCLAIMER}
{FUNNEL}
{YEAR_JS}""",
      [("What is the tarot card of the year for 2027?",
        "XI Justice in Rider–Waite numbering, because 2+0+2+7=11. Reduced once more (1+1=2), II The High Priestess is the year's underlying card. Marseille-numbered decks call XI Strength instead, which is why some readers name Strength as 2027's card."),
       ("How do I find my personal 2027 Year Card?",
        "Add your birth month, birth day and 2027, then add the digits until the total is 22 or below. Example: born 14 March → 3+14+2027=2044 → 10, Wheel of Fortune. The calculator above does it for you."),
       ("Why can a 2027 Year Card only be 5 to 17?",
        "Because month + day + 2027 always totals between 2029 and 2070, and the digit sums of those totals only ever produce 5 through 17. Thirteen cards are possible; the rest of the Major Arcana cannot occur this year."),
       ("My Year Card is Death, The Tower or The Devil. Should I worry?",
        "No. A year card is a reflective theme, not a forecast. Death points to a chapter ending, The Tower to a structure that could not hold, The Devil to habits and attachments worth examining in daylight. None of them predicts events, illness or loss."),
       ("When does my Year Card change — January 1 or my birthday?",
        "This page follows the calendar year, switching on January 1. Some readers switch on their birthday instead. It is a matter of school and taste; pick one convention and stay consistent."),
       ("Is the Year Card a prediction for 2027?",
        "No. It is a reflective theme from the tarot tradition — a question to carry through the year, not a forecast of events. Nothing here promises outcomes in love, career or health.")])

    # 3 RAVE NEW YEAR 2027
    add("/rave-new-year-2027/",
      "Rave New Year 2027 — January 22, Gate 41 & the Sleeping Phoenix",
      "The Human Design (Rave) New Year 2027 begins January 22 when the Sun enters Gate 41 — plus the Cross of the Sleeping Phoenix global cycle shift on February 15, 2027, explained plainly.",
      f"""<section class="mx-hero"><p class="eyebrow">Human Design calendar · Gate 41 · January 22, 2027</p>
<h1>Rave New Year 2027</h1>
<p class="lede">January 1 came and went and you felt… nothing much. The gym membership survived until about the 9th, the journal has four entries, and somewhere around the second week a familiar voice started up: <i>everyone else can do this, is my willpower just broken?</i> Human Design has a kinder and more interesting answer. In this system the year does not begin on January 1 at all. The Rave New Year 2027 begins on <b>January 22</b>, when the Sun enters <b>Gate 41</b> — which means that for the first three weeks of January, you were not behind. The year had not started yet.</p>
<p><a class="cta" href="/">Get your free Human Design chart</a> <a class="cta" href="/transits/">See today's transit</a></p>
{LINKS}</section>
<section class="card"><h2>Why January 22 feels different from January 1</h2>
<p>January 1 is a calendar convention. Nothing in the sky marks it; it lands in the middle of winter, in the middle of the holidays, in the middle of most people's lowest-energy fortnight of the year — and then we act surprised when resolutions made in that state do not survive contact with a Tuesday. The Rave New Year is an astronomical moment instead: the Sun, moving through the zodiac, crosses into Gate 41 at 2° Aquarius, the first gate of the Human Design mandala year (in 2027, around 06:40 UTC on January 22; treat the exact minute as approximate and check an ephemeris if precision matters to you). From there the Sun visits all 64 gates in sequence over the following twelve months, five or six days each, and the background <a href="/transits/">transit</a> weather resets to its starting point.</p>
<p>Gate 41 sits in the Root center, the pressure center, and its theme is contraction before expansion: the held breath, the fantasy of what could be, hunger for a new experience that has not yet found its form. It begins the channel of recognition, 41–30 — wanting, imagining, and eventually feeling your way into what is actually worth wanting. Notice what that asks of you. Not a five-year plan. Not a word of the year chosen under duress on December 31. Just: <i>what are you genuinely hungry for, and is the hunger yours, or borrowed from the room?</i> In a year whose tarot collective card is <a href="/2027-tarot-card-of-the-year/">XI Justice</a>, the question sharpens nicely — desire, weighed honestly.</p>
<p>That reframe alone is worth something. The three weeks between the fireworks and January 22 stop being a failed start and become what they actually are in this system: the end of the old year, a contraction, a held breath. You are allowed to still be finishing things. You are allowed to not know yet.</p></section>
<section class="card"><h2>January 1–22: three weeks, used on purpose</h2>
<p>Here is a way to spend the gap that does not require willpower, because each week asks for less than a resolution does.</p>
<p><b>Week one — close the old year properly (roughly January 1–7).</b> Not planning. Closing. Return the borrowed thing. Cancel the subscription you have been meaning to cancel since October. Answer the email that has been sitting there radiating low-level guilt, or delete it on purpose instead of by drift. Write down, in plain words, what last year actually was — not the highlight reel, the real one: what you built, what it cost, what ended without ceremony. Most people never review the year that ended; they just get handed a new one and told to perform. This week is the review.</p>
<p><b>Week two — notice the hunger, don't feed it yet (January 8–14).</b> Keep a note on your phone. Every time envy flickers — someone's studio, someone's move to a smaller city, someone's apparently unhurried mornings — write down what exactly you envied, in one line. Envy is data with bad manners; underneath the sting it is usually Gate 41 doing its job, pointing at a genuine appetite. By the 14th you will have a list, and it will not look like your December 31 resolutions. It will look like your actual life asking for something specific. Do not act on it yet. Just let it be accurate.</p>
<p><b>Week three — one small experiment (January 15–21).</b> Pick the smallest item on the list and test it at embarrassingly low stakes. Curious about mornings? Two of them, not thirty. Hungry to make things again? One Saturday, cheap materials, no audience. Thinking about leaving the job? One honest conversation or one updated CV, not a resignation letter written at midnight. Experiments give your <a href="/authorities/">inner authority</a> something real to respond to; fantasies only give it more fantasy.</p>
<p><b>January 22 — mark it, lightly.</b> An evening, not a ceremony. Read the envy list and the experiment results. Write the hunger in one plain sentence before you write any goals: “I want work that uses my hands.” “I want to stop being the family's emergency service.” Then, and only then, one or two goals that serve that sentence. Check the <a href="/transits/">transit</a> as the Sun moves through Gate 41's six lines over the following days if you enjoy that layer — each line colours the theme, from first-line caution to sixth-line perspective. None of it changes your chart. It is weather, and weather is worth dressing for.</p></section>
<section class="card"><h2>Gate 41 pressure, by type: five different Januarys</h2>
<p>Your <a href="/types/">type</a> and strategy do not change with the calendar. But a pressure gate opening the year lands differently depending on your design — here is how it tends to feel from the inside, and what each type's strategy actually asks for in practice.</p>
<h3><a href="/types/generator/">Generators</a> — the itch is not the instruction</h3>
<p>It is January 20, you are in the kitchen, and the pressure arrives as a restless certainty that you should <i>start something, anything, now</i> — a course, a business, a marathon plan. For a Generator that itch is information, not a green light. Your strategy is to respond: let life put an actual option in front of you, then listen for the sacral sound, the uh-huh or the uh-uh that arrives before your mind starts negotiating. So the practice this month is almost offensively simple. Notice what genuinely lights you up when it crosses your path — the colleague's project you keep volunteering for, the class you keep clicking on — and write those down. A January spent collecting real responses is not a slow start. For you, it is the only start that holds.</p>
<h3><a href="/types/manifesting-generator/">Manifesting Generators</a> — three plans by lunch</h3>
<p>You felt the itch and by lunch there are three plans, two domain names and a spreadsheet. Nobody is going to slow you down, and honestly nobody should. The step that costs you is the boring one in the middle: informing. Picture it concretely — you have decided to restructure your whole work week around the new project, and your partner, your team or your clients find out when the calendar invites land. In a Justice-flavoured year, that skipped conversation is where the friction breeds. So: respond first (is this a sacral yes, or just speed looking for a vehicle?), send the one informing message — “I'm shifting my Fridays to this from February; here's what changes for you” — then move at your natural pace. Ten minutes of informing buys you months of not being resisted.</p>
<h3><a href="/types/manifestor/">Manifestors</a> — say it before you launch it</h3>
<p>Gate 41 is initiation pressure, and initiation is your gift, so this year-start may feel less like pressure and more like recognition: the urge to start the thing that does not exist yet, that nobody asked for. Your strategy's price is informing, and it is worth paying in full sentences. Not “big changes coming 👀” — the actual thing, to the actual people it touches, before you begin: “I'm starting X in February. It will mean Y for you. I wanted you to hear it from me.” Here is the quiet test this month: the urge that survives being spoken aloud, in daylight, to the people affected, is usually the real one. The urge that needs secrecy to stay exciting is often just pressure looking for a door.</p>
<h3><a href="/types/projector/">Projectors</a> — do not audition for the year</h3>
<p>A pressure gate opening the year can tempt you into the oldest Projector trap: proving yourself by working like a Generator, louder and longer than everyone, hoping effort will be mistaken for recognition. It will not be, and you will be tired in a way sleep does not fix. Your year improves when your seeing is recognised and invited — so January is for positioning, not performing. Rest properly. Make your work findable. Have the one conversation where you offer your perspective to someone who has actually asked. And when the invitation comes, check it against your authority before you say yes out of relief at being wanted. Being invited to the wrong thing is still the wrong thing.</p>
<h3><a href="/types/reflector/">Reflectors</a> — whose hunger is this?</h3>
<p>You sample the collective weather more than anyone, and Gate 41's collective hunger will be loud this month — everyone around you suddenly wanting more, faster, different. Your practice is the distinction only you can make: which environments make the hunger feel like yours, and which make it feel like everyone else's echo? Spend time in both kinds of places in January and notice. A friend's flat where you leave calm and clear; an office where you leave buzzing with ambitions you do not recognise by morning. That contrast is your compass for the year. And as always, give big decisions their full lunar cycle. A decision that is still true after a month of weather is a decision. The rest was weather.</p>
<p>Not sure of your type, or working without a birth time? Start with the <a href="/">free chart calculator</a>, or the <a href="/unknown-birth-time/">unknown birth time checker</a> if your time is uncertain. The written interpretation — strategy, authority, profile and centers in depth — is our $9.90 report, one-time, unlimited with Pro ($6.99/mo or $49/yr); see <a href="/pricing/">pricing</a>.</p></section>
<section class="card"><h2>February 15, 2027: the Sleeping Phoenix, without the panic</h2>
<p>Three weeks after the Rave New Year, the tradition marks something much larger: on <b>February 15, 2027</b>, the global cycle — the background programme said to theme an entire era — shifts into the <b>Cross of the Sleeping Phoenix</b>. In this system these cycles turn roughly every four centuries. The outgoing Cross of Planning is associated with tribal themes: community, bargains, institutions, caring for the group in exchange for loyalty and support — contracts, companies, safety nets. The incoming cycle is associated with individual themes: personal spirit, self-empowerment, creativity, meaning found from the inside rather than supplied by the tribe. The Planning era asked, <i>what does the group need, and what do I get for providing it?</i> The Sleeping Phoenix, in the literature, asks closer to <i>what is my own spirit actually here to do, whether or not the group applauds?</i></p>
<p>Now the part that matters, because this date attracts more hype than almost anything else in Human Design. <b>Your chart does not change.</b> Your type, strategy, authority, profile, centers and gates come from your birth moment and will be identical on February 16. Anyone telling you that you will become a different type, that your chart expires, or that you need to pay someone to “activate” you for the new era is selling something — that is the red flag, every time. Second: even within the tradition, this is a background change unfolding over years, not a switch that flips the world overnight. If February 15 feels like an ordinary Tuesday, that is consistent with the teaching, not evidence you missed your moment. And honestly: a 400-year cycle cannot be tested against data, and this page will not pretend otherwise. It is a story the tradition tells about where things are heading. Stories can still be useful — this one rhymes with what many people already report feeling about hollow institutions and the pull toward smaller, more authentic work — as long as you hold it as a lens, not a forecast.</p>
<p>Stripped of hype, the sensible response is unglamorous and would be good advice in any year. Know your own design well enough to stop outsourcing decisions to group pressure. Build skills and income that do not depend entirely on one institution's goodwill. Keep your bargains honest and your accounts settled — a fitting practice in a <a href="/2027-tarot-card-of-the-year/">Justice year</a>. And treat your creative and spiritual life as a real responsibility rather than a reward for finishing everything else, because in the Sleeping Phoenix story, that <i>is</i> the work. If you enjoy cross-checking traditions, set your <a href="/2027-arcana-calculator/">2027 arcana</a> and your <a href="/tarot-birth-card-calculator/">tarot birth cards</a> alongside it. Three vocabularies, one recurring suggestion for 2027: get honest about what is yours to do, and start there — on January 22, not January 1, and without beating yourself up about the difference.</p></section>
<section class="card"><h2>The dates, on one card</h2>
<ul>
<li><b>January 1–21</b> — the old year, closing. Review, notice the hunger, run one small experiment. You are not behind.</li>
<li><b>January 22</b> — Rave New Year: the Sun enters Gate 41. Name the hunger in one sentence, then set goals that serve it.</li>
<li><b>February 15</b> — Cross of the Sleeping Phoenix begins in the tradition's calendar. Your chart is unchanged; the background story shifts from tribal planning to individual spirit.</li>
<li><b>All year</b> — decide by your own <a href="/authorities/">authority</a>, not by the weather. Transits and cycles are context; your strategy is the instruction.</li>
</ul>
<p>New to all of this? <a href="/what-is-human-design/">What is Human Design?</a> is the five-minute version, and <a href="/how-to-read-human-design-chart/">how to read your chart</a> is the order to read it in once you have generated it free above.</p></section>
{DISCLAIMER}
{FUNNEL}""",
      [("When is the Rave New Year in 2027?",
        "January 22, 2027, when the Sun enters Gate 41 at 2 degrees Aquarius — around 06:40 UTC. Treat the exact minute as approximate and consult an ephemeris if you need precision; the date is the point for most readers."),
       ("Why does the Human Design year start on January 22 instead of January 1?",
        "January 1 is a calendar convention with no astronomical marker. The Rave New Year marks the Sun entering Gate 41, the first gate of the Human Design mandala year, from which the Sun then visits all 64 gates in sequence."),
       ("What is Gate 41?",
        "Gate 41, in the Root center, is the gate of contraction: pressure, fantasy and hunger for new experience. It begins the channel of recognition (41-30) and, in this system, corresponds to the start codon of the genetic code — which is why it opens the year."),
       ("What should I do between January 1 and January 22?",
        "Treat it as the old year closing: review what last year actually was, notice what you genuinely hunger for (envy is a useful clue), and run one small experiment. Then mark January 22 by naming the hunger in one sentence before setting goals."),
       ("What is the Cross of the Sleeping Phoenix?",
        "In Human Design tradition, the global background cycle that begins February 15, 2027, succeeding the Cross of Planning. The Planning cycle is associated with tribal, transactional themes — community, bargains, institutions. The Sleeping Phoenix is associated with individual themes: personal spirit, creativity and self-directed meaning. It is a traditional teaching, not a verified forecast."),
       ("Will my Human Design chart change on February 15, 2027?",
        "No. Your type, strategy, authority, profile, centers and gates come from your birth moment and do not change. The Sleeping Phoenix shift is described as a slow background change in collective themes, unfolding over years — not a change to any individual's chart."),
       ("Is the Sleeping Phoenix a prediction?",
        "It is a teaching within the Human Design tradition about long global cycles. It cannot be tested against data, and this page presents it as a reflective lens, not a forecast of events.")])

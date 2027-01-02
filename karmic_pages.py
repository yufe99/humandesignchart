#!/usr/bin/env python3
"""Karmic tail calculator page (2027-01-02). Handwritten; algorithm identical
to matrix.js calc(): tail = [r(D+E), r(D+r(D+E)), D]."""
from matrix_pages import tool, LINKS_EN, FUNNEL

def build(add):
    add("/karmic-tail-calculator/",
      "Karmic Tail Calculator — Matrix of Destiny, Free",
      "Free karmic tail calculator: birth date in, your three Matrix of Destiny tail numbers out, with the arithmetic shown and a calm, fear-free reading of each position.",
      f"""<section class="mx-hero"><p class="eyebrow">Free · No sign-up · Arithmetic shown</p>
<h1>Karmic Tail Calculator</h1>
<p class="lede">Three numbers down the bottom ray of your Matrix of Destiny chart — the pattern that keeps showing up in different jobs, partners and decades, wearing different clothes. Enter your birth date and we will calculate your tail, show every step of the math, and read it without the fear marketing.</p>
{tool(karmic=True,example="1990-05-17")}
<p class="mx-note"><b>Example, so you can check us:</b> born 17 May 1990 → portrait 17, talent 5, resource 19, life task 5, center 10. Near-center point: 5 + 10 = <b>15</b>. Hinge: 5 + 15 = <b>20</b>. Tip: the life task itself, <b>5</b>. Karmic tail <b>15–20–5</b> (The Devil, Judgement, The Hierophant). Run it above — same numbers, or we have a bug.</p>
{LINKS_EN}</section>

<section class="card"><h2>First, the thing nobody tells you: the tail is not a sentence</h2>
<p>Most people meet their karmic tail at 1 a.m., three calculators deep, having just read that their numbers mean "love magic," "a cursed lineage" or "debts from a past life that must be cleared" — usually one scroll above a payment button. So let us say the quiet part plainly: <b>nobody can clear your tail for money, because there is nothing to clear.</b> In Natalia Ladini's system the tail is a description of a recurring pattern, closer to a habit loop than to a debt ledger. A habit can be practiced differently. That is the whole point of knowing it.</p>
<p>Notice, too, what the scary names actually are. The tail is built from the same 22 Major Arcana as every other position in the chart, so of course many tails contain The Devil (15), The Tower (16) or The Moon (18) — with three positions drawn from 22 cards, a "dark" card landing somewhere on the bottom ray is ordinary arithmetic, not a special mark on you. A 15 on your tail does not mean addiction or ruin; in this tradition it points at desire and appetite as the doorway of your loop — wanting something intensely, then organizing your life around the wanting. Plenty of founders, artists and athletes run on exactly that fuel. The number names the energy, not the outcome.</p>
<p>If your tail frightened you on another site, the fear was the product being sold. Here the tail is free, the math is printed, and the reading below ends in something you can do this week.</p></section>

<section class="card"><h2>How the three numbers are built</h2>
<p>The tail needs only your birth date — no time, no birthplace, no name — and one rule: <b>any total above 22 is reduced by adding its digits</b> (29 → 11, 40 → 4), because every position must land on one of the 22 arcana. 22 itself stays 22, The Fool.</p>
<ol>
<li><b>Portrait</b> — your birth day, reduced if above 22. <b>Talent</b> — your birth month, as-is. <b>Resource</b> — the digits of your birth year added, then reduced.</li>
<li><b>Life task</b> — portrait + talent + resource, reduced. This is the bottom tip of the chart, and it will reappear as the last number of your tail.</li>
<li><b>Center</b> — all four points added, reduced. Your comfort-zone number.</li>
<li><b>Tail, first number (near the center)</b> — life task + center, reduced. Geometrically this is the inner point on the bottom ray, the one closest to who you are at rest.</li>
<li><b>Tail, second number (the hinge)</b> — life task + that first number, reduced.</li>
<li><b>Tail, third number (the tip)</b> — the life task itself. Always. If a calculator shows you a tail whose last number is not your life-task number, it is using a different construction — or it is wrong.</li>
</ol>
<p>Worked check, a different birthday: 14 August 1996 → portrait 14, talent 8, resource 7 (1+9+9+6=25 → 7), life task 11 (14+8+7=29 → 11), center 4 (14+8+7+11=40 → 4). Tail: 11+4=<b>15</b>, then 11+15=26 → <b>8</b>, then <b>11</b>. Tail <b>15–8–11</b>. Sixty seconds with a pencil reproduces any result on this page.</p>
<h3>Why another site gave you a different tail</h3>
<p>If you have run your tail on three sites and collected three answers, you are not bad at dates — the schools genuinely differ, in two specific places. <b>First, the reduction rule:</b> some lineages subtract 22 from totals above 22 instead of adding digits, so 28 becomes 6 there and 10 here, and every number downstream shifts. We follow Ladini's published digit-sum construction, the same convention as our <a href="/matrix-of-destiny-calculator/">full matrix calculator</a>, so your tail here will match your chart there exactly. <b>Second, the reading direction:</b> some sites print the tail tip-first (life task first), so our 15–20–5 appears as 5–20–15. Same three numbers, reversed label. When comparing sites, compare the set and check which end is the life task before concluding anyone made an error.</p></section>

<section class="card"><h2>Reading the three positions: doorway, hinge, root</h2>
<p>A tail is not three separate fortunes; it is one loop described at three depths. Read it in order, from the center outward.</p>
<p><b>The first number is the doorway</b> — how the pattern announces itself in daily life. Because it sits nearest the center, it is the version of the loop you meet when you are otherwise comfortable: the craving, the suspicion, the sudden urge to fix or flee. It is also your best early-warning signal, because it shows up before the damage does. If your first number is 18 (The Moon), the doorway is anxiety and imagination running ahead of facts. If it is 6 (The Lovers), the doorway is a choice you keep not making. Learn your doorway's tell and you gain the one thing the loop depends on you not having: a pause.</p>
<p><b>The second number is the hinge</b> — the move that keeps the loop closed. This is the most useful number of the three, because it explains the sentence everyone with a strong tail eventually says: "I knew exactly what was happening and I did it anyway." Knowledge lives at the doorway; the hinge is where behavior actually turns. A hinge of 8 (Justice) keeps score and calls it fairness, so the loop restarts as a grievance. A hinge of 12 (The Hanged Man) waits to be rescued, so the loop restarts as helplessness. You do not break a loop by understanding the doorway harder; you break it by practicing a different hinge move, small and repeatable.</p>
<p><b>The third number is the root</b> — your life task, the theme underneath the pattern. It changes slowest and it is not meant to be "solved"; it is closer to a curriculum than a problem. A root of 11 (Strength) under a 15 doorway reads as appetite over suppressed force: the wanting is loud partly because the anger underneath it was never allowed a voice. Work at the root is long-horizon work — therapy, craft, honest relationships — and anyone promising to finish it in a weekend webinar is selling the fear again.</p>
<p>Put together, a tail reading should sound like a sentence, not a list: <i>"When X starts (doorway), I tend to do Y (hinge), because underneath sits Z (root) — so this week I will practice Y′ instead."</i> If your reading cannot be phrased that way, it is decoration.</p></section>

<section class="card"><h2>Three tails people actually search for, read calmly</h2>
<p><b>18–6–6, the famous one.</b> Russian-language literature calls this the "love magic" tail, which has frightened a lot of people born, for example, on 22 December 2006 (portrait 22, talent 12, resource 8, life task 6, center 12 — check: 6+12=18, 6+18=24 → 6, tip 6). Read without the folklore: a Moon doorway (fantasy and anxiety about being loved), a Lovers hinge (choices made to be chosen, or not made at all), over a Lovers root (the life task itself is learning to choose with the whole heart). That is not a curse; it is a precise description of someone whose relationships run on imagination until they practice choosing plainly and early. The "magic" framing adds nothing except a reason to pay someone.</p>
<p><b>15–8–11, appetite and the ledger.</b> From our 14 August 1996 example above: Devil doorway, Justice hinge, Strength root. The loop: want intensely, judge the wanting with a scorekeeper's fairness, swallow the anger about being judged, want harder. It tends to run wherever desire meets rules — money, food, ambition, a particular kind of partner. The practice that fits the hinge is almost embarrassingly concrete: budget the wanting. A line in the budget literally named "wanting," funded first, starves the Justice hinge of its favorite evidence.</p>
<p><b>15–20–5, desire and the call.</b> Our headline example, 17 May 1990: Devil doorway, Judgement hinge, Hierophant root. Wanting that keeps turning into a life-direction question — <i>is this what I am for?</i> — over a root theme of teaching and shared values. Run well, this is the tail of someone who converts appetite into vocation; run on autopilot, it is serial reinvention, a new calling every time desire gets loud. The hinge practice is a waiting rule: no life-direction decisions in the first 72 hours of a craving.</p>
<p>Your tail will differ, and that is fine. What transfers is the method: doorway, hinge, root, one small practice aimed at the hinge.</p></section>

<section class="card"><h2>A one-week practice that respects the numbers</h2>
<ol>
<li><b>Name the loop in one sentence</b> using the doorway–hinge–root frame above. Write it where you will see it. Vague dread becomes a specific, observable sequence.</li>
<li><b>Catch the doorway once a day.</b> You are not trying to stop it yet — just to notice it while it is happening and log what set it off. Most people find the trigger list embarrassingly short: a person, a time of day, a state like tired or hungry.</li>
<li><b>Practice one hinge alternative.</b> Score-keeping hinge (8): say the need out loud instead of tallying. Rescue-waiting hinge (12): take the smallest available action within the hour. Choice-avoiding hinge (6): decide the small version today. Keep it tiny enough to do on a bad day.</li>
<li><b>Review on day seven.</b> Did the loop run fewer times, or end sooner? Either counts. The tail does not change — it is arithmetic on your birth date — but your position inside the loop does, and that was always the only variable on offer.</li>
</ol>
<p>For the full picture, generate your complete chart in the <a href="/matrix-of-destiny-calculator/">Matrix of Destiny calculator</a> and read center, heart and money before returning to the tail — context makes the bottom ray far less dramatic. The <a href="/destiny-matrix-reading/">step-by-step reading guide</a> walks that order on a real chart, <a href="/matrix-of-destiny-chart/">the chart anatomy page</a> labels every ray, and <a href="/matrix-destiny-compatibility/">compatibility</a> shows how two tails interact when both partners bring one to the same argument. If birth-date systems generally work for you, your free <a href="/">Human Design chart</a> reads the same birthday through type, strategy and authority — a useful second opinion that owes nothing to arcana.</p></section>
{FUNNEL}""",
      [("What is a karmic tail in the Matrix of Destiny?",
        "The three numbers on the bottom ray of the chart, read from near the center to the tip. They describe a recurring life pattern — a doorway where the loop starts, a hinge that keeps it closed, and a root theme underneath. The last number is always your life-task number."),
       ("How is the karmic tail calculated?",
        "Portrait (birth day), talent (birth month) and resource (birth-year digits) give the life task; adding the center gives the first tail number, adding the life task again gives the hinge, and the tip is the life task itself. Totals above 22 are reduced by adding digits, following Ladini's published method."),
       ("Why did another calculator give me a different tail?",
        "Two school differences: some subtract 22 instead of adding digits when reducing, and some print the tail tip-first, reversing the order. Compare the set of three numbers and check which end equals your life-task number before assuming an error."),
       ("Is a karmic tail with The Devil or The Tower bad?",
        "No. The tail uses the same 22 arcana as the rest of the chart, so 'dark' cards appear by ordinary arithmetic. A 15 (The Devil) points at desire as the doorway of your pattern — fuel that can run a career as easily as a compulsion. The number names the energy, not the outcome."),
       ("Can a karmic tail be cleared or removed?",
        "There is nothing to remove: the tail is arithmetic on your birth date and never changes. What changes is your behavior inside the pattern, especially at the hinge. Anyone charging to 'clear' your tail is selling fear, not a service this tradition requires."),
       ("Do I need my birth time?",
        "No. Only the calendar date — day, month and year — is used, and the calculation happens in your browser; nothing is uploaded.")])

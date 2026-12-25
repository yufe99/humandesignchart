const CENTER_NAMES={head:'Head',ajna:'Ajna',throat:'Throat',g:'G',heart:'Heart','solar-plexus':'Solar Plexus',sacral:'Sacral',spleen:'Spleen',root:'Root'};
const TYPE_SLUG={'Generator':'generator','Manifesting Generator':'manifesting-generator','Manifestor':'manifestor','Projector':'projector','Reflector':'reflector'};
const AUTH_SLUG={'Emotional':'emotional','Sacral':'sacral','Splenic':'splenic','Ego Manifested':'ego','Ego Projected':'ego','Self-Projected':'self-projected','Mental / Environment':'mental','Lunar':'lunar'};
function parseDT(date,time,tz){const[y,m,d]=date.split('-').map(Number);const[hh,mm]=(time||'12:00').split(':').map(Number);
 return computeChart(y,m,d,hh,mm,parseFloat(tz));}
function chartHTML(c){
 const rows=BODIES.map(b=>`<tr><td>${b}</td><td><a href="/gates/${c.pers[b].gate}/">${c.pers[b].gate}.${c.pers[b].line}</a></td><td><a href="/gates/${c.des[b].gate}/">${c.des[b].gate}.${c.des[b].line}</a></td></tr>`).join('');
 const centers=Object.keys(CENTER_NAMES).map(k=>`<span>${CENTER_NAMES[k]}: <b>${c.defined.includes(k)?'Defined':'Open'}</b></span>`).join(' · ');
 const chans=c.channels.length?c.channels.map(([a,b])=>`<a href="/channels/${a}-${b}/">${a}–${b}</a>`).join(', '):'None';
 return `<div class="result-head"><h2>Your chart: <b>${c.type}</b> ${c.profile}</h2>
 <p>Strategy: <b>${c.strategy}</b> · Authority: <b>${c.authority}</b> · Definition: <b>${c.definition}</b></p>
 <p><a style="color:#f5c542" href="/types/${TYPE_SLUG[c.type]}/">Read about ${c.type}s</a> ·
 <a style="color:#f5c542" href="/profiles/${c.profile.replace('/','-')}/">Profile ${c.profile}</a> ·
 <a style="color:#f5c542" href="/authorities/${AUTH_SLUG[c.authority]}/">${c.authority} authority</a></p></div>
 <div class="card"><h3>Centers</h3><p>${centers}</p><h3>Defined channels</h3><p>${chans}</p>
 <h3>Activations (personality / design)</h3><table><tr><th>Body</th><th>Personality</th><th>Design</th></tr>${rows}</table>
 <p class="fine">Calculated in your browser. Near a boundary, birth time and timezone offset matter — see <a href="/about/">method</a>.</p></div>
 ${funnelHTML(c)}`;}
const TYPE_HOOK={'Generator':'As a Generator, your sacral response runs your relationships too — see who you respond to, and who drains the engine.',
'Manifesting Generator':'As a Manifesting Generator, speed is your gift and your friction point — see how your pace lands on the people closest to you.',
'Manifestor':'As a Manifestor, your impact is felt before you speak — see how your aura lands on partner, child or co-founder.',
'Projector':'As a Projector, you see others clearly and need recognition to thrive — see who actually sees you back.',
'Reflector':'As a Reflector, you mirror whoever you are with — who you spend time with is your most important decision.'};
function funnelHTML(c){return `<section class="next-steps"><h2>Your next steps, ${c.type}</h2>
 <p class="lede">${TYPE_HOOK[c.type]||''}</p>
 <div class="rel-grid">
 <a class="rel-card" href="/couple/"><span class="rel-tag">Romantic Resonance</span><b>Couple report</b><span>Add your partner's birth data — free preview of your electromagnetic and compromise channels.</span><em>Free preview · Full report $9.90</em></a>
 <a class="rel-card" href="/parent-child/"><span class="rel-tag">Parent–Child Connection</span><b>Parent &amp; child report</b><span>Understand your child (or your parent) by design — guidance, discipline and emotional needs.</span><em>Free preview · Full report $9.90</em></a>
 <a class="rel-card" href="/business-partner/"><span class="rel-tag">Business Synergy</span><b>Business partner report</b><span>Role fit, decision rights and money themes between you and a partner or co-founder.</span><em>Free preview · Full report $9.90</em></a>
 </div>
 <div class="funnel-note"><b>Want the full interpretation of your own chart?</b> Your written personal report — work, relationships, decisions, built on your ${c.type} strategy and ${c.authority} authority — is $9.90 as a single report, or unlimited with Pro Monthly ($6.99/mo) and Pro Yearly ($49/yr, best value). <a href="/pricing/">See plans &amp; pricing</a></div>
 <p>Free ways to go deeper first: <a href="/chart-reading/">how to read your chart</a> · <a href="/compatibility/">compatibility calculator</a> · <a href="/transits/">today's transit</a> · <a href="/library/">the library</a></p>
 </section>`;}
document.addEventListener('DOMContentLoaded',()=>{
 const f=document.getElementById('chart-form');
 if(f)f.addEventListener('submit',e=>{e.preventDefault();
  const no=document.getElementById('notime')&&document.getElementById('notime').checked;
  const c=parseDT(document.getElementById('bdate').value,no?'12:00':document.getElementById('btime').value,document.getElementById('btz').value);
  document.getElementById('result').innerHTML=chartHTML(c);
  document.getElementById('result').scrollIntoView({behavior:'smooth'});});
 const cf=document.getElementById('compat-form');
 if(cf)cf.addEventListener('submit',e=>{e.preventDefault();
  const A=parseDT(document.getElementById('adate').value,document.getElementById('atime').value,document.getElementById('atz').value);
  const B=parseDT(document.getElementById('bdate2').value,document.getElementById('btime2').value,document.getElementById('btz2').value);
  const em=CHANNELS.filter(([a,b])=>(A.gates.includes(a)&&!A.gates.includes(b)&&B.gates.includes(b)&&!B.gates.includes(a))||(A.gates.includes(b)&&!A.gates.includes(a)&&B.gates.includes(a)&&!B.gates.includes(b)));
  const shared=A.gates.filter(g=>B.gates.includes(g));
  document.getElementById('compat-result').innerHTML=
   `<div class="card"><h2>${A.type} ${A.profile} + ${B.type} ${B.profile}</h2>
   <p><b>Electromagnetic channels</b> (completed together): ${em.length?em.map(([a,b])=>`<a href="/channels/${a}-${b}/">${a}–${b}</a>`).join(', '):'none'}</p>
   <p><b>Shared gates:</b> ${shared.length?shared.join(', '):'none'}</p>
   <p><b>A defined centers:</b> ${A.defined.map(k=>CENTER_NAMES[k]).join(', ')||'none'}<br>
   <b>B defined centers:</b> ${B.defined.map(k=>CENTER_NAMES[k]).join(', ')||'none'}</p>
   <p>Read each type first: <a href="/types/${TYPE_SLUG[A.type]}/">${A.type}</a> · <a href="/types/${TYPE_SLUG[B.type]}/">${B.type}</a></p></div>`;});
 const t=document.getElementById('transit');
 if(t){const now=new Date();const d=dayNumber(now.getUTCFullYear(),now.getUTCMonth()+1,now.getUTCDate(),now.getUTCHours());
  const sun=gateLine(planetLon('sun',d)),moon=gateLine(planetLon('moon',d));
  t.innerHTML=`<h2>Today: Sun in <a href="/gates/${sun.gate}/">Gate ${sun.gate}.${sun.line}</a>, Moon in <a href="/gates/${moon.gate}/">Gate ${moon.gate}.${moon.line}</a></h2>
  <p>The Sun's gate themes the next few days for everyone. Compare it with your own chart.</p>`;}
});

// --- Relationship preview + result funnel (2026-12-25) ---
function connectionThemes(A,B){
 const has=(c,g)=>c.gates.includes(g);
 const em=[],comp=[],dom=[],shared=[];
 CHANNELS.forEach(([a,b])=>{
  const aFull=has(A,a)&&has(A,b), bFull=has(B,a)&&has(B,b);
  const aOne=has(A,a)!==has(A,b), bOne=has(B,a)!==has(B,b);
  if(aFull&&bFull)shared.push([a,b]);
  else if(aOne&&bOne&&((has(A,a)&&has(B,b))||(has(A,b)&&has(B,a))))em.push([a,b]);
  else if((aFull&&bOne)||(bFull&&aOne))comp.push([a,b]);
  else if((aFull&&!has(B,a)&&!has(B,b))||(bFull&&!has(A,a)&&!has(A,b)))dom.push([a,b]);});
 return{em,comp,dom,shared};}
function chanLinks(list){return list.length?list.map(([a,b])=>`<a href="/channels/${a}-${b}/">${a}–${b}</a>`).join(', '):'none in this pairing';}
document.addEventListener('DOMContentLoaded',()=>{
 document.querySelectorAll('.rel-form').forEach(f=>f.addEventListener('submit',e=>{
  e.preventDefault();
  const A=parseDT(f.querySelector('#radate').value,f.querySelector('#ratime').value,f.querySelector('#ratz').value);
  const B=parseDT(f.querySelector('#rbdate').value,f.querySelector('#rbtime').value,f.querySelector('#rbtz').value);
  const t=connectionThemes(A,B);
  const together=[...new Set([...A.defined,...B.defined])];
  const out=f.parentElement.parentElement.querySelector('.rel-result')||document.querySelector('.rel-result');
  out.innerHTML=`<div class="card"><h2>Free preview: ${f.dataset.a} (${A.type} ${A.profile}) + ${f.dataset.b} (${B.type} ${B.profile})</h2>
  <p><b>Electromagnetic channels</b> — completed only together, attraction + friction: ${chanLinks(t.em)}</p>
  <p><b>Compromise channels</b> — one defines what the other only touches; bending required: ${chanLinks(t.comp)}</p>
  <p><b>Dominance themes</b> — one consistently defines what the other lacks: ${chanLinks(t.dom)}</p>
  <p><b>Companionship (shared) channels</b> — same wiring, easy understanding: ${chanLinks(t.shared)}</p>
  <p><b>Centers switched on together:</b> ${together.map(k=>CENTER_NAMES[k]).join(', ')||'none'} (${together.length} of 9)</p>
  <div class="funnel-note">This preview is the skeleton. The <b>full report ($9.90)</b> interprets every theme above for your relationship — what to do, what to stop doing, and how to decide together. <a href="/pricing/">See report &amp; plan options</a> — unlimited with Pro ($6.99/mo or $49/yr).</div></div>`;
  const kind=location.pathname.replace(/\//g,'');
  if(window.__hdUnlocked&&window.__hdUnlocked[kind]){
    const slot=document.createElement('div');slot.innerHTML='<div class="card"><p>Generating your full report…</p></div>';out.appendChild(slot);
    const slim=c=>({type:c.type,profile:c.profile,authority:c.authority,strategy:c.strategy,definition:c.definition,defined:c.defined,channels:c.channels});
    fetch('/api/report/generate',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({kind:kind,a:slim(A),b:slim(B),themes:t})})
    .then(r=>r.json()).then(d=>{
      if(d.report){slot.innerHTML='<div class="card full-report"><h2>Your full report</h2>'+d.report.split(/\n{2,}/).map(p=>p.startsWith('## ')?'<h3>'+p.slice(3)+'</h3>':'<p>'+p.replace(/</g,'&lt;')+'</p>').join('')+'</div>';}
      else slot.innerHTML=fullReportHTML(A,B,t,f.dataset.a,f.dataset.b);
    }).catch(()=>{slot.innerHTML=fullReportHTML(A,B,t,f.dataset.a,f.dataset.b);});
  }
  out.scrollIntoView({behavior:'smooth'});}));
});

// --- Full report (unlocked accounts): interpretation from preview data ---
function fullReportHTML(A,B,t,aLabel,bLabel){
 const list=(arr,empty)=>arr.length?arr.map(([a,b])=>`<li><b>Channel ${a}–${b}</b> — completed between you; read the <a href="/channels/${a}-${b}/">channel guide</a> and notice where this theme switches on when you are together, and off when apart.</li>`).join(''):`<li>${empty}</li>`;
 return `<div class="card full-report"><h2>Full report: ${aLabel} (${A.type} ${A.profile}, ${A.authority} authority) + ${bLabel} (${B.type} ${B.profile}, ${B.authority} authority)</h2>
 <h3>1. Two operating systems</h3><p>${aLabel} engages by strategy: <b>${A.strategy}</b>, deciding via <b>${A.authority}</b> authority. ${bLabel}: <b>${B.strategy}</b>, <b>${B.authority}</b> authority. Most friction is one person forcing the other's process — agree explicitly whose authority decides which kind of question, and never decide for the other in the moment.</p>
 <h3>2. Electromagnetic channels (attraction + friction)</h3><ul>${list(t.em,'No electromagnetic channels: attraction here is companionship-based rather than circuit-completing — steadier, less addictive.')}</ul>
 <h3>3. Compromise channels (where bending is required)</h3><ul>${list(t.comp,'No compromise channels: neither has to bend around a half-defined circuit.')}</ul><p>Where compromise exists, name it out loud: the person holding one gate will feel pulled to complete it the other's way. Scheduled alone-time resets this.</p>
 <h3>4. Dominance themes (conditioning)</h3><ul>${list(t.dom,'No dominance themes: neither consistently defines what the other lacks.')}</ul><p>Dominance is not control — it is consistent energy the other amplifies. The undefined side should check: is this feeling mine, or borrowed?</p>
 <h3>5. Companionship (shared wiring)</h3><ul>${list(t.shared,'No shared channels: you understand each other by translation, not by sameness — ask, do not assume.')}</ul>
 <h3>6. Do / don't sheet</h3><ul><li>Do: let ${aLabel} follow ${A.strategy.toLowerCase()} and ${bLabel} follow ${B.strategy.toLowerCase()} — even when it looks inefficient.</li><li>Do: sleep and recharge according to each type; open centers need time away from the other's defined energy.</li><li>Don't: make big joint decisions when either authority has not had its process (especially emotional clarity over time).</li><li>Don't: treat conditioning as character flaws — check the centers first.</li></ul>
 <p class="fine">Generated from your two charts on this page. Human Design is a self-reflection framework, not medical, psychological or financial advice.</p></div>`;}
document.addEventListener('hd-unlocked',e=>{
 const kind=e.detail.kind;
 const form=document.querySelector('.rel-form'); if(!form)return;
 const note=document.createElement('p'); note.className='fine';
 note.textContent='Your full report is unlocked: submit the form above and the complete interpretation appears under the preview.';
 form.parentElement.appendChild(note);});

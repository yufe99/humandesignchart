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
 <div class="funnel-note"><b>Want the full interpretation of your own chart?</b> Your written personal report — work, relationships, decisions, built on your ${c.type} strategy and ${c.authority} authority — is part of Monthly ($6.99/mo) and Yearly ($49/yr, best value, relationship reports included). <a href="/pricing/">See plans &amp; pricing</a></div>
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
  <div class="funnel-note">This preview is the skeleton. The <b>full report ($9.90)</b> interprets every theme above for your relationship — what to do, what to stop doing, and how to decide together. <a href="/pricing/">See report &amp; plan options</a> — included in Yearly.</div></div>`;
  out.scrollIntoView({behavior:'smooth'});}));
});

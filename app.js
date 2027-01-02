const CENTER_NAMES={head:'Head',ajna:'Ajna',throat:'Throat',g:'G',heart:'Heart','solar-plexus':'Solar Plexus',sacral:'Sacral',spleen:'Spleen',root:'Root'};
const TYPE_SLUG={'Generator':'generator','Manifesting Generator':'manifesting-generator','Manifestor':'manifestor','Projector':'projector','Reflector':'reflector'};
const SHIPSITE_ANALYTICS_TAGS={plausible:{src:'https://plausible.shipsolo.io/js/script.js',domain:'humandesignchart.online'}};
const SHIPSITE_SERVER_ONLY_EVENTS=new Set(['checkout_started','checkout_completed','checkout_error','checkout_expired','payment_failed','purchase','refund','paid_task']);
function shipsiteIsProduction(){return location.hostname==='humandesignchart.online';}
function shipsiteAnalyticsAllowed(){try{const cfg=window.__SHIPSITE_CONFIG__||window.SHIPSITE_CONFIG__;const mode=cfg&&cfg.runtimePrivacy&&cfg.runtimePrivacy.analytics;if(mode==='none')return false;const d=document.documentElement;if(d&&(d.getAttribute('data-privacy-analytics')==='none'||(d.dataset&&d.dataset.privacyAnalytics==='none')))return false;if(typeof window.SHIPSITE_PRIVACY_ANALYTICS==='string'&&window.SHIPSITE_PRIVACY_ANALYTICS==='none')return false;}catch(e){}return true;}
function shipsiteTrustedBuildVersion(){const c=[];try{if(typeof window!=='undefined'){c.push(window.__SHIPSITE_EVENT_VERSION__,window.SHIPSITE_EVENT_VERSION);}}catch(e){}try{['shipsite-event-version','shipsite-build-version','shipsite-version'].forEach(n=>{const m=document.querySelector('meta[name="'+n+'"]');if(m)c.push(m.getAttribute('content'));});}catch(e){}try{const d=document.documentElement;if(d){c.push(d.getAttribute('data-shipsite-event-version'),d.getAttribute('data-shipsite-build-version'),d.getAttribute('data-shipsite-version'));}}catch(e){}for(const v of c){if(typeof v==='string'){const t=v.trim();if(/^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$/.test(t))return t;}}return null;}
function shipsiteTrustedCommitSha(){const c=[];try{if(typeof window!=='undefined'){c.push(window.__SHIPSITE_DEPLOY_COMMIT__,window.SHIPSITE_DEPLOY_COMMIT);}}catch(e){}try{const m=document.querySelector('meta[name="shipsite-deploy-commit"]');if(m)c.push(m.getAttribute('content'));}catch(e){}try{const d=document.documentElement;if(d)c.push(d.getAttribute('data-shipsite-deploy-commit'));}catch(e){}for(const v of c){if(typeof v==='string'){const t=v.trim().toLowerCase();if(/^[0-9a-f]{40}$/.test(t))return t;}}return null;}
function shipsiteHasScript(src){return Array.from(document.scripts).some(s=>s.src===src||s.getAttribute('data-shipsite-src')===src);}
function shipsiteLoadScript(src,attrs){if(!src||shipsiteHasScript(src))return;const s=document.createElement('script');s.src=src;s.async=true;Object.entries(attrs||{}).forEach(([k,v])=>s.setAttribute(k,v));document.head.appendChild(s);}
function shipsiteAnalyticsBootstrap(){if(!shipsiteIsProduction()||!shipsiteAnalyticsAllowed())return;const tags=SHIPSITE_ANALYTICS_TAGS||{};const gtm=tags.gtm;if(gtm)shipsiteLoadScript('https://www.googletagmanager.com/gtm.js?id='+encodeURIComponent(gtm),{'data-shipsite-src':'https://www.googletagmanager.com/gtm.js?id='+encodeURIComponent(gtm)});const cf=tags.cloudflare;if(cf)shipsiteLoadScript('https://static.cloudflareinsights.com/beacon.min.js',{'data-shipsite-src':'https://static.cloudflareinsights.com/beacon.min.js','data-cf-beacon':JSON.stringify({token:cf})});const p=tags.plausible;if(p&&p.src)shipsiteLoadScript(p.src,{'data-domain':p.domain,'data-shipsite-src':p.src});}
function shipsiteTrack(name,props){if(!shipsiteAnalyticsAllowed())return;if(!name||SHIPSITE_SERVER_ONLY_EVENTS.has(name)||!/^[a-z][a-z0-9_]{1,39}$/.test(name))return;const safeProps={};Object.entries(props||{}).forEach(([k,v])=>{if(!/^site_(version_id|commit_sha)$/.test(k))safeProps[k]=v;});const marker={};const version=shipsiteTrustedBuildVersion();if(version)marker.site_version_id=version;else{const commit=shipsiteTrustedCommitSha();if(commit)marker.site_commit_sha=commit;}const event={name,path:location.pathname,props:{...safeProps,...marker}};try{(window.__shipsiteEvents=window.__shipsiteEvents||[]).push({name,path:location.pathname,at:new Date().toISOString()});}catch(e){}if(typeof window.gtag==='function')window.gtag('event',name,safeProps);if(typeof window.plausible==='function')window.plausible(name,{props:safeProps});if(typeof window.clarity==='function'){window.clarity('event',name);window.clarity('set','funnel_step',name);}try{fetch('/api/_site/events',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(event),keepalive:true}).catch(()=>{});}catch(e){}}
document.addEventListener('DOMContentLoaded',()=>{shipsiteAnalyticsBootstrap();const nav=performance&&performance.getEntriesByType?performance.getEntriesByType('navigation')[0]:null;const navType=nav&&nav.type;const ref=document.referrer||'';let refHost='',sameHost=false;if(ref){try{const u=new URL(ref);if(u.hostname===location.hostname)sameHost=true;else if(u.hostname)refHost=u.hostname;}catch(e){}}const entrance=!sameHost&&navType!=='reload';const pv={};if(entrance){pv.entrance=true;if(refHost)pv.referrer=refHost;try{const q=new URLSearchParams(location.search);const utm=q.get('utm_source');if(utm)pv.utm_source=utm.slice(0,80);}catch(e){}}shipsiteTrack('page_view',pv);});
const AUTH_SLUG={'Emotional':'emotional','Sacral':'sacral','Splenic':'splenic','Ego Manifested':'ego','Ego Projected':'ego','Self-Projected':'self-projected','Mental / Environment':'mental','Lunar':'lunar'};
function parseDT(date,time,tz){const[y,m,d]=date.split('-').map(Number);const[hh,mm]=(time||'12:00').split(':').map(Number);
 return computeChart(y,m,d,hh,mm,parseFloat(tz));}
function chartHTML(c){
 const rows=BODIES.map(b=>`<tr><td>${b}</td><td><a href="/gates/${c.pers[b].gate}/">${c.pers[b].gate}.${c.pers[b].line}</a></td><td><a href="/gates/${c.des[b].gate}/">${c.des[b].gate}.${c.des[b].line}</a></td></tr>`).join('');
 const centers=Object.keys(CENTER_NAMES).map(k=>`<span>${CENTER_NAMES[k]}: <b>${c.defined.includes(k)?'Defined':'Open'}</b></span>`).join(' · ');
 const chans=c.channels.length?c.channels.map(([a,b])=>`<a href="/channels/${a}-${b}/">${a}–${b}</a>`).join(', '):'None';
 return `<div class="result-head"><h2>Your chart: <b>${c.type}</b> ${c.profile}</h2>
 <p>Strategy: <b>${c.strategy}</b> · Authority: <b>${c.authority}</b> · Definition: <b>${c.definition}</b></p>
 <p><a style="color:#e8c98a" href="/types/${TYPE_SLUG[c.type]}/">Read about ${c.type}s</a> ·
 <a style="color:#e8c98a" href="/profiles/${c.profile.replace('/','-')}/">Profile ${c.profile}</a> ·
 <a style="color:#e8c98a" href="/authorities/${AUTH_SLUG[c.authority]}/">${c.authority} authority</a></p></div>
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
 <div class="card"><h3>Inside the full report ($9.90)</h3><ol><li>Your ${c.type} operating system — strategy in daily life</li><li>${c.authority} authority — how to make decisions you trust</li><li>Profile ${c.profile} — your life theme and role</li><li>Defined vs open centers — where you are consistent, where you absorb others</li><li>Work, money and relationships by design</li><li>Do / don't sheet for the next 90 days</li></ol><p class="fine">The free chart above is complete — the report adds interpretation, not missing data.</p></div>
 <div class="card"><h3>Save your chart</h3><p>Copy your chart link, or leave an email and we will keep it saved for you.</p>
 <p><button type="button" class="cta" id="copy-chart-link">Copy chart link</button></p>
 <form id="save-chart-form"><label>Email <input type="email" id="save-email" required placeholder="you@example.com"></label>
 <label class="check"><input type="checkbox" id="save-optin"> Email me my chart link and occasional Human Design notes</label>
 <button type="submit" class="cta">Save my chart</button><p class="fine" id="save-msg"></p></form></div>
 <div class="card"><h3>Share your chart</h3><p>Make a share card with your type, profile, strategy and authority — no birth data on it.</p>
 <p><button type="button" class="cta" id="share-card-btn">Download share card (PNG)</button>
 <button type="button" class="cta" id="share-copy-btn">Copy share text</button>
 <button type="button" class="cta" id="share-native-btn">Share…</button></p>
 <div id="share-out" aria-live="polite"></div></div>
 <p>Free ways to go deeper first: <a href="/chart-reading/">how to read your chart</a> · <a href="/compatibility/">compatibility calculator</a> · <a href="/transits/">today's transit</a> · <a href="/library/">the library</a></p>
 </section>`;}
document.addEventListener('DOMContentLoaded',()=>{
 const f=document.getElementById('chart-form');
 if(f&&!f.dataset.lang)f.addEventListener('submit',e=>{e.preventDefault();
  const no=document.getElementById('notime')&&document.getElementById('notime').checked;
  const c=parseDT(document.getElementById('bdate').value,no?'12:00':document.getElementById('btime').value,document.getElementById('btz').value);
  window.__lastChart=c;document.getElementById('result').innerHTML=chartHTML(c);wireSaveChart();
  document.getElementById('result').scrollIntoView({behavior:'smooth'});});
 const cf=document.getElementById('compat-form');
 if(cf&&!cf.dataset.lang)cf.addEventListener('submit',e=>{e.preventDefault();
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
// --- i18n result rendering (2026-12-29) ---
const HD_I18N={
es:{centerNames:{head:'Cabeza',ajna:'Ajna',throat:'Garganta',g:'G',heart:'Corazón','solar-plexus':'Plexo Solar',sacral:'Sacral',spleen:'Bazo',root:'Raíz'},
types:{'Generator':'Generador','Manifesting Generator':'Generador Manifestante','Manifestor':'Manifestador','Projector':'Proyector','Reflector':'Reflector'},
strategies:{'Wait to respond':'Esperar para responder','Wait to respond, then inform':'Esperar para responder y luego informar','Inform before acting':'Informar antes de actuar','Wait for the invitation':'Esperar la invitación','Wait a lunar cycle':'Esperar un ciclo lunar'},
authorities:{'Emotional':'Emocional','Sacral':'Sacral','Splenic':'Esplénica','Ego Manifested':'Ego manifestada','Ego Projected':'Ego proyectada','Self-Projected':'Autoproyectada','Mental / Environment':'Mental / entorno','Lunar':'Lunar'},
yourChart:'Tu carta',strategy:'Estrategia',authority:'Autoridad interior',definition:'Definición',centers:'Centros',defined:'Definido',open:'Abierto',channels:'Canales definidos',none:'Ninguno',activations:'Activaciones (personalidad / diseño)',body:'Cuerpo',personality:'Personalidad',design:'Diseño',calcNote:'Calculado en tu navegador. Cerca de un límite, la hora y la zona horaria importan.',nextSteps:'Tus próximos pasos',compat:'Compatibilidad',pricing:'Ver planes y precios',fullReport:'¿Quieres la interpretación completa de tu carta? Tu informe personal escrito cuesta $9.90 como informe único, o ilimitado con Pro Mensual ($6.99/mes) y Pro Anual ($49/año, mejor valor).',em:'Canales electromagnéticos',emNote:'completados solo juntos: atracción + fricción',sharedGates:'Puertas compartidas',definedCenters:'centros definidos',invalid:'Ingresa una fecha de nacimiento válida.'},
pt:{centerNames:{head:'Cabeça',ajna:'Ajna',throat:'Garganta',g:'G',heart:'Coração','solar-plexus':'Plexo Solar',sacral:'Sacral',spleen:'Baço',root:'Raiz'},
types:{'Generator':'Gerador','Manifesting Generator':'Gerador Manifestante','Manifestor':'Manifestador','Projector':'Projetor','Reflector':'Refletor'},
strategies:{'Wait to respond':'Esperar para responder','Wait to respond, then inform':'Esperar para responder e depois informar','Inform before acting':'Informar antes de agir','Wait for the invitation':'Esperar o convite','Wait a lunar cycle':'Esperar um ciclo lunar'},
authorities:{'Emotional':'Emocional','Sacral':'Sacral','Splenic':'Esplênica','Ego Manifested':'Ego manifestada','Ego Projected':'Ego projetada','Self-Projected':'Autoprojetada','Mental / Environment':'Mental / ambiente','Lunar':'Lunar'},
yourChart:'Seu mapa',strategy:'Estratégia',authority:'Autoridade interior',definition:'Definição',centers:'Centros',defined:'Definido',open:'Aberto',channels:'Canais definidos',none:'Nenhum',activations:'Ativações (personalidade / desenho)',body:'Corpo',personality:'Personalidade',design:'Desenho',calcNote:'Calculado no seu navegador. Perto de um limite, o horário e o fuso importam.',nextSteps:'Seus próximos passos',compat:'Compatibilidade',pricing:'Ver planos e preços',fullReport:'Quer a interpretação completa do seu mapa? Seu relatório pessoal escrito custa $9.90 como relatório único, ou ilimitado com Pro Mensal ($6.99/mês) e Pro Anual ($49/ano, melhor valor).',em:'Canais eletromagnéticos',emNote:'completados só juntos: atração + fricção',sharedGates:'Portões compartilhados',definedCenters:'centros definidos',invalid:'Insira uma data de nascimento válida.'},
de:{centerNames:{head:'Kopf',ajna:'Ajna',throat:'Kehle',g:'G',heart:'Herz','solar-plexus':'Solarplexus',sacral:'Sakral',spleen:'Milz',root:'Wurzel'},
types:{'Generator':'Generator','Manifesting Generator':'Manifestierender Generator','Manifestor':'Manifestor','Projector':'Projektor','Reflector':'Reflektor'},
strategies:{'Wait to respond':'Warten, um zu reagieren','Wait to respond, then inform':'Warten, reagieren, dann informieren','Inform before acting':'Informieren, bevor du handelst','Wait for the invitation':'Auf die Einladung warten','Wait a lunar cycle':'Einen Mondzyklus warten'},
authorities:{'Emotional':'Emotional','Sacral':'Sakral','Splenic':'Milz','Ego Manifested':'Ego manifestiert','Ego Projected':'Ego projiziert','Self-Projected':'Selbstprojiziert','Mental / Environment':'Mental / Umgebung','Lunar':'Lunar'},
yourChart:'Dein Chart',strategy:'Strategie',authority:'Innere Autorität',definition:'Definition',centers:'Zentren',defined:'Definiert',open:'Offen',channels:'Definierte Kanäle',none:'Keine',activations:'Aktivierungen (Persönlichkeit / Design)',body:'Körper',personality:'Persönlichkeit',design:'Design',calcNote:'In deinem Browser berechnet. Nahe einer Grenze zählen Geburtszeit und Zeitzone.',nextSteps:'Deine nächsten Schritte',compat:'Kompatibilität',pricing:'Pläne und Preise ansehen',fullReport:'Willst du die vollständige Deutung deines Charts? Dein persönlicher schriftlicher Bericht kostet $9.90 als Einzelbericht oder unbegrenzt mit Pro Monatlich ($6.99/Monat) und Pro Jährlich ($49/Jahr, bester Wert).',em:'Elektromagnetische Kanäle',emNote:'nur gemeinsam vervollständigt: Anziehung + Reibung',sharedGates:'Gemeinsame Tore',definedCenters:'definierte Zentren',invalid:'Bitte gib ein gültiges Geburtsdatum ein.'},
fr:{centerNames:{head:'Tête',ajna:'Ajna',throat:'Gorge',g:'G',heart:'Cœur','solar-plexus':'Plexus solaire',sacral:'Sacral',spleen:'Rate',root:'Racine'},
types:{'Generator':'Générateur','Manifesting Generator':'Générateur Manifesteur','Manifestor':'Manifesteur','Projector':'Projecteur','Reflector':'Réflecteur'},
strategies:{'Wait to respond':'Attendre pour répondre','Wait to respond, then inform':"Attendre pour répondre, puis informer",'Inform before acting':"Informer avant d'agir",'Wait for the invitation':"Attendre l'invitation",'Wait a lunar cycle':'Attendre un cycle lunaire'},
authorities:{'Emotional':'Émotionnelle','Sacral':'Sacrale','Splenic':'Splénique','Ego Manifested':'Ego manifestée','Ego Projected':'Ego projetée','Self-Projected':'Auto-projetée','Mental / Environment':'Mentale / environnement','Lunar':'Lunaire'},
yourChart:'Ta carte',strategy:'Stratégie',authority:'Autorité intérieure',definition:'Définition',centers:'Centres',defined:'Défini',open:'Ouvert',channels:'Canaux définis',none:'Aucun',activations:'Activations (personnalité / design)',body:'Corps',personality:'Personnalité',design:'Design',calcNote:'Calculé dans ton navigateur. Près d’une limite, l’heure et le fuseau comptent.',nextSteps:'Tes prochaines étapes',compat:'Compatibilité',pricing:'Voir les plans et tarifs',fullReport:'Tu veux l’interprétation complète de ta carte ? Ton rapport personnel écrit coûte $9.90 en rapport unique, ou illimité avec Pro Mensuel ($6.99/mois) et Pro Annuel ($49/an, meilleur rapport).',em:'Canaux électromagnétiques',emNote:'complétés seulement ensemble : attraction + friction',sharedGates:'Portes partagées',definedCenters:'centres définis',invalid:'Saisis une date de naissance valide.'},
it:{centerNames:{head:'Testa',ajna:'Ajna',throat:'Gola',g:'G',heart:'Cuore','solar-plexus':'Plesso Solare',sacral:'Sacrale',spleen:'Milza',root:'Radice'},
types:{'Generator':'Generatore','Manifesting Generator':'Generatore Manifestante','Manifestor':'Manifestatore','Projector':'Proiettore','Reflector':'Riflettore'},
strategies:{'Wait to respond':'Aspettare per rispondere','Wait to respond, then inform':'Aspettare per rispondere, poi informare','Inform before acting':'Informare prima di agire','Wait for the invitation':"Aspettare l'invito",'Wait a lunar cycle':'Aspettare un ciclo lunare'},
authorities:{'Emotional':'Emotiva','Sacral':'Sacrale','Splenic':'Splenica','Ego Manifested':'Ego manifestata','Ego Projected':'Ego proiettata','Self-Projected':'Autoproiettata','Mental / Environment':'Mentale / ambiente','Lunar':'Lunare'},
yourChart:'La tua carta',strategy:'Strategia',authority:'Autorità interiore',definition:'Definizione',centers:'Centri',defined:'Definito',open:'Aperto',channels:'Canali definiti',none:'Nessuno',activations:'Attivazioni (personalità / disegno)',body:'Corpo',personality:'Personalità',design:'Disegno',calcNote:'Calcolato nel browser. Vicino a un confine contano ora e fuso orario.',nextSteps:'I tuoi prossimi passi',compat:'Compatibilità',pricing:'Vedi piani e prezzi',fullReport:'Vuoi l’interpretazione completa della tua carta? Il rapporto personale scritto costa $9.90 come singolo rapporto, o illimitato con Pro Mensile ($6.99/mese) e Pro Annuale ($49/anno, miglior valore).',em:'Canali elettromagnetici',emNote:'completati solo insieme: attrazione + attrito',sharedGates:'Porte condivise',definedCenters:'centri definiti',invalid:'Inserisci una data di nascita valida.'},
nl:{centerNames:{head:'Hoofd',ajna:'Ajna',throat:'Keel',g:'G',heart:'Hart','solar-plexus':'Zonnevlecht',sacral:'Sacraal',spleen:'Milt',root:'Wortel'},
types:{'Generator':'Generator','Manifesting Generator':'Manifesterende Generator','Manifestor':'Manifestor','Projector':'Projector','Reflector':'Reflector'},
strategies:{'Wait to respond':'Wachten om te reageren','Wait to respond, then inform':'Wachten, reageren, dan informeren','Inform before acting':'Informeren voordat je handelt','Wait for the invitation':'Wachten op de uitnodiging','Wait a lunar cycle':'Een maancyclus wachten'},
authorities:{'Emotional':'Emotioneel','Sacral':'Sacraal','Splenic':'Milt','Ego Manifested':'Ego gemanifesteerd','Ego Projected':'Ego geprojecteerd','Self-Projected':'Zelfgeprojecteerd','Mental / Environment':'Mentaal / omgeving','Lunar':'Lunair'},
yourChart:'Jouw chart',strategy:'Strategie',authority:'Innerlijke autoriteit',definition:'Definitie',centers:'Centra',defined:'Gedefinieerd',open:'Open',channels:'Gedefinieerde kanalen',none:'Geen',activations:'Activaties (persoonlijkheid / design)',body:'Lichaam',personality:'Persoonlijkheid',design:'Design',calcNote:'Berekend in je browser. Dicht bij een grens tellen geboortetijd en tijdzone.',nextSteps:'Jouw volgende stappen',compat:'Compatibiliteit',pricing:'Bekijk plannen en prijzen',fullReport:'Wil je de volledige interpretatie van je chart? Je persoonlijke schriftelijke rapport kost $9.90 als los rapport, of onbeperkt met Pro Maandelijks ($6.99/maand) en Pro Jaarlijks ($49/jaar, beste waarde).',em:'Elektromagnetische kanalen',emNote:'alleen samen voltooid: aantrekking + wrijving',sharedGates:'Gedeelde poorten',definedCenters:'gedefinieerde centra',invalid:'Voer een geldige geboortedatum in.'},
pl:{centerNames:{head:'Głowa',ajna:'Ajna',throat:'Gardło',g:'G',heart:'Serce','solar-plexus':'Splot Słoneczny',sacral:'Sakralne',spleen:'Śledziona',root:'Korzeń'},
types:{'Generator':'Generator','Manifesting Generator':'Generator Manifestujący','Manifestor':'Manifestor','Projector':'Projektor','Reflector':'Reflektor'},
strategies:{'Wait to respond':'Czekać, by odpowiedzieć','Wait to respond, then inform':'Czekać, odpowiedzieć, potem informować','Inform before acting':'Informować przed działaniem','Wait for the invitation':'Czekać na zaproszenie','Wait a lunar cycle':'Czekać cykl księżycowy'},
authorities:{'Emotional':'Emocjonalny','Sacral':'Sakralny','Splenic':'Śledzionowy','Ego Manifested':'Ego manifestowane','Ego Projected':'Ego projektowane','Self-Projected':'Samoprojektowane','Mental / Environment':'Mentalny / otoczenie','Lunar':'Księżycowy'},
yourChart:'Twój wykres',strategy:'Strategia',authority:'Wewnętrzny autorytet',definition:'Definicja',centers:'Centra',defined:'Zdefiniowane',open:'Otwarte',channels:'Zdefiniowane kanały',none:'Brak',activations:'Aktywacje (osobowość / design)',body:'Ciało',personality:'Osobowość',design:'Design',calcNote:'Obliczone w przeglądarce. Blisko granicy liczą się godzina i strefa czasowa.',nextSteps:'Twoje kolejne kroki',compat:'Kompatybilność',pricing:'Zobacz plany i ceny',fullReport:'Chcesz pełną interpretację swojego wykresu? Osobisty raport pisemny kosztuje $9.90 jako pojedynczy raport albo bez limitu z Pro Miesięcznym ($6.99/mies.) i Pro Rocznym ($49/rok, najlepsza wartość).',em:'Kanały elektromagnetyczne',emNote:'uzupełniane tylko razem: przyciąganie + tarcie',sharedGates:'Wspólne bramy',definedCenters:'zdefiniowane centra',invalid:'Podaj prawidłową datę urodzenia.'}};
function hdLang(){const l=(document.documentElement.lang||'en').slice(0,2);return HD_I18N[l]?l:null;}
function readSelectDate(prefix){
 const d=document.getElementById(prefix+'d'),m=document.getElementById(prefix+'m'),y=document.getElementById(prefix+'y');
 if(!d||!m||!y||!d.value||!m.value||!y.value)return null;
 const hh=document.getElementById(prefix+'hh'),mm=document.getElementById(prefix+'mm');
 return {y:+y.value,m:+m.value,d:+d.value,hh:hh?+hh.value:12,mm:mm?+mm.value:0};}
function chartHTMLi18n(c,lang){
 const t=HD_I18N[lang];
 const rows=BODIES.map(b=>`<tr><td>${b}</td><td>${c.pers[b].gate}.${c.pers[b].line}</td><td>${c.des[b].gate}.${c.des[b].line}</td></tr>`).join('');
 const centers=Object.keys(t.centerNames).map(k=>`<span>${t.centerNames[k]}: <b>${c.defined.includes(k)?t.defined:t.open}</b></span>`).join(' · ');
 const chans=c.channels.length?c.channels.map(([a,b])=>`${a}–${b}`).join(', '):t.none;
 return `<div class="result-head"><h2>${t.yourChart}: <b>${t.types[c.type]||c.type}</b> ${c.profile}</h2>
 <p>${t.strategy}: <b>${t.strategies[c.strategy]||c.strategy}</b> · ${t.authority}: <b>${t.authorities[c.authority]||c.authority}</b> · ${t.definition}: <b>${c.definition}</b></p></div>
 <div class="card"><h3>${t.centers}</h3><p>${centers}</p><h3>${t.channels}</h3><p>${chans}</p>
 <h3>${t.activations}</h3><table><tr><th>${t.body}</th><th>${t.personality}</th><th>${t.design}</th></tr>${rows}</table>
 <p class="fine">${t.calcNote}</p></div>
 <section class="next-steps"><h2>${t.nextSteps}</h2>
 <div class="funnel-note">${t.fullReport} <a href="/${lang}/pricing/">${t.pricing}</a></div>
 <p><a href="/${lang}/compat/">${t.compat}</a> · <a href="/${lang}/types/">${t.centers}</a> · <a href="/${lang}/guide/">${t.strategy}</a></p></section>`;}
document.addEventListener('DOMContentLoaded',()=>{
 const lang=hdLang(); if(!lang)return;
 const f=document.getElementById('chart-form');
 if(f&&f.dataset.lang)f.addEventListener('submit',e=>{e.preventDefault();e.stopImmediatePropagation();
  const v=readSelectDate('b');const out=document.getElementById('result');
  if(!v){out.innerHTML='<p class="mx-err">'+HD_I18N[lang].invalid+'</p>';return;}
  const no=document.getElementById('notime')&&document.getElementById('notime').checked;
  const c=computeChart(v.y,v.m,v.d,no?12:v.hh,no?0:v.mm,parseFloat(document.getElementById('btz').value));
  out.innerHTML=chartHTMLi18n(c,lang);out.scrollIntoView({behavior:'smooth'});},true);
 const cf=document.getElementById('compat-form');
 if(cf&&cf.dataset.lang)cf.addEventListener('submit',e=>{e.preventDefault();e.stopImmediatePropagation();
  const t=HD_I18N[lang];const va=readSelectDate('a'),vb=readSelectDate('b2');
  const out=document.getElementById('compat-result');
  if(!va||!vb){out.innerHTML='<p class="mx-err">'+t.invalid+'</p>';return;}
  const A=computeChart(va.y,va.m,va.d,va.hh,va.mm,parseFloat(document.getElementById('atz').value));
  const B=computeChart(vb.y,vb.m,vb.d,vb.hh,vb.mm,parseFloat(document.getElementById('b2tz').value));
  const em=CHANNELS.filter(([a,b])=>(A.gates.includes(a)&&!A.gates.includes(b)&&B.gates.includes(b)&&!B.gates.includes(a))||(A.gates.includes(b)&&!A.gates.includes(a)&&B.gates.includes(a)&&!B.gates.includes(b)));
  const shared=A.gates.filter(g=>B.gates.includes(g));
  out.innerHTML=`<div class="card"><h2>${t.types[A.type]||A.type} ${A.profile} + ${t.types[B.type]||B.type} ${B.profile}</h2>
   <p><b>${t.em}</b> (${t.emNote}): ${em.length?em.map(([a,b])=>a+'–'+b).join(', '):t.none}</p>
   <p><b>${t.sharedGates}:</b> ${shared.length?shared.join(', '):t.none}</p>
   <p><b>A ${t.definedCenters}:</b> ${A.defined.map(k=>t.centerNames[k]).join(', ')||t.none}<br>
   <b>B ${t.definedCenters}:</b> ${B.defined.map(k=>t.centerNames[k]).join(', ')||t.none}</p>
   <div class="funnel-note">${t.fullReport} <a href="/${lang}/pricing/">${t.pricing}</a></div></div>`;
  out.scrollIntoView({behavior:'smooth'});},true);
});

function chartLink(){const d=document.getElementById('bdate').value,t=document.getElementById('btime').value,z=document.getElementById('btz').value;
 return location.origin+'/?d='+encodeURIComponent(d)+'&t='+encodeURIComponent(t)+'&z='+encodeURIComponent(z);}
function shareTextHD(c){return `I'm a ${c.type} ${c.profile} in Human Design — strategy: ${c.strategy}, authority: ${c.authority}. Get your free chart (no email): https://humandesignchart.online/`;}
function drawShareCardHD(c){const cv=document.createElement('canvas');cv.width=1080;cv.height=1350;const x=cv.getContext('2d');
 const g=x.createLinearGradient(0,0,0,1350);g.addColorStop(0,'#2a1245');g.addColorStop(1,'#4a2266');x.fillStyle=g;x.fillRect(0,0,1080,1350);
 x.strokeStyle='rgba(244,198,222,.55)';x.lineWidth=3;
 [300,220,140].forEach(r=>{x.beginPath();x.moveTo(540,470-r);x.lineTo(540+r,470);x.lineTo(540,470+r);x.lineTo(540-r,470);x.closePath();x.stroke();});
 x.fillStyle='#e8c98a';x.beginPath();x.arc(540,470,22,0,Math.PI*2);x.fill();
 x.textAlign='center';x.fillStyle='#f4c6de';x.font='600 40px Georgia,serif';x.fillText('MY HUMAN DESIGN CHART',540,150);
 x.fillStyle='#ffffff';x.font='700 96px Georgia,serif';
 const words=c.type.split(' ');let line='',lines=[];
 words.forEach(w=>{if((line+' '+w).trim().length>16){lines.push(line.trim());line=w;}else line+=' '+w;});lines.push(line.trim());
 lines.forEach((l,i)=>x.fillText(l,540,880+i*110));
 const y=880+lines.length*110;
 x.font='44px Arial,sans-serif';x.fillStyle='#e8c98a';x.fillText(`Profile ${c.profile} · ${c.authority} authority`,540,y+20);
 x.font='38px Arial,sans-serif';x.fillStyle='#dcd2eb';x.fillText(`Strategy: ${c.strategy}`,540,y+90);
 x.font='34px Arial,sans-serif';x.fillText('Free chart · no email · humandesignchart.online',540,1260);
 return cv;}
function wireSaveChart(){const c=window.__lastChart;const out=document.getElementById('share-out');
 const sc=document.getElementById('share-card-btn');
 if(sc&&c)sc.onclick=()=>{const url=drawShareCardHD(c).toDataURL('image/png');
  out.innerHTML=`<p><img alt="Share card: ${shareTextHD(c)}" src="${url}" style="max-width:320px;width:100%;border-radius:16px"></p><p><a class="cta" download="my-human-design-chart.png" href="${url}">Download share card (PNG)</a></p>`;};
 const sct=document.getElementById('share-copy-btn');
 if(sct&&c)sct.onclick=()=>{const t=shareTextHD(c);
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(()=>{out.innerHTML='<p class="fine">Copied share text.</p>';});
  else out.innerHTML=`<p class="fine">${t}</p>`;};
 const sn=document.getElementById('share-native-btn');
 if(sn&&c)sn.onclick=()=>{const t=shareTextHD(c);
  const textOnly=()=>{if(navigator.share)navigator.share({title:'My Human Design chart',text:t,url:'https://humandesignchart.online/'}).catch(()=>{});
   else out.innerHTML='<p class="fine">Sharing is not available in this browser — download the card or copy the text instead.</p>';};
  const cv=drawShareCardHD(c);
  if(cv.toBlob&&navigator.canShare){cv.toBlob(b=>{if(!b)return textOnly();
   const f=new File([b],'my-human-design-chart.png',{type:'image/png'});
   if(navigator.canShare({files:[f]}))navigator.share({title:'My Human Design chart',text:t,files:[f]}).catch(()=>{});
   else textOnly();});}else textOnly();};
 const cp=document.getElementById('copy-chart-link');
 if(cp)cp.onclick=()=>{navigator.clipboard&&navigator.clipboard.writeText(chartLink());cp.textContent='Link copied ✓';};
 const f=document.getElementById('save-chart-form');
 if(f)f.onsubmit=e=>{e.preventDefault();const msg=document.getElementById('save-msg');
  fetch('/api/save-chart',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({email:document.getElementById('save-email').value,optIn:document.getElementById('save-optin').checked,link:chartLink(),type:window.__lastChart&&window.__lastChart.type,profile:window.__lastChart&&window.__lastChart.profile})})
  .then(r=>r.json()).then(d=>{msg.textContent=d.ok?'Saved — your chart link is kept with your email.':'Please enter a valid email and tick the opt-in box.';})
  .catch(()=>{msg.textContent='Could not save right now — copy the chart link instead.';});};}
// auto-load shared chart link ?d=&t=&z=
document.addEventListener('DOMContentLoaded',()=>{const q=new URLSearchParams(location.search);
 if(q.get('d')&&document.getElementById('chart-form')&&!document.getElementById('chart-form').dataset.lang){
  document.getElementById('bdate').value=q.get('d');if(q.get('t'))document.getElementById('btime').value=q.get('t');
  if(q.get('z'))document.getElementById('btz').value=q.get('z');
  document.getElementById('chart-form').dispatchEvent(new Event('submit',{cancelable:true}));}});

// --- Unknown birth time stability checker (2026-12-31) ---
// Reuses computeChart (hd.js): samples the chosen window every 10 minutes and
// reports which parts of the chart hold across the whole window. Shares are
// shares of sampled times in the window, NOT probabilities of being a type.
const TYPE_COLOR={'Generator':'#8e2a5c','Manifesting Generator':'#c65b97','Manifestor':'#4a2266','Projector':'#2a6f8e','Reflector':'#b08a2a'};
function fmtMin(m){if(Math.round(m)===1440)return '24:00';m=((Math.round(m)%1440)+1440)%1440;return String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');}
function stabilityScan(y,mo,da,tz,start,end){
 const samples=[];
 for(let m=start;m<end;m+=10){const c=computeChart(y,mo,da,Math.floor(m/60)%24,m%60,tz);samples.push({m,c});}
 if(!samples.length)return null;
 const key=c=>c.type+'|'+c.profile+'|'+c.authority+'|'+c.definition;
 const segments=[];let cur=null;
 samples.forEach(s=>{if(cur&&cur.key===key(s.c)){cur.end=s.m+10;cur.n++;}
  else{cur={key:key(s.c),start:s.m,end:s.m+10,n:1,c:s.c};segments.push(cur);}});
 const tally=fn=>{const t={};samples.forEach(s=>{const k=fn(s.c);t[k]=(t[k]||0)+1;});return Object.entries(t).sort((a,b)=>b[1]-a[1]);};
 const centers=Object.keys(CENTER_NAMES).map(k=>({k,n:samples.filter(s=>s.c.defined.includes(k)).length}));
 const chanCount={};samples.forEach(s=>s.c.channels.forEach(([a,b])=>{const k=a+'–'+b;chanCount[k]=(chanCount[k]||0)+1;}));
 return{samples,segments,types:tally(c=>c.type),profiles:tally(c=>c.profile),
  authorities:tally(c=>c.authority),combos:tally(c=>c.type+' · '+c.authority),
  centers,channels:Object.entries(chanCount).sort((a,b)=>b[1]-a[1]),total:samples.length};}
function stabilityHTML(r,winLabel,noon){
 const pct=n=>Math.round(100*n/r.total)+'%';
 const top=r.combos[0],topShare=top[1]/r.total;
 const verdict=r.combos.length===1?['Stable','Your type and authority are the same at every sampled time in this window. A noon chart would not mislead you on those two — though profile lines and individual gates can still shift (see below).']
  :topShare>=0.75?['Mostly stable','One type-and-authority combination covers most of this window, but it is not the whole window. Treat it as your working chart, and keep the alternative in mind until you can narrow the time.']
  :['Time-sensitive','This window contains genuinely different charts. Do not settle on one type yet — narrowing the birth window will help more than any single guess, including noon.'];
 const bar=r.segments.map(s=>`<div title="${fmtMin(s.start)}–${fmtMin(s.end)} ${s.c.type} ${s.c.profile}" style="flex:${s.n};background:${TYPE_COLOR[s.c.type]};min-width:3px"></div>`).join('');
 const rows=r.segments.map(s=>`<tr><td>${fmtMin(s.start)}–${fmtMin(s.end)}</td><td><b>${s.c.type}</b></td><td>${s.c.profile}</td><td>${s.c.authority}</td><td>${s.c.definition}</td><td>${pct(s.n)}</td></tr>`).join('');
 const shareList=list=>list.map(([k,n])=>`<b>${k}</b> ${pct(n)}`).join(' · ');
 const alwaysC=r.centers.filter(x=>x.n===r.total).map(x=>CENTER_NAMES[x.k]);
 const flipC=r.centers.filter(x=>x.n>0&&x.n<r.total).map(x=>CENTER_NAMES[x.k]+' ('+pct(x.n)+' defined)');
 const neverC=r.centers.filter(x=>x.n===0).map(x=>CENTER_NAMES[x.k]);
 const alwaysCh=r.channels.filter(([,n])=>n===r.total).map(([k])=>k);
 const flipCh=r.channels.filter(([,n])=>n<r.total).map(([k,n])=>k+' ('+pct(n)+')');
 const noonNote=noon?`<p><b>The noon guess:</b> a 12:00 chart for this date gives <b>${noon.type} ${noon.profile}, ${noon.authority} authority</b>. ${r.combos.length===1?'That matches the whole window on type and authority.':'Compare it with the table above before trusting it — noon is just one sampled moment, not a summary of the day.'}</p>`:'';
 const next=r.combos.length===1||topShare>=0.75
  ?`<p>Your chart is steady enough to read as <b>${top[0]}</b>. Run the <a href="/">full free chart</a> at any time inside this window, read your <a href="/types/${TYPE_SLUG[top[0].split(' · ')[0]]}/">type guide</a>, and if you want the written interpretation, the full report is $9.90 one-time (unlimited with Pro, $6.99/mo or $49/yr) — <a href="/pricing/">see pricing</a>.</p>`
  :`<p>Before buying any report, narrow the window: birth certificate or hospital record first, then family memory of morning vs evening, then re-run this checker on the smaller window. A $9.90 report built on the wrong type helps no one — the free scan above is the honest next step.</p>`;
 return `<div class="result-head"><h2>${verdict[0]} — ${winLabel}</h2><p>${verdict[1]}</p>
 <p class="fine">Sampled every 10 minutes (${r.total} charts) with the same engine as our <a href="/">chart calculator</a>. Percentages are shares of sampled times in the window, not probabilities — births are not spread evenly across a day, and this tool cannot tell you which segment you were born in.</p></div>
 <div class="card"><h3>How the day breaks down</h3>
 <div style="display:flex;height:26px;border-radius:8px;overflow:hidden;margin:.6rem 0" role="img" aria-label="Timeline of chart types across the window">${bar}</div>
 <p><b>Type:</b> ${shareList(r.types)}<br><b>Profile:</b> ${shareList(r.profiles)}<br><b>Authority:</b> ${shareList(r.authorities)}</p>
 <table><tr><th>Local time</th><th>Type</th><th>Profile</th><th>Authority</th><th>Definition</th><th>Share</th></tr>${rows}</table>
 <p class="fine">Segment edges are accurate to the 10-minute sampling step; a boundary shown as 09:00 falls somewhere in the 10 minutes before it.</p>${noonNote}</div>
 <div class="card"><h3>What holds, what flips</h3>
 <p><b>Centers defined all window:</b> ${alwaysC.join(', ')||'none'}<br>
 <b>Centers that flip:</b> ${flipC.join(', ')||'none'}<br>
 <b>Centers open all window:</b> ${neverC.join(', ')||'none'}</p>
 <p><b>Channels defined all window:</b> ${alwaysCh.join(', ')||'none'}<br>
 <b>Channels that come and go:</b> ${flipCh.join(', ')||'none'}</p>
 <p>Anything in the “all window” lists is safe to read about now, whatever your exact time. Anything that flips is exactly what a narrower birth window would settle.</p></div>
 <div class="card"><h3>What to do next</h3>${next}</div>`;}
document.addEventListener('DOMContentLoaded',()=>{
 const f=document.getElementById('unknown-time-form');if(!f)return;
 f.addEventListener('submit',e=>{e.preventDefault();
  const [y,mo,da]=document.getElementById('udate').value.split('-').map(Number);
  const tz=parseFloat(document.getElementById('utz').value);
  const win=document.getElementById('uwindow').value;
  const WINS={all:[0,1440,'the whole day'],night:[0,360,'night (00:00–06:00)'],
   morning:[360,720,'morning (06:00–12:00)'],afternoon:[720,1080,'afternoon (12:00–18:00)'],
   evening:[1080,1440,'evening (18:00–24:00)']};
  let start,end,label;
  if(win==='approx'){const[h,mi]=(document.getElementById('uapprox').value||'12:00').split(':').map(Number);
   const c=h*60+mi;start=Math.max(0,c-120);end=Math.min(1440,c+120);
   label='±2 hours around '+fmtMin(c)+(start===0||end===1440?' (clipped at midnight — if you may have been born either side of midnight, also scan the neighbouring date)':'');}
  else{[start,end,label]=WINS[win];}
  const r=stabilityScan(y,mo,da,tz,start,end);
  const noon=(start<=720&&720<end)?computeChart(y,mo,da,12,0,tz):null;
  const out=document.getElementById('unknown-result');
  out.innerHTML=stabilityHTML(r,label,noon);
  out.scrollIntoView({behavior:'smooth'});});});

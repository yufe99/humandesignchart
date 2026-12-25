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
 <p class="fine">Calculated in your browser. Near a boundary, birth time and timezone offset matter — see <a href="/about/">method</a>.</p></div>`;}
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

// Human Design chart calculator - runs locally, no data leaves the browser.
// Planetary longitudes: low-precision Keplerian elements (Schlyter), ~arcminutes.
const D=Math.PI/180, rev=x=>((x%360)+360)%360, sind=x=>Math.sin(x*D), cosd=x=>Math.cos(x*D);
function dayNumber(y,m,d,ut){const a=Math.floor((14-m)/12),y2=y+4800-a,m2=m+12*a-3;
 const jdn=d+Math.floor((153*m2+2)/5)+365*y2+Math.floor(y2/4)-Math.floor(y2/100)+Math.floor(y2/400)-32045;
 return jdn-2451544+ut/24;}
const EL={
 sun:{N:[0,0],i:[0,0],w:[282.9404,4.70935e-5],a:[1,0],e:[0.016709,-1.151e-9],M:[356.0470,0.9856002585]},
 moon:{N:[125.1228,-0.0529538083],i:[5.1454,0],w:[318.0634,0.1643573223],a:[60.2666,0],e:[0.054900,0],M:[115.3654,13.0649929509]},
 mercury:{N:[48.3313,3.24587e-5],i:[7.0047,5e-8],w:[29.1241,1.01444e-5],a:[0.387098,0],e:[0.205635,5.59e-10],M:[168.6562,4.0923344368]},
 venus:{N:[76.6799,2.4659e-5],i:[3.3946,2.75e-8],w:[54.8910,1.38374e-5],a:[0.723330,0],e:[0.006773,-1.302e-9],M:[48.0052,1.6021302244]},
 mars:{N:[49.5574,2.11081e-5],i:[1.8497,-1.78e-8],w:[286.5016,2.92961e-5],a:[1.523688,0],e:[0.093405,2.516e-9],M:[18.6021,0.5240207766]},
 jupiter:{N:[100.4542,2.76854e-5],i:[1.3030,-1.557e-7],w:[273.8777,1.64505e-5],a:[5.20256,0],e:[0.048498,4.469e-9],M:[19.8950,0.0830853001]},
 saturn:{N:[113.6634,2.3898e-5],i:[2.4886,-1.081e-7],w:[339.3939,2.97661e-5],a:[9.55475,0],e:[0.055546,-9.499e-9],M:[316.9670,0.0334442282]},
 uranus:{N:[74.0005,1.3978e-5],i:[0.7733,1.9e-8],w:[96.6612,3.0565e-5],a:[19.18171,-1.55e-8],e:[0.047318,7.45e-9],M:[142.5905,0.011725806]},
 neptune:{N:[131.7806,3.0173e-6],i:[1.7700,-2.55e-7],w:[272.8461,-6.027e-6],a:[30.05826,3.313e-8],e:[0.008606,2.15e-9],M:[256.2280,0.005995147]},
 pluto:{N:[110.2990,0],i:[17.1400,0],w:[113.8340,0],a:[39.4820,0],e:[0.2488,0],M:[14.8820,0.00396]}
};
function elem(b,d){const o={};for(const k in EL[b])o[k]=EL[b][k][0]+EL[b][k][1]*d;return o;}
function kepler(M,e){M=rev(M);let E=M+e/D*sind(M)*(1+e*cosd(M));for(let n=0;n<8;n++)E=E-(E-e/D*sind(E)-M)/(1-e*cosd(E));return E;}
function helio(b,d){const e=elem(b,d),E=kepler(e.M,e.e);
 const xv=e.a*(cosd(E)-e.e),yv=e.a*Math.sqrt(1-e.e*e.e)*sind(E);
 const v=rev(Math.atan2(yv,xv)/D),r=Math.hypot(xv,yv);
 const xh=r*(cosd(e.N)*cosd(v+e.w)-sind(e.N)*sind(v+e.w)*cosd(e.i));
 const yh=r*(sind(e.N)*cosd(v+e.w)+cosd(e.N)*sind(v+e.w)*cosd(e.i));
 const zh=r*sind(v+e.w)*sind(e.i);return{x:xh,y:yh,z:zh,lon:rev(Math.atan2(yh,xh)/D),r};}
function sunPos(d){const e=elem('sun',d),E=kepler(e.M,e.e);
 const xv=cosd(E)-e.e,yv=Math.sqrt(1-e.e*e.e)*sind(E);
 const v=rev(Math.atan2(yv,xv)/D),r=Math.hypot(xv,yv),lon=rev(v+e.w);
 return{lon,x:r*cosd(lon),y:r*sind(lon)};}
function moonLon(d){const e=elem('moon',d),E=kepler(e.M,e.e);
 const xv=e.a*(cosd(E)-e.e),yv=e.a*Math.sqrt(1-e.e*e.e)*sind(E);
 const v=rev(Math.atan2(yv,xv)/D),r=Math.hypot(xv,yv);
 const xh=r*(cosd(e.N)*cosd(v+e.w)-sind(e.N)*sind(v+e.w)*cosd(e.i));
 const yh=r*(sind(e.N)*cosd(v+e.w)+cosd(e.N)*sind(v+e.w)*cosd(e.i));
 let lon=rev(Math.atan2(yh,xh)/D);
 const Ms=rev(elem('sun',d).M),Mm=rev(e.M),Dv=rev(lon-sunPos(d).lon),F=rev(lon-e.N);
 lon+=-1.274*sind(Mm-2*Dv)+0.658*sind(2*Dv)-0.186*sind(Ms)-0.059*sind(2*Mm-2*Dv)
      -0.057*sind(Mm-2*Dv+Ms)+0.053*sind(Mm+2*Dv)+0.046*sind(2*Dv-Ms)+0.041*sind(Mm-Ms)
      -0.035*sind(Dv)-0.031*sind(Mm+Ms)-0.015*sind(2*F-2*Dv)+0.011*sind(Mm-4*Dv);
 return rev(lon);}
function planetLon(b,d){if(b==='sun')return sunPos(d).lon;if(b==='moon')return moonLon(d);
 const h=helio(b,d),s=sunPos(d);return rev(Math.atan2(h.y+s.y,h.x+s.x)/D);}
function nodeLon(d){const e=elem('moon',d),Ms=rev(elem('sun',d).M),Mm=rev(e.M);
 const Dv=rev(moonLon(d)-sunPos(d).lon),F=rev(moonLon(d)-e.N);
 return rev(e.N-1.4979*sind(2*(Dv-F))-0.1508*sind(Ms)-0.1226*sind(Mm)+0.1176*sind(2*Dv)-0.0801*sind(2*Mm));}
const WHEEL=[41,19,13,49,30,55,37,63,22,36,25,17,21,51,42,3,27,24,2,23,8,20,16,35,45,12,15,52,39,53,62,56,31,33,7,4,29,59,40,64,47,6,46,18,48,57,32,50,28,44,1,43,14,34,9,5,26,11,10,58,38,54,61,60];
function gateLine(lon){const x=rev(lon-302),idx=Math.floor(x/5.625),rem=x-idx*5.625;
 return{gate:WHEEL[idx],line:Math.floor(rem/0.9375)+1};}
const CENTERS={head:[64,61,63],ajna:[47,24,4,17,43,11],throat:[62,23,56,35,12,45,33,8,31,20,16],
 g:[7,1,13,10,15,2,46,25],heart:[21,40,26,51],'solar-plexus':[6,37,22,36,30,55,49],
 sacral:[5,14,29,59,9,3,42,27,34],spleen:[48,57,44,50,32,28,18],root:[58,38,54,53,60,52,19,39,41]};
const GATE_CENTER={};for(const c in CENTERS)CENTERS[c].forEach(g=>GATE_CENTER[g]=c);
const CHANNELS=[[1,8],[2,14],[3,60],[4,63],[5,15],[6,59],[7,31],[9,52],[10,20],[10,34],[10,57],[11,56],[12,22],[13,33],[16,48],[17,62],[18,58],[19,49],[20,34],[20,57],[21,45],[23,43],[24,61],[25,51],[26,44],[27,50],[28,38],[29,46],[30,41],[32,54],[34,57],[35,36],[37,40],[39,55],[42,53],[47,64]];
const BODIES=['sun','earth','moon','northnode','southnode','mercury','venus','mars','jupiter','saturn','uranus','neptune','pluto'];
function activations(d){const out={};const sl=planetLon('sun',d);
 out.sun=sl;out.earth=rev(sl+180);out.moon=planetLon('moon',d);
 out.northnode=nodeLon(d);out.southnode=rev(out.northnode+180);
 ['mercury','venus','mars','jupiter','saturn','uranus','neptune','pluto'].forEach(b=>out[b]=planetLon(b,d));
 const res={};BODIES.forEach(b=>res[b]={lon:out[b],...gateLine(out[b])});return res;}
function designDay(d){const target=rev(planetLon('sun',d)-88);let lo=d-100,hi=d-80;
 for(let n=0;n<60;n++){const mid=(lo+hi)/2;let diff=rev(planetLon('sun',mid)-target);if(diff>180)diff-=360;
  if(diff<0)lo=mid;else hi=mid;}return (lo+hi)/2;}
function computeChart(y,mo,da,hh,mm,tzOffset){const ut=hh+mm/60-tzOffset;const d=dayNumber(y,mo,da,ut);
 const pers=activations(d),des=activations(designDay(d));
 const gates=new Set();[pers,des].forEach(s=>BODIES.forEach(b=>gates.add(s[b].gate)));
 const channels=CHANNELS.filter(([a,b])=>gates.has(a)&&gates.has(b));
 const defined=new Set();channels.forEach(([a,b])=>{defined.add(GATE_CENTER[a]);defined.add(GATE_CENTER[b]);});
 // motor to throat path
 const adj={};channels.forEach(([a,b])=>{const ca=GATE_CENTER[a],cb=GATE_CENTER[b];
  (adj[ca]=adj[ca]||[]).push(cb);(adj[cb]=adj[cb]||[]).push(ca);});
 function connected(from,to){const seen=new Set([from]),q=[from];while(q.length){const c=q.pop();
  if(c===to)return true;(adj[c]||[]).forEach(n=>{if(!seen.has(n)){seen.add(n);q.push(n);}});}return false;}
 const motors=['sacral','solar-plexus','heart','root'].filter(c=>defined.has(c));
 const motorThroat=motors.some(c=>connected(c,'throat'));
 let type,strategy;
 if(defined.size===0){type='Reflector';strategy='Wait a lunar cycle';}
 else if(defined.has('sacral')&&motorThroat){type='Manifesting Generator';strategy='Wait to respond, then inform';}
 else if(defined.has('sacral')){type='Generator';strategy='Wait to respond';}
 else if(motorThroat){type='Manifestor';strategy='Inform before acting';}
 else{type='Projector';strategy='Wait for the invitation';}
 let authority;
 if(type==='Reflector')authority='Lunar';
 else if(defined.has('solar-plexus'))authority='Emotional';
 else if(defined.has('sacral'))authority='Sacral';
 else if(defined.has('spleen'))authority='Splenic';
 else if(defined.has('heart'))authority=connected('heart','throat')?'Ego Manifested':'Ego Projected';
 else if(defined.has('g'))authority='Self-Projected';
 else authority='Mental / Environment';
 const profile=pers.sun.line+'/'+des.sun.line;
 // definition: connected components among defined centers
 const seen=new Set();let comps=0;
 defined.forEach(c=>{if(!seen.has(c)){comps++;const q=[c];seen.add(c);
  while(q.length){const x=q.pop();(adj[x]||[]).forEach(n=>{if(defined.has(n)&&!seen.has(n)){seen.add(n);q.push(n);}});}}});
 const definition=defined.size===0?'None (Reflector)':['','Single','Split','Triple Split','Quadruple Split'][comps]||comps+' parts';
 return{pers,des,gates:[...gates].sort((a,b)=>a-b),channels,defined:[...defined],type,strategy,authority,profile,definition};}
if(typeof module!=='undefined')module.exports={computeChart,gateLine,planetLon,dayNumber};

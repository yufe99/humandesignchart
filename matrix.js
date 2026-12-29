/* Matrix of Destiny calculator — Ladini digit-sum reduction, all local. */
(function(){
"use strict";
var ARC={
en:["","The Magician","The High Priestess","The Empress","The Emperor","The Hierophant","The Lovers","The Chariot","Justice","The Hermit","Wheel of Fortune","Strength","The Hanged Man","Death","Temperance","The Devil","The Tower","The Star","The Moon","The Sun","Judgement","The World","The Fool"],
es:["","El Mago","La Sacerdotisa","La Emperatriz","El Emperador","El Hierofante","Los Enamorados","El Carro","La Justicia","El Ermitaño","La Rueda de la Fortuna","La Fuerza","El Colgado","La Muerte","La Templanza","El Diablo","La Torre","La Estrella","La Luna","El Sol","El Juicio","El Mundo","El Loco"],
pt:["","O Mago","A Sacerdotisa","A Imperatriz","O Imperador","O Hierofante","Os Enamorados","O Carro","A Justiça","O Eremita","A Roda da Fortuna","A Força","O Enforcado","A Morte","A Temperança","O Diabo","A Torre","A Estrela","A Lua","O Sol","O Julgamento","O Mundo","O Louco"]};
var GIFT={
en:["","turns ideas into visible results","reads what is unsaid","makes things grow and feel abundant","builds order others can rely on","teaches, mentors, keeps tradition alive","chooses with the whole heart","wins through focus and momentum","sees both sides and settles fairly","finds answers in solitude","rides change instead of fighting it","soft power that tames by patience","sees the situation from a new angle","ends chapters cleanly and renews","blends opposites into calm","names desire honestly and uses its fuel","clears false structures fast","quiet hope that inspires others","deep intuition and vivid imagination","warmth, clarity, being seen","hears the call and answers it","completes cycles, at home anywhere","beginner energy, trusts the leap"],
es:["","convierte ideas en resultados visibles","lee lo que no se dice","hace crecer y abundar","construye un orden confiable","enseña y transmite tradición","elige con todo el corazón","gana con foco e impulso","ve ambos lados y decide justo","encuentra respuestas en soledad","aprovecha el cambio en vez de pelearlo","poder suave que doma con paciencia","ve la situación desde otro ángulo","cierra etapas y renueva","mezcla opuestos en calma","nombra el deseo y usa su energía","derriba estructuras falsas rápido","esperanza serena que inspira","intuición profunda e imaginación viva","calidez, claridad, ser visto","escucha el llamado y responde","completa ciclos, en casa en cualquier lugar","energía de principiante, confía en el salto"],
pt:["","transforma ideias em resultados visíveis","lê o que não é dito","faz crescer e prosperar","constrói uma ordem confiável","ensina e transmite tradição","escolhe com o coração inteiro","vence com foco e impulso","vê os dois lados e decide com justiça","encontra respostas na solidão","aproveita a mudança em vez de lutar contra ela","poder suave que doma com paciência","vê a situação por outro ângulo","encerra ciclos e renova","mistura opostos em calma","nomeia o desejo e usa sua energia","derruba estruturas falsas rápido","esperança serena que inspira","intuição profunda e imaginação viva","calor, clareza, ser visto","ouve o chamado e responde","completa ciclos, em casa em qualquer lugar","energia de iniciante, confia no salto"]};
var SHADOW={
en:["","scattered tricks, talking instead of doing","secrets kept too long, cold withdrawal","overgiving, comfort that smothers growth","control for its own sake, rigidity","dogma, living by other people's rules","indecision, pleasing everyone","pushing until burnout, road rage at life","score-keeping, harsh self-judgement","isolation that stops being restorative","waiting for luck instead of moving","suppressing anger until it leaks","martyrdom, waiting to be rescued","clinging to what is already over","people-pleasing balance, never choosing","addiction loops, shame about wanting","chaos as a habit, burning bridges","hope without action, feeling unseen","anxiety, mistaking fear for intuition","ego glare, needing applause","self-doubt that mutes the call","never finishing, restlessness","recklessness dressed as freedom"],
es:["","trucos dispersos, hablar en vez de hacer","secretos guardados demasiado, frialdad","dar de más, comodidad que frena","control por control, rigidez","dogma, vivir con reglas ajenas","indecisión, complacer a todos","empujar hasta quemarse","llevar cuentas, autojuicio duro","aislamiento que ya no restaura","esperar suerte en vez de moverse","reprimir la ira hasta que se filtra","martirio, esperar rescate","aferrarse a lo que ya terminó","equilibrio complaciente, nunca elegir","bucles de dependencia, vergüenza de desear","caos como hábito, quemar puentes","esperanza sin acción, sentirse invisible","ansiedad, confundir miedo con intuición","ego que encandila, necesitar aplauso","duda que apaga el llamado","nunca terminar, inquietud","imprudencia disfrazada de libertad"],
pt:["","truques dispersos, falar em vez de fazer","segredos guardados demais, frieza","dar demais, conforto que trava o crescimento","controle pelo controle, rigidez","dogma, viver pelas regras dos outros","indecisão, agradar todo mundo","empurrar até esgotar","contabilidade emocional, autojulgamento duro","isolamento que não restaura mais","esperar a sorte em vez de se mover","reprimir a raiva até vazar","martírio, esperar resgate","apego ao que já acabou","equilíbrio agradador, nunca escolher","ciclos de dependência, vergonha de desejar","caos como hábito, queimar pontes","esperança sem ação, sentir-se invisível","ansiedade, confundir medo com intuição","ego que ofusca, precisar de aplauso","dúvida que cala o chamado","nunca terminar, inquietação","imprudência disfarçada de liberdade"]};
var L={
en:{center:"Center — soul comfort",heart:"Heart — love line",money:"Money line",tail:"Karmic tail",portrait:"Portrait (day)",talent:"Talent (month)",resource:"Resource (year)",task:"Life task (bottom)",gift:"In flow",shadow:"Watch-out",your:"Your matrix",combined:"Combined matrix",person:"Person",shared:"Shared center",heartPair:"Heart pair",moneyPair:"Money pair",tailPair:"Karmic tails",read:"Read the full guide",invalid:"Please enter a valid birth date."},
es:{center:"Centro — comodidad del alma",heart:"Corazón — línea del amor",money:"Línea del dinero",tail:"Cola kármica",portrait:"Retrato (día)",talent:"Talento (mes)",resource:"Recurso (año)",task:"Tarea de vida (base)",gift:"En flujo",shadow:"A vigilar",your:"Tu matriz",combined:"Matriz combinada",person:"Persona",shared:"Centro compartido",heartPair:"Pareja de corazones",moneyPair:"Pareja de dinero",tailPair:"Colas kármicas",read:"Leer la guía completa",invalid:"Ingresa una fecha de nacimiento válida."},
pt:{center:"Centro — conforto da alma",heart:"Coração — linha do amor",money:"Linha do dinheiro",tail:"Cauda cármica",portrait:"Retrato (dia)",talent:"Talento (mês)",resource:"Recurso (ano)",task:"Tarefa de vida (base)",gift:"Em fluxo",shadow:"Ponto de atenção",your:"Sua matriz",combined:"Matriz combinada",person:"Pessoa",shared:"Centro compartilhado",heartPair:"Par de corações",moneyPair:"Par do dinheiro",tailPair:"Caudas cármicas",read:"Ler o guia completo",invalid:"Insira uma data de nascimento válida."}};
function r(n){while(n>22){n=String(n).split("").reduce(function(a,c){return a+ +c;},0);}return n;}
function calc(y,m,d){
 var A=r(d),B=m,C=r(String(y).split("").reduce(function(a,c){return a+ +c;},0));
 var D=r(A+B+C),E=r(A+B+C+D);
 var F=r(A+B),G=r(B+C),H=r(C+D),I=r(D+A);
 var near={},far={},pts={A:A,B:B,C:C,D:D,F:F,G:G,H:H,I:I};
 Object.keys(pts).forEach(function(k){near[k]=r(pts[k]+E);far[k]=r(pts[k]+near[k]);});
 var D1=near.D,G1=near.C,K=r(D1+G1),heart=r(D1+K),money=r(G1+K);
 var tail=[D1,r(D+D1),D];
 return {A:A,B:B,C:C,D:D,E:E,F:F,G:G,H:H,I:I,near:near,far:far,K:K,heart:heart,money:money,tail:tail,
  sky:r(B+D),earth:r(A+C)};
}
function svg(c,lang){
 var t=L[lang];
 var P={A:[70,260],B:[260,70],C:[450,260],D:[260,450],F:[126,126],G:[394,126],H:[394,394],I:[126,394],E:[260,260]};
 function along(k,f){var p=P[k];return [260+(p[0]-260)*f,260+(p[1]-260)*f];}
 var s='<svg class="mx-svg" viewBox="0 0 520 520" role="img" aria-label="'+t.your+'">';
 s+='<polygon points="'+P.A+' '+P.B+' '+P.C+' '+P.D+'" class="mx-sq1"/>';
 s+='<polygon points="'+P.F+' '+P.G+' '+P.H+' '+P.I+'" class="mx-sq2"/>';
 ["A","B","C","D","F","G","H","I"].forEach(function(k){s+='<line x1="260" y1="260" x2="'+P[k][0]+'" y2="'+P[k][1]+'" class="mx-line"/>';});
 function circ(x,y,n,cls,rad,label){return '<g><title>'+label+': '+n+' · '+ARC[lang][n]+'</title><circle cx="'+x+'" cy="'+y+'" r="'+rad+'" class="mx-c '+cls+'"/><text x="'+x+'" y="'+(y+5)+'" class="mx-n">'+n+'</text></g>';}
 ["A","B","C","D","F","G","H","I"].forEach(function(k){
   var f1=along(k,0.62),f2=along(k,0.34);
   s+=circ(f1[0],f1[1],c.far[k],"mx-far",15,k);
   s+=circ(f2[0],f2[1],c.near[k],"mx-near",15,k);
 });
 s+=circ(322,322,c.K,"mx-k",17,"K");
 s+=circ(300,368,c.heart,"mx-heart",20,t.heart);
 s+=circ(368,300,c.money,"mx-money",20,t.money);
 ["A","B","C","D"].forEach(function(k){s+=circ(P[k][0],P[k][1],c[k],"mx-outer",24,k);});
 ["F","G","H","I"].forEach(function(k){s+=circ(P[k][0],P[k][1],c[k],"mx-corner",20,k);});
 s+=circ(260,260,c.E,"mx-center",30,t.center);
 s+='</svg>';
 return s;
}
function card(lang,label,n){
 return '<div class="mx-read"><h3>'+label+': '+n+' · '+ARC[lang][n]+'</h3><p><b>'+L[lang].gift+':</b> '+GIFT[lang][n]+'.</p><p><b>'+L[lang].shadow+':</b> '+SHADOW[lang][n]+'.</p></div>';
}
function renderOne(el,c,lang,title){
 var t=L[lang];
 el.innerHTML='<h2>'+title+'</h2><div class="mx-wrap">'+svg(c,lang)+'<div class="mx-side">'
 +card(lang,t.center,c.E)+card(lang,t.heart,c.heart)+card(lang,t.money,c.money)
 +'<div class="mx-read"><h3>'+t.tail+': '+c.tail.join(" – ")+'</h3><p>'+c.tail.map(function(n){return n+" "+ARC[lang][n];}).join(" · ")+'</p><p><b>'+t.gift+':</b> '+GIFT[lang][c.tail[0]]+'.</p><p><b>'+t.shadow+':</b> '+SHADOW[lang][c.tail[0]]+'.</p></div>'
 +'<div class="mx-facts"><span>'+t.portrait+': <b>'+c.A+'</b></span><span>'+t.talent+': <b>'+c.B+'</b></span><span>'+t.resource+': <b>'+c.C+'</b></span><span>'+t.task+': <b>'+c.D+'</b></span></div>'
 +'</div></div>';
}
function parseDate(v){var p=(v||"").split("-");if(p.length!==3)return null;var y=+p[0],m=+p[1],d=+p[2];
 var dt=new Date(Date.UTC(y,m-1,d));if(dt.getUTCFullYear()!==y||dt.getUTCMonth()!==m-1||dt.getUTCDate()!==d||y<1900||y>2100)return null;
 return [y,m,d];}
function readDate(form,name){
 var d=form.querySelector("[name="+name+"_d]"),m=form.querySelector("[name="+name+"_m]"),y=form.querySelector("[name="+name+"_y]");
 if(!d||!m||!y||!d.value||!m.value||!y.value)return null;
 return parseDate(y.value+"-"+m.value+"-"+d.value);
}
function setDate(form,name,v){var p=parseDate(v);if(!p)return;
 form.querySelector("[name="+name+"_y]").value=p[0];
 form.querySelector("[name="+name+"_m]").value=p[1];
 form.querySelector("[name="+name+"_d]").value=p[2];
}
document.querySelectorAll("form[data-mx]").forEach(function(form){
 var lang=form.getAttribute("data-mx")||"en";
 form.addEventListener("submit",function(ev){
  ev.preventDefault();
  var out=document.getElementById(form.getAttribute("data-out"));
  var d1=readDate(form,"d1");
  if(!d1){out.innerHTML='<p class="mx-err">'+L[lang].invalid+'</p>';return;}
  var c1=calc(d1[0],d1[1],d1[2]);
  var second=form.querySelector("[name=d2_d]");
  if(!second){renderOne(out,c1,lang,L[lang].your);out.scrollIntoView({behavior:"smooth",block:"start"});return;}
  var d2=readDate(form,"d2");
  if(!d2){out.innerHTML='<p class="mx-err">'+L[lang].invalid+'</p>';return;}
  var c2=calc(d2[0],d2[1],d2[2]);
  /* combined: sum corresponding anchors, derive the rest the same way */
  var A=r(c1.A+c2.A),B=r(c1.B+c2.B),C=r(c1.C+c2.C),D=r(c1.D+c2.D),E=r(A+B+C+D);
  var comb=calc(2000,1,1); /* shape only, overwritten below */
  comb.A=A;comb.B=B;comb.C=C;comb.D=D;comb.E=E;
  comb.F=r(A+B);comb.G=r(B+C);comb.H=r(C+D);comb.I=r(D+A);
  ["A","B","C","D","F","G","H","I"].forEach(function(k){comb.near[k]=r(comb[k]+E);comb.far[k]=r(comb[k]+comb.near[k]);});
  comb.K=r(comb.near.D+comb.near.C);comb.heart=r(comb.near.D+comb.K);comb.money=r(comb.near.C+comb.K);
  comb.tail=[comb.near.D,r(D+comb.near.D),D];
  renderOne(out,comb,lang,L[lang].combined);
  var extra=document.createElement("div");extra.className="mx-pair";
  extra.innerHTML='<div class="mx-facts"><span>'+L[lang].person+' 1 — '+L[lang].center+': <b>'+c1.E+' '+ARC[lang][c1.E]+'</b></span>'
   +'<span>'+L[lang].person+' 2 — '+L[lang].center+': <b>'+c2.E+' '+ARC[lang][c2.E]+'</b></span>'
   +'<span>'+L[lang].heartPair+': <b>'+c1.heart+' + '+c2.heart+'</b></span>'
   +'<span>'+L[lang].moneyPair+': <b>'+c1.money+' + '+c2.money+'</b></span>'
   +'<span>'+L[lang].tailPair+': <b>'+c1.tail.join("-")+' / '+c2.tail.join("-")+'</b></span></div>'
   +card(lang,L[lang].shared,comb.E)+card(lang,L[lang].heart,comb.heart)+card(lang,L[lang].money,comb.money);
  out.appendChild(extra);
  out.scrollIntoView({behavior:"smooth",block:"start"});
 });
 var ex=form.querySelector("[data-example]");
 if(ex)ex.addEventListener("click",function(){
   setDate(form,"d1",ex.getAttribute("data-example"));
   var s2=form.querySelector("[name=d2_d]");if(s2&&ex.getAttribute("data-example2"))setDate(form,"d2",ex.getAttribute("data-example2"));
   form.requestSubmit();
 });
});
window.__mxCalc=calc;
})();

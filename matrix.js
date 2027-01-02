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
ARC.de=["", "Der Magier", "Die Hohepriesterin", "Die Herrscherin", "Der Herrscher", "Der Hierophant", "Die Liebenden", "Der Wagen", "Die Gerechtigkeit", "Der Eremit", "Das Rad des Schicksals", "Die Kraft", "Der Gehängte", "Der Tod", "Die Mäßigkeit", "Der Teufel", "Der Turm", "Der Stern", "Der Mond", "Die Sonne", "Das Gericht", "Die Welt", "Der Narr"];
ARC.fr=["", "Le Magicien", "La Papesse", "L'Impératrice", "L'Empereur", "Le Hiérophante", "Les Amoureux", "Le Chariot", "La Justice", "L'Ermite", "La Roue de Fortune", "La Force", "Le Pendu", "La Mort", "Tempérance", "Le Diable", "La Maison Dieu", "L'Étoile", "La Lune", "Le Soleil", "Le Jugement", "Le Monde", "Le Mat"];
ARC.it=["", "Il Mago", "La Papessa", "L'Imperatrice", "L'Imperatore", "Lo Ierofante", "Gli Amanti", "Il Carro", "La Giustizia", "L'Eremita", "La Ruota della Fortuna", "La Forza", "L'Appeso", "La Morte", "La Temperanza", "Il Diavolo", "La Torre", "La Stella", "La Luna", "Il Sole", "Il Giudizio", "Il Mondo", "Il Matto"];
ARC.nl=["", "De Magiër", "De Hogepriesteres", "De Keizerin", "De Keizer", "De Hiërofant", "De Geliefden", "De Strijdwagen", "Gerechtigheid", "De Heremiet", "Het Rad van Fortuin", "Kracht", "De Gehangene", "De Dood", "Matigheid", "De Duivel", "De Toren", "De Ster", "De Maan", "De Zon", "Het Oordeel", "De Wereld", "De Dwaas"];
ARC.pl=["", "Mag", "Kapłanka", "Cesarzowa", "Cesarz", "Kapłan", "Kochankowie", "Rydwan", "Sprawiedliwość", "Eremita", "Koło Fortuny", "Siła", "Wisielec", "Śmierć", "Umiarkowanie", "Diabeł", "Wieża", "Gwiazda", "Księżyc", "Słońce", "Sąd Ostateczny", "Świat", "Głupiec"];
GIFT.de=["", "verwandelt Ideen in sichtbare Ergebnisse", "liest, was ungesagt bleibt", "lässt Dinge wachsen und Fülle entstehen", "baut Ordnung, auf die andere sich verlassen", "lehrt und gibt Tradition weiter", "wählt mit ganzem Herzen", "gewinnt durch Fokus und Schwung", "sieht beide Seiten und entscheidet fair", "findet Antworten in der Stille", "reitet den Wandel, statt ihn zu bekämpfen", "sanfte Kraft, die durch Geduld zähmt", "sieht die Lage aus neuem Winkel", "schließt Kapitel sauber und erneuert sich", "mischt Gegensätze zu Ruhe", "benennt Verlangen ehrlich und nutzt seine Energie", "räumt falsche Strukturen schnell weg", "stille Hoffnung, die andere inspiriert", "tiefe Intuition und lebhafte Fantasie", "Wärme, Klarheit, gesehen werden", "hört den Ruf und antwortet", "vollendet Zyklen, überall zu Hause", "Anfängerenergie, vertraut dem Sprung"];
GIFT.fr=["", "transforme les idées en résultats visibles", "lit ce qui n'est pas dit", "fait grandir et prospérer", "construit un ordre fiable", "enseigne et transmet la tradition", "choisit de tout son cœur", "gagne par le focus et l'élan", "voit les deux côtés et tranche juste", "trouve des réponses dans la solitude", "épouse le changement au lieu de le combattre", "force douce qui apprivoise par la patience", "voit la situation sous un autre angle", "ferme les chapitres et se renouvelle", "mélange les opposés en calme", "nomme le désir et utilise son énergie", "démolit vite les fausses structures", "espoir serein qui inspire", "intuition profonde, imagination vive", "chaleur, clarté, être vu", "entend l'appel et y répond", "achève les cycles, chez soi partout", "énergie de débutant, confiance dans le saut"];
GIFT.it=["", "trasforma le idee in risultati visibili", "legge ciò che non viene detto", "fa crescere e prosperare", "costruisce un ordine affidabile", "insegna e trasmette la tradizione", "sceglie con tutto il cuore", "vince con focus e slancio", "vede entrambi i lati e decide con giustizia", "trova risposte nella solitudine", "cavalca il cambiamento invece di combatterlo", "forza gentile che doma con pazienza", "vede la situazione da un'altra angolazione", "chiude i capitoli e si rinnova", "mescola gli opposti in calma", "nomina il desiderio e ne usa l'energia", "abbatte in fretta le false strutture", "speranza serena che ispira", "intuizione profonda, immaginazione viva", "calore, chiarezza, essere visto", "sente la chiamata e risponde", "completa i cicli, a casa ovunque", "energia da principiante, fiducia nel salto"];
GIFT.nl=["", "zet ideeën om in zichtbare resultaten", "leest wat onuitgesproken blijft", "laat dingen groeien en bloeien", "bouwt orde waar anderen op kunnen bouwen", "onderwijst en geeft traditie door", "kiest met het hele hart", "wint door focus en momentum", "ziet beide kanten en beslist eerlijk", "vindt antwoorden in stilte", "rijdt mee met verandering in plaats van ertegen te vechten", "zachte kracht die temt met geduld", "ziet de situatie vanuit een nieuwe hoek", "sluit hoofdstukken schoon af en vernieuwt", "mengt tegenpolen tot rust", "benoemt verlangen eerlijk en gebruikt de energie", "ruimt valse structuren snel op", "stille hoop die anderen inspireert", "diepe intuïtie en levendige verbeelding", "warmte, helderheid, gezien worden", "hoort de roep en antwoordt", "rondt cycli af, overal thuis", "beginnersenergie, vertrouwt de sprong"];
GIFT.pl=["", "zamienia pomysły w widoczne efekty", "czyta to, co niewypowiedziane", "sprawia, że rzeczy rosną i kwitną", "buduje porządek, na którym inni mogą polegać", "uczy i przekazuje tradycję", "wybiera całym sercem", "wygrywa skupieniem i impetem", "widzi obie strony i rozstrzyga sprawiedliwie", "znajduje odpowiedzi w samotności", "płynie ze zmianą zamiast z nią walczyć", "łagodna siła, która oswaja cierpliwością", "widzi sytuację pod nowym kątem", "czysto zamyka rozdziały i odnawia się", "miesza przeciwieństwa w spokój", "nazywa pragnienie wprost i używa jego energii", "szybko burzy fałszywe struktury", "cicha nadzieja, która inspiruje innych", "głęboka intuicja i żywa wyobraźnia", "ciepło, jasność, bycie widzianym", "słyszy wezwanie i odpowiada", "domyka cykle, wszędzie u siebie", "energia początkującego, ufa skokowi"];
SHADOW.de=["", "verzettelte Tricks, reden statt tun", "zu lange gehütete Geheimnisse, kalter Rückzug", "zu viel geben, Komfort, der Wachstum erstickt", "Kontrolle um der Kontrolle willen, Starrheit", "Dogma, nach fremden Regeln leben", "Unentschlossenheit, es allen recht machen", "drücken bis zum Burnout", "Punktestand führen, hartes Selbsturteil", "Isolation, die nicht mehr erholt", "auf Glück warten statt sich zu bewegen", "Wut unterdrücken, bis sie durchsickert", "Märtyrertum, auf Rettung warten", "festhalten an dem, was vorbei ist", "gefälliges Gleichgewicht, nie wählen", "Abhängigkeitsschleifen, Scham über Wünsche", "Chaos als Gewohnheit, Brücken verbrennen", "Hoffnung ohne Handeln, sich unsichtbar fühlen", "Angst, Furcht mit Intuition verwechseln", "Ego-Glanz, Applaus brauchen", "Selbstzweifel, der den Ruf verstummen lässt", "nie fertig werden, Unruhe", "Leichtsinn als Freiheit verkleidet"];
SHADOW.fr=["", "astuces dispersées, parler au lieu d'agir", "secrets gardés trop longtemps, retrait froid", "trop donner, confort qui étouffe la croissance", "contrôle pour le contrôle, rigidité", "dogme, vivre selon les règles des autres", "indécision, plaire à tout le monde", "pousser jusqu'à l'épuisement", "tenir les comptes, auto-jugement dur", "isolement qui ne restaure plus", "attendre la chance au lieu de bouger", "réprimer la colère jusqu'à ce qu'elle fuie", "martyre, attendre d'être sauvé", "s'accrocher à ce qui est terminé", "équilibre complaisant, ne jamais choisir", "boucles de dépendance, honte de désirer", "chaos comme habitude, brûler les ponts", "espoir sans action, se sentir invisible", "anxiété, confondre peur et intuition", "égo qui éblouit, besoin d'applaudissements", "doute qui étouffe l'appel", "ne jamais terminer, agitation", "imprudence déguisée en liberté"];
SHADOW.it=["", "trucchi dispersi, parlare invece di fare", "segreti tenuti troppo a lungo, freddezza", "dare troppo, comfort che soffoca la crescita", "controllo per il controllo, rigidità", "dogma, vivere con le regole altrui", "indecisione, accontentare tutti", "spingere fino all'esaurimento", "tenere i conti, duro autogiudizio", "isolamento che non ristora più", "aspettare la fortuna invece di muoversi", "reprimere la rabbia finché trapela", "martirio, aspettare di essere salvato", "aggrapparsi a ciò che è finito", "equilibrio compiacente, mai scegliere", "cicli di dipendenza, vergogna di desiderare", "caos come abitudine, bruciare i ponti", "speranza senza azione, sentirsi invisibile", "ansia, confondere paura e intuizione", "ego che abbaglia, bisogno di applausi", "dubbio che spegne la chiamata", "mai finire, inquietudine", "imprudenza travestita da libertà"];
SHADOW.nl=["", "verspreide trucs, praten in plaats van doen", "te lang bewaarde geheimen, koude terugtrekking", "te veel geven, comfort dat groei verstikt", "controle om de controle, starheid", "dogma, leven volgens andermans regels", "besluiteloosheid, iedereen tevreden stellen", "duwen tot burn-out", "score bijhouden, hard zelfoordeel", "isolatie die niet meer herstelt", "wachten op geluk in plaats van bewegen", "woede onderdrukken tot ze lekt", "martelaarschap, wachten op redding", "vasthouden aan wat voorbij is", "behagend evenwicht, nooit kiezen", "verslavingslussen, schaamte over verlangen", "chaos als gewoonte, bruggen verbranden", "hoop zonder actie, je onzichtbaar voelen", "angst, vrees verwarren met intuïtie", "ego-glans, applaus nodig hebben", "zelftwijfel die de roep dempt", "nooit afmaken, rusteloosheid", "roekeloosheid vermomd als vrijheid"];
SHADOW.pl=["", "rozproszone sztuczki, mówienie zamiast działania", "zbyt długo skrywane sekrety, chłodne wycofanie", "dawanie za dużo, komfort tłumiący wzrost", "kontrola dla kontroli, sztywność", "dogmat, życie według cudzych reguł", "niezdecydowanie, dogadzanie wszystkim", "napieranie aż do wypalenia", "prowadzenie rachunków, surowy samoosąd", "izolacja, która już nie regeneruje", "czekanie na szczęście zamiast ruchu", "tłumienie gniewu, aż przecieknie", "męczeństwo, czekanie na ratunek", "trzymanie się tego, co minęło", "uległa równowaga, nigdy nie wybierać", "pętle uzależnień, wstyd z powodu pragnień", "chaos jako nawyk, palenie mostów", "nadzieja bez działania, poczucie niewidzialności", "lęk, mylenie strachu z intuicją", "blask ego, potrzeba oklasków", "zwątpienie, które zagłusza wezwanie", "nigdy nie kończyć, niepokój", "lekkomyślność przebrana za wolność"];
L.de={"center": "Zentrum — Seelenkomfort", "heart": "Herz — Liebeslinie", "money": "Geldlinie", "tail": "Karmischer Schweif", "portrait": "Porträt (Tag)", "talent": "Talent (Monat)", "resource": "Ressource (Jahr)", "task": "Lebensaufgabe (unten)", "gift": "Im Fluss", "shadow": "Achtung", "your": "Deine Matrix", "combined": "Kombinierte Matrix", "person": "Person", "shared": "Gemeinsames Zentrum", "heartPair": "Herzpaar", "moneyPair": "Geldpaar", "tailPair": "Karmische Schweife", "read": "Gesamten Leitfaden lesen", "invalid": "Bitte gib ein gültiges Geburtsdatum ein."};
L.fr={"center": "Centre — confort de l'âme", "heart": "Cœur — ligne de l'amour", "money": "Ligne de l'argent", "tail": "Queue karmique", "portrait": "Portrait (jour)", "talent": "Talent (mois)", "resource": "Ressource (année)", "task": "Tâche de vie (bas)", "gift": "En flux", "shadow": "Point de vigilance", "your": "Ta matrice", "combined": "Matrice combinée", "person": "Personne", "shared": "Centre partagé", "heartPair": "Paire de cœurs", "moneyPair": "Paire d'argent", "tailPair": "Queues karmiques", "read": "Lire le guide complet", "invalid": "Saisis une date de naissance valide."};
L.it={"center": "Centro — comfort dell'anima", "heart": "Cuore — linea dell'amore", "money": "Linea del denaro", "tail": "Coda karmica", "portrait": "Ritratto (giorno)", "talent": "Talento (mese)", "resource": "Risorsa (anno)", "task": "Compito di vita (base)", "gift": "In flusso", "shadow": "Punto di attenzione", "your": "La tua matrice", "combined": "Matrice combinata", "person": "Persona", "shared": "Centro condiviso", "heartPair": "Coppia di cuori", "moneyPair": "Coppia di denaro", "tailPair": "Code karmiche", "read": "Leggi la guida completa", "invalid": "Inserisci una data di nascita valida."};
L.nl={"center": "Centrum — zielscomfort", "heart": "Hart — liefdeslijn", "money": "Geldlijn", "tail": "Karmische staart", "portrait": "Portret (dag)", "talent": "Talent (maand)", "resource": "Hulpbron (jaar)", "task": "Levenstaak (onder)", "gift": "In stroom", "shadow": "Let op", "your": "Jouw matrix", "combined": "Gecombineerde matrix", "person": "Persoon", "shared": "Gedeeld centrum", "heartPair": "Hartpaar", "moneyPair": "Geldpaar", "tailPair": "Karmische staarten", "read": "Lees de volledige gids", "invalid": "Voer een geldige geboortedatum in."};
L.pl={"center": "Centrum — komfort duszy", "heart": "Serce — linia miłości", "money": "Linia pieniędzy", "tail": "Ogon karmiczny", "portrait": "Portret (dzień)", "talent": "Talent (miesiąc)", "resource": "Zasób (rok)", "task": "Zadanie życiowe (dół)", "gift": "W przepływie", "shadow": "Uwaga", "your": "Twoja matryca", "combined": "Matryca połączona", "person": "Osoba", "shared": "Wspólne centrum", "heartPair": "Para serc", "moneyPair": "Para pieniędzy", "tailPair": "Ogony karmiczne", "read": "Przeczytaj cały przewodnik", "invalid": "Podaj prawidłową datę urodzenia."};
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

/* Arcana calculator: personal arcana + 2027 year arcana r(r(day)+month+11) */
var AL={
en:{personal:"Your personal arcana (birth day)",talent:"Talent arcana (birth month)",center:"Center arcana (soul comfort)",year:"Your 2027 arcana",collective:"2027 collective arcana: 11 · Strength — soft power for everyone",formula:"Formula: reduce(birth day) + birth month + 11 (2+0+2+7), reduced to 1–22.",timeline:"Your next ten year-arcanas",months:"2027 month-by-month preview",monthNote:"Monthly preview = your 2027 arcana + calendar month, reduced. A theme to reflect on, not a forecast.",yearGift:"2027 in flow",deep:"Want the deep written reading?"},
es:{personal:"Tu arcano personal (día de nacimiento)",talent:"Arcano de talento (mes)",center:"Arcano central (comodidad del alma)",year:"Tu arcano de 2027",collective:"Arcano colectivo 2027: 11 · La Fuerza — poder suave para todos",formula:"Fórmula: reducir(día) + mes + 11 (2+0+2+7), reducido a 1–22.",timeline:"Tus próximos diez arcanos anuales",months:"Vista previa mes a mes de 2027",monthNote:"Vista mensual = tu arcano de 2027 + mes del calendario, reducido. Un tema para reflexionar, no una predicción.",yearGift:"2027 en flujo",deep:"¿Quieres la lectura profunda por escrito?"},
pt:{personal:"Seu arcano pessoal (dia de nascimento)",talent:"Arcano de talento (mês)",center:"Arcano central (conforto da alma)",year:"Seu arcano de 2027",collective:"Arcano coletivo de 2027: 11 · A Força — poder suave para todos",formula:"Fórmula: reduzir(dia) + mês + 11 (2+0+2+7), reduzido a 1–22.",timeline:"Seus próximos dez arcanos anuais",months:"Prévia mês a mês de 2027",monthNote:"Prévia mensal = seu arcano de 2027 + mês do calendário, reduzido. Um tema para refletir, não uma previsão.",yearGift:"2027 em fluxo",deep:"Quer a leitura profunda por escrito?"}};
function yearArcana(d,m,year){var ys=String(year).split("").reduce(function(a,c){return a+ +c;},0);return r(r(d)+m+r(ys));}
document.querySelectorAll("form[data-arcana]").forEach(function(form){
 var lang=form.getAttribute("data-arcana")||"en"; if(!AL[lang])lang="en";
 form.addEventListener("submit",function(ev){
  ev.preventDefault();
  var out=document.getElementById(form.getAttribute("data-out"));
  var d1=readDate(form,"d1");
  if(!d1){out.innerHTML='<p class="mx-err">'+L[lang].invalid+'</p>';return;}
  var c=calc(d1[0],d1[1],d1[2]), ya=yearArcana(d1[2],d1[1],2027), t=AL[lang];
  var tl=""; for(var y=2027;y<=2036;y++){var n=yearArcana(d1[2],d1[1],y);tl+='<span>'+y+': <b>'+n+' '+ARC[lang][n]+'</b></span>';}
  var MN={en:["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],es:["ene","feb","mar","abr","may","jun","jul","ago","sep","oct","nov","dic"],pt:["jan","fev","mar","abr","mai","jun","jul","ago","set","out","nov","dez"]}[lang];
  var mo=""; for(var mm=1;mm<=12;mm++){var mn=r(ya+mm);mo+='<span>'+MN[mm-1]+': <b>'+mn+' '+ARC[lang][mn]+'</b></span>';}
  out.innerHTML='<div class="mx-read"><h3>'+t.year+': '+ya+' · '+ARC[lang][ya]+'</h3>'
   +'<p><b>'+t.yearGift+':</b> '+GIFT[lang][ya]+'.</p><p><b>'+L[lang].shadow+':</b> '+SHADOW[lang][ya]+'.</p>'
   +'<p class="fine">'+t.collective+'<br>'+t.formula+'</p></div>'
   +card(lang,t.personal,c.A)+card(lang,t.talent,c.B)+card(lang,t.center,c.E)
   +'<h3>'+t.months+'</h3><div class="mx-facts">'+mo+'</div><p class="fine">'+t.monthNote+'</p>'
   +'<h3>'+t.timeline+'</h3><div class="mx-facts">'+tl+'</div>';
  out.scrollIntoView({behavior:"smooth",block:"start"});
 });
 var ex=form.querySelector("[data-example]");
 if(ex)ex.addEventListener("click",function(){setDate(form,"d1",ex.getAttribute("data-example"));form.requestSubmit();});
});
/* Karmic tail calculator: tail = [r(D+E), r(D+r(D+E)), D], same calc() as the matrix pages */
document.querySelectorAll("form[data-karmic]").forEach(function(form){
 var lang=form.getAttribute("data-karmic")||"en"; if(!ARC[lang])lang="en";
 form.addEventListener("submit",function(ev){
  ev.preventDefault();
  var out=document.getElementById(form.getAttribute("data-out"));
  var d1=readDate(form,"d1");
  if(!d1){out.innerHTML='<p class="mx-err">'+L[lang].invalid+'</p>';return;}
  var c=calc(d1[0],d1[1],d1[2]), t=c.tail;
  var POS=[
   ["1 · Near the center — the pattern as you meet it","This is the doorway of the loop: the energy you notice first when the pattern starts running, in a relationship, a job or a spending habit. It is also the easiest of the three to catch in real time."],
   ["2 · The hinge — what keeps it looping","The middle number is the mechanism. It explains why knowing about the pattern has not, by itself, stopped it: this is the move you make that quietly resets the loop."],
   ["3 · The tip — the root theme (your life-task number)","The last number is always your life-task number, the bottom point of the whole chart. Read it as the underlying theme the loop is built on, not as a verdict. It changes slowest, and only through practice, not insight alone."]];
  var cards=t.map(function(n,i){
   return '<div class="mx-read"><h3>'+POS[i][0]+': '+n+' · '+ARC[lang][n]+'</h3><p>'+POS[i][1]+'</p>'
    +'<p><b>'+L[lang].gift+':</b> '+GIFT[lang][n]+'.</p><p><b>'+L[lang].shadow+':</b> '+SHADOW[lang][n]+'.</p></div>';
  }).join("");
  out.innerHTML='<div class="mx-read"><h2>Your karmic tail: '+t.join(" – ")+'</h2>'
   +'<p>'+t.map(function(n){return n+" "+ARC[lang][n];}).join(" · ")+'</p>'
   +'<p class="fine">Check the arithmetic: portrait '+c.A+' + talent '+c.B+' + resource '+c.C+' → life task '+c.D+', center '+c.E
   +'. Near-center point = '+c.D+' + '+c.E+' reduced = '+t[0]+'; hinge = '+c.D+' + '+t[0]+' reduced = '+t[1]+'; tip = life task '+t[2]+'.</p></div>'
   +cards
   +'<div class="mx-facts"><span>'+L[lang].center+': <b>'+c.E+' '+ARC[lang][c.E]+'</b></span>'
   +'<span>'+L[lang].heart+': <b>'+c.heart+' '+ARC[lang][c.heart]+'</b></span>'
   +'<span>'+L[lang].money+': <b>'+c.money+' '+ARC[lang][c.money]+'</b></span></div>'
   +'<p class="fine">The tail is one ray of the full chart. See it in context — center, heart and money lines included — in the <a href="/matrix-of-destiny-calculator/">free Matrix of Destiny calculator</a>.</p>';
  out.scrollIntoView({behavior:"smooth",block:"start"});
 });
 var ex=form.querySelector("[data-example]");
 if(ex)ex.addEventListener("click",function(){setDate(form,"d1",ex.getAttribute("data-example"));form.requestSubmit();});
});
window.__arcanaYear=yearArcana;
window.__mxCalc=calc;
})();

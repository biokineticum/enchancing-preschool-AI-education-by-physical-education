const TRANSLATIONS = {
  en: {
    pageTitle: "EMBODY-AI | Movement Before Screens for Preschool AI Readiness",
    badgeScreenFree: "0 min screen",
    navScience: "Brain & Body",
    navEvidence: "The Evidence",
    navGames: "Home Playbook",
    navRepo: "Open Archive",
    heroPill: "PRISMA 2020 Systematic Review • Parents Field Guide",
    heroTitleHtml: "Before the screen comes the <em>living-room floor</em>.",
    heroLead:
      "Early coding apps ask 3-to-6-year-olds to sit still and tap glass. Our systematic review of 35 empirical studies (2,071 children across 17 countries) reveals a better path: whole-body physical play builds stronger algorithmic thinking, focus, and self-regulation—with zero screen time.",
    heroCtaGames: "Play 5 Screen-Free Games",
    heroCtaRepo: "Inspect Full Research",
    figLeft: "FIG. 01 — BODY SYNTONICITY",
    figRight: "TAPE + MOVEMENT = CODE",
    statStudies: "Empirical studies included (17 countries)",
    statKids: "Preschool children (ages 3–6)",
    statKappa: "Dual-reviewer agreement (492 screened)",
    statScreens: "Instructional screen time required",
    scienceTitle: "Why Real Movement Beats Tablets for Ages 3–6",
    scienceSub:
      "Global pediatric guidelines (WHO, AAP) urge limiting sedentary screens for young children. Developmental neuroscience explains why physical education is actually the ideal gateway to future AI literacy.",
    mech1Kicker: "Mechanism A • Papert (1980)",
    mech1Title: 'Your Child Is the "Human Robot"',
    mech1Text:
      'Preschoolers grasp "step forward," "turn 90°," and "fix a mistake" when their own body executes the steps on the floor—long before abstract 2D screen arrows make sense.',
    mech2Kicker: "Mechanism B • Wilson (2002) & Cowan (2001)",
    mech2Title: "Freeing Young Working Memory",
    mech2Text:
      "Young children hold only ~2±1 items in working memory at once. Tape grids, hoops, and paper cards act as external memory, eliminating tablet menu clutter.",
    mech3Kicker: "Mechanism C • Diamond (2000, 2012)",
    mech3Title: "Prefrontal–Cerebellar Coupling",
    mech3Text:
      "Balancing, jumping, and stopping on a cue co-activate the cerebellum and prefrontal cortex—the exact brain network responsible for focus and impulse control.",
    mechNotes: [
      "Body Syntonicity: The child projects their own body onto the algorithm. Stepping onto the wrong tile feels like a physical mismatch—instant, joyful debugging.",
      "Cognitive Offloading: Instead of holding 4 steps inside a tiny working memory buffer, the taped floor squares hold the program state externally.",
      "Neurodevelopmental Coupling: Non-automated agility and stop-go games co-activate the neocerebellum and dorsolateral prefrontal cortex."
    ],
    svgLoopLabels: [
      "PROPRIOCEPTIVE FEEDBACK LOOP",
      "SPATIAL MEMORY OFFLOADING",
      "PREFRONTAL–CEREBELLAR AXIS"
    ],
    evidenceTitle: "What Our PRISMA 2020 Review Found",
    evidenceSub:
      "Across 4 databases (PubMed, Europe PMC, OpenAlex, arXiv/bioRxiv), embodied physical interventions consistently outperformed sedentary screen-based instruction across core readiness skills.",
    plotTitle: "Effect Size Advantage (Cohen's d): Movement vs. Sedentary Controls",
    plotSub:
      "Horizontal ranges show observed standardized mean differences across the 35 included studies (d = 0.50 moderate, d ≥ 0.80 large).",
    plotRow1: "Inhibitory Control",
    plotRow2: "Sequencing & Planning",
    plotRow3: "Spatial & Memory",
    gapTitle: "The Crucial Research Gap",
    gapText:
      "While physical movement clearly boosts computational thinking and executive control, almost no existing studies directly connect gym or playroom movement to core AI concepts—such as how sensors perceive the world, how features are classified, or how feedback shapes decisions. That is why we designed the open-source EMBODY-AI curriculum and RCT protocols.",
    gapBadge: "BRIDGE: KINESIOLOGY × EARLY AI LITERACY",
    gamesTitle: "5 Screen-Free Games You Can Play at Home Today",
    gamesSub:
      "Adapted directly from the EMBODY-AI curriculum. All you need is painter's tape, a few cushions or hoops, and 15 minutes of active play.",
    fAll: "All (5)",
    fYoung: "Ages 3–4",
    fOlder: "Ages 5–6",
    fAI: "AI Concepts",
    plannerPill: "Parent Quick-Setup Preview (0 Screens for Child)",
    plannerTitle: "Test a 4×4 Living-Room Tape Route",
    plannerDesc:
      'Build a quick route below to preview how your child acts as the "Human Robot" on a painter\'s-tape floor grid, avoiding the pillow obstacle to reach the teddy bear!',
    btnFwd: "+ Step Forward",
    btnRight: "↻ Turn 90° R",
    btnLeft: "↺ Turn 90° L",
    btnRun: "▶ Run Steps",
    btnReset: "Reset",
    tapeEmpty: "Tap buttons above to build a 3–6 step route...",
    statusReady: "Facing North (↑) on Start. Try reaching the Teddy Bear!",
    statusGoal: "Goal reached! Your Human Robot solved the route!",
    statusCrash: "Oops—bumped the pillow! That's a bug—swap a step and try again.",
    statusMiss: "Almost there! Add or adjust steps to reach the Teddy Bear.",
    repoTitle: "Full Data, Protocol & Curriculum on GitHub",
    repoSub:
      "Everything in this project is openly shared for parents, teachers, and researchers to verify, adapt, and test.",
    doc1Title: "Full PRISMA 2020 Review",
    doc1Desc: "15,600+ word systematic review manuscript, effect sizes, and research gap analysis.",
    doc2Title: "EMBODY-AI (24 Lesson Plans)",
    doc2Desc: "Complete 12-week, 100% screen-free preschool physical education lesson manual.",
    doc3Title: "International Cluster-RCT Protocol",
    doc3Desc: "5-arm Cluster-RCT protocol compliant with SPIRIT 2013 & CONSORT 2010.",
    doc4Title: "Polish Preschool Protocol (EMBODY-AI-PL)",
    doc4Desc: "Realistic 3-arm Cluster-RCT adapted for Polish public kindergartens.",
    doc5Title: "PRISMA Flow & Rayyan Audit",
    doc5Desc: "Transparent screening audit of all 492 candidate studies (κ = 0.8341).",
    doc6Title: "35-Study Evidence Matrix",
    doc6Desc: "Structured 30-variable dataset covering all 2,071 preschool participants.",
    footerText:
      "Open-Science Initiative • biokineticum/enchancing-preschool-AI-education-by-physical-education • GitHub Pages"
  },
  pl: {
    pageTitle: "EMBODY-AI | Ruch zamiast ekranów w przygotowaniu przedszkolaka do AI",
    badgeScreenFree: "0 min ekranu",
    navScience: "Mózg i Ruch",
    navEvidence: "Wyniki Badań",
    navGames: "Zabawy w Domu",
    navRepo: "Otwarte Dane",
    heroPill: "Przegląd systematyczny PRISMA 2020 • Poradnik dla Rodziców",
    heroTitleHtml: "Zanim pojawi się ekran, jest <em>podłoga w salonie</em>.",
    heroLead:
      "Większość aplikacji do nauki kodowania sadza 3–6-latki przed tabletem. Nasz przegląd systematyczny 35 badań empirycznych (2 071 dzieci z 17 krajów) pokazuje lepszą drogę: ruch całego ciała silniej rozwija myślenie algorytmiczne, koncentrację i samokontrolę — bez minuty czasu ekranowego.",
    heroCtaGames: "5 zabaw bez ekranów",
    heroCtaRepo: "Zobacz pełne badania",
    figLeft: "RYS. 01 — BODY SYNTONICITY",
    figRight: "TAŚMA + RUCH = KOD",
    statStudies: "Włączonych badań empirycznych (17 krajów)",
    statKids: "Dzieci w wieku przedszkolnym (3–6 lat)",
    statKappa: "Zgodność 2 niezależnych sędziów (492 prace)",
    statScreens: "Wymaganego czasu przed ekranem",
    scienceTitle: "Dlaczego prawdziwy ruch wygrywa z tabletem w wieku 3–6 lat",
    scienceSub:
      "Wytyczne pediatryczne (WHO, AAP) zalecają ograniczanie ekranów u małych dzieci. Neurobiologia rozwoju wyjaśnia, dlaczego to właśnie zajęcia ruchowe i WF są naturalną bramą do kompetencji AI.",
    mech1Kicker: "Mechanizm A • Papert (1980)",
    mech1Title: 'Dziecko jako „Człowiek-Robot”',
    mech1Text:
      "Przedszkolak rozumie „krok w przód”, „obrót o 90°” i „poprawę błędu” wtedy, gdy wykonuje je własnym ciałem na podłodze — zanim jeszcze zrozumie abstrakcyjne strzałki 2D na ekranie.",
    mech2Kicker: "Mechanizm B • Wilson (2002) i Cowan (2001)",
    mech2Title: "Odciążenie młodej pamięci roboczej",
    mech2Text:
      "Małe dziecko mieści w pamięci roboczej tylko ok. 2±1 elementy naraz. Siatka z taśmy, obręcze i papierowe karty działają jak zewnętrzna pamięć, bez zbędnych rozpraszaczy interfejsu.",
    mech3Kicker: "Mechanizm C • Diamond (2000, 2012)",
    mech3Title: "Sprzężenie przedczołowo-móżdżkowe",
    mech3Text:
      "Równowaga, skoki i zatrzymanie na sygnał aktywują wspólną sieć móżdżku i kory przedczołowej — ten sam układ, który odpowiada za skupienie i hamowanie impulsów.",
    mechNotes: [
      "Body Syntonicity: Dziecko rzutuje własne ciało na algorytm. Wejście na złe pole odczuwane jest ciałem — to natychmiastowe, bezstresowe debugowanie.",
      "Odciążenie poznawcze: Zamiast trzymać 4 kroki w małej pamięci roboczej dziecka, wyklejone pola na podłodze przechowują stan programu na zewnątrz.",
      "Sprzężenie mózg–ruch: Nieautomatyczna zwinność i gry typu stop-start współaktywują móżdżek oraz grzbietowo-boczną korę przedczołową."
    ],
    svgLoopLabels: [
      "PĘTLA PROPRIOCEPTYWNA",
      "ODCIĄŻENIE PAMIĘCI PRZESTRZENNEJ",
      "OŚ PRZEDCZOŁOWO-MÓŻDŻKOWA"
    ],
    evidenceTitle: "Co wykazał nasz przegląd PRISMA 2020",
    evidenceSub:
      "W 4 bazach naukowych (PubMed, Europe PMC, OpenAlex, arXiv/bioRxiv) interwencje ruchowe regularnie przewyższały naukę siedzącą przed ekranem.",
    plotTitle: "Przewaga ruchu nad kontrolą siedzącą (wielkość efektu d Cohena)",
    plotSub:
      "Zakresy pokazują standaryzowane różnice średnich w 35 badaniach (d = 0,50 efekt umiarkowany, d ≥ 0,80 efekt duży).",
    plotRow1: "Kontrola hamowania",
    plotRow2: "Sekwencje i planowanie",
    plotRow3: "Przestrzeń i pamięć",
    gapTitle: "Kluczowa luka badawcza",
    gapText:
      "Choć ruch wyraźnie wzmacnia myślenie komputacyjne i funkcje wykonawcze, niemal żadne dotychczasowe badania nie łączą wychowania fizycznego bezpośrednio z pojęciami AI — takimi jak działanie sensorów, klasyfikacja cech czy uczenie przez informację zwrotną. Dlatego stworzyliśmy otwarty program EMBODY-AI oraz protokoły badań RCT.",
    gapBadge: "MOST: KINEZJOLOGIA × WCZESNA EDUKACJA AI",
    gamesTitle: "5 bezekranowych zabaw, w które zagracie w domu już dziś",
    gamesSub:
      "Zaadaptowane bezpośrednio z programu EMBODY-AI. Potrzebujesz tylko taśmy malarskiej, kilku poduszek lub zabawek i 15 minut wspólnego ruchu.",
    fAll: "Wszystkie (5)",
    fYoung: "Wiek 3–4 lata",
    fOlder: "Wiek 5–6 lat",
    fAI: "Koncepcje AI",
    plannerPill: "Podgląd dla rodzica (0 ekranów dla dziecka)",
    plannerTitle: "Przetestuj trasę na siatce 4×4 z taśmy",
    plannerDesc:
      "Ułóż poniżej krótką trasę, aby zobaczyć, jak dziecko jako „Człowiek-Robot” omija poduszkę na podłodze w salonie i dociera do misia!",
    btnFwd: "+ Krok w przód",
    btnRight: "↻ Obrót 90° P",
    btnLeft: "↺ Obrót 90° L",
    btnRun: "▶ Uruchom kroki",
    btnReset: "Reset",
    tapeEmpty: "Klikaj przyciski powyżej, by ułożyć trasę 3–6 kroków...",
    statusReady: "Stoimy na Starcie przodem w górę (↑). Dotrzyj do Misia!",
    statusGoal: "Cel osiągnięty! Twój Człowiek-Robot rozwiązał trasę!",
    statusCrash: "Ups — wejście na poduszkę! To właśnie błąd (bug) — popraw krok.",
    statusMiss: "Prawie! Dodaj lub zmień kroki, by dotrzeć do Misia.",
    repoTitle: "Pełne dane, protokoły i scenariusze na GitHubie",
    repoSub:
      "Cały dorobek projektu jest jawnie udostępniony dla rodziców, nauczycieli i badaczy.",
    doc1Title: "Pełna synteza PRISMA 2020 (EN)",
    doc1Desc: "Kompletny artykuł przeglądowy (>15 600 słów), wielkości efektów i analiza luki badawczej.",
    doc2Title: "Program EMBODY-AI (24 lekcje, EN)",
    doc2Desc: "12-tygodniowy, w 100% bezekranowy podręcznik zajęć WF dla przedszkoli.",
    doc3Title: "Międzynarodowy protokół RCT (EN)",
    doc3Desc: "5-ramienne badanie klastrowe zgodne ze standardami SPIRIT 2013 i CONSORT 2010.",
    doc4Title: "Polski protokół badania (EMBODY-AI-PL)",
    doc4Desc: "Realistyczne 3-ramienne badanie RCT dopasowane do polskich przedszkoli publicznych.",
    doc5Title: "Diagram PRISMA i sędziowanie Rayyan",
    doc5Desc: "Przejrzysty zapis selekcji 492 prac przez 2 niezależnych sędziów (κ = 0,8341).",
    doc6Title: "Matryca 35 badań (30 zmiennych)",
    doc6Desc: "Ustrukturyzowany zbiór danych obejmujący 2 071 badanych przedszkolaków.",
    footerText:
      "Inicjatywa Open-Science • biokineticum/enchancing-preschool-AI-education-by-physical-education • GitHub Pages"
  }
};

const GAMES = [
  {
    id: 1,
    tags: ["3-4", "5-6"],
    en: {
      title: "Human Robot on the Tape Grid",
      age: "Ages 3–6 • Sequencing",
      steps: [
        "Tape a 4×4 grid on the floor; place a toy at the finish.",
        "Parent is the Programmer; child stands on Start as the Human Robot.",
        "1 step = 1 command. Pivot the whole body 90° to turn!",
        "Swap roles so your child programs your steps."
      ],
      why: "Builds Body Syntonicity—children feel left/right turns through their own shoulders."
    },
    pl: {
      title: "Człowiek-Robot na siatce z taśmy",
      age: "3–6 lat • Sekwencje",
      steps: [
        "Wyklej taśmą malarską siatkę 4×4 na podłodze; na mecie połóż zabawkę.",
        "Rodzic jest Programistą, a dziecko staje na Starcie jako Człowiek-Robot.",
        "1 krok = 1 komenda. Obrót to skręt całego ciała o 90°!",
        "Zamieńcie się rolami — niech dziecko zaprogramuje Twoje ruchy."
      ],
      why: "Rozwija Body Syntonicity — dziecko czuje skręty w przestrzeni własnym ciałem."
    }
  },
  {
    id: 2,
    tags: ["3-4", "5-6"],
    en: {
      title: "Bug Hunt! (Spot the Mistake)",
      age: "Ages 3–6 • Debugging",
      steps: [
        "Lay out 4 paper arrow cards leading toward a cushion obstacle on purpose.",
        "Child walks the cards step-by-step until they softly reach the cushion.",
        'Ask: "Which card sent you into the pillow? Swap it to fix the bug!"',
        "Child swaps the wrong card and re-runs the route."
      ],
      why: "Turns coding errors into a joyful physical 'aha!' moment with zero frustration."
    },
    pl: {
      title: "Polowanie na Błędy (Debugging)",
      age: "3–6 lat • Naprawa błędów",
      steps: [
        "Ułóż 4 karty ze strzałkami tak, by celowo prowadziły na poduszkę-przeszkodę.",
        "Dziecko idzie dokładnie według kart aż do poduszki.",
        "Zapytaj: „Która karta wysłała Cię na poduszkę? Zamień ją, by naprawić błąd!”",
        "Dziecko wymienia kartę i jeszcze raz przechodzi trasę."
      ],
      why: "Zamienia błąd w radosne fizyczne odkrycie bez frustracji i ekranu."
    }
  },
  {
    id: 3,
    tags: ["3-4", "5-6"],
    en: {
      title: "Hoop-Hop Loops",
      age: "Ages 3–6 • Loops",
      steps: [
        "Place 3 hoops (or flat cushions) in a row.",
        'Create a repeating pattern: "Jump + Clap" inside each hoop.',
        'Ask: "Instead of saying Jump-Clap 3 times, let\'s use a ×3 Loop card!"',
        "Child executes the loop rhythmically, counting 1, 2, 3!"
      ],
      why: "Rhythmic gross-motor repetition anchors computational loops in muscle memory."
    },
    pl: {
      title: "Pętle w obręczach (Hoop-Hop)",
      age: "3–6 lat • Pętle",
      steps: [
        "Rozłóż w rzędzie 3 obręcze (lub 3 płaskie poduszki).",
        "Ustalcie powtarzalny wzór: „Skok obunóż + Klaśnięcie” w każdym kole.",
        "Zapytaj: „Zamiast mówić to 3 razy, połóżmy na początku kartę Pętla ×3!”",
        "Dziecko wykonuje sekwencję rytmicznie, licząc: 1, 2, 3!"
      ],
      why: "Rytmiczny ruch całego ciała utrwala ideę pętli w pamięci mięśniowej."
    }
  },
  {
    id: 4,
    tags: ["5-6", "ai"],
    en: {
      title: "Opposite Freeze! (IF–THEN)",
      age: "Ages 5–6 • Self-Control",
      steps: [
        "Child jogs or marches freely around the room.",
        "IF parent claps ONCE → THEN freeze like a statue.",
        "IF RED scarf → THEN jump; IF BLUE → THEN crouch low.",
        "Flip the rules ('opposite day') to challenge impulse control!"
      ],
      why: "Trains IF–THEN branching and prefrontal inhibitory control (d up to 1.49)."
    },
    pl: {
      title: "Stop na Przekór! (JEŚLI–TO)",
      age: "5–6 lat • Samokontrola",
      steps: [
        "Dziecko swobodnie maszeruje lub truchta po pokoju.",
        "JEŚLI klaśniesz RAZ → TO zamień się w posąg.",
        "JEŚLI CZERWONA chustka → TO podskocz; JEŚLI NIEBIESKA → TO kucnij.",
        "Odwróć reguły („na przekór”), aby poćwiczyć hamowanie impulsów!"
      ],
      why: "Ćwiczy logikę warunkową JEŚLI–TO i korę przedczołową (d nawet do 1,49)."
    }
  },
  {
    id: 5,
    tags: ["5-6", "ai"],
    en: {
      title: "Toy Classifier & String Boundary",
      age: "Ages 5–6 • AI Concepts",
      steps: [
        "Lay a long string across the floor to divide the room into two zones.",
        'Child runs and sorts toys into "Soft" vs. "Hard" using touch sensors.',
        "Add a tricky toy (e.g., plush with hard eyes) and adjust the string boundary!",
        'Explain: "Like AI learning from examples, we updated our decision boundary!"'
      ],
      why: "Bridges the research gap by turning ML classification into a physical relay."
    },
    pl: {
      title: "Klasyfikator Zabawek i Sznurek",
      age: "5–6 lat • Koncepcje AI",
      steps: [
        "Rozłóż na podłodze długi sznurek dzielący pokój na dwie strefy.",
        "Dziecko biega i sortuje zabawki na „Miękkie” i „Twarde” dotykiem.",
        "Dodaj podchwytliwy przykład (pluszak z twardymi oczkami) i przesuńcie sznurek!",
        "Powiedz: „Tak jak AI uczy się na przykładach, poprawiliśmy granicę decyzyjną!”"
      ],
      why: "Wypełnia lukę badawczą, zamieniając klasyfikację AI w grę ruchową."
    }
  }
];

let currentLang = "en";
let currentFilter = "all";
let currentMech = 0;

function setLanguage(lang) {
  currentLang = lang;
  document.documentElement.lang = lang;
  document.getElementById("btn-en").classList.toggle("active", lang === "en");
  document.getElementById("btn-pl").classList.toggle("active", lang === "pl");
  document.title = TRANSLATIONS[lang].pageTitle;

  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    const val = TRANSLATIONS[lang][key];
    if (!val) return;
    if (key.endsWith("Html")) el.innerHTML = val;
    else el.textContent = val;
  });

  selectMech(currentMech, document.querySelectorAll(".mech-tab")[currentMech]);
  renderGames();
  renderProgram();
  renderFloorGrid();
  try {
    localStorage.setItem("embody_ai_lang", lang);
  } catch (_) {}
}

function selectMech(idx, btn) {
  currentMech = idx;
  document.querySelectorAll(".mech-tab").forEach((t, i) => t.classList.toggle("active", i === idx));
  document.getElementById("mech-note").textContent = TRANSLATIONS[currentLang].mechNotes[idx];
  document.getElementById("svg-loop-label").textContent = TRANSLATIONS[currentLang].svgLoopLabels[idx];

  const nodes = ["node-body", "node-space", "node-brain"];
  nodes.forEach((id, i) => {
    const rect = document.querySelector(`#${id} rect`);
    if (i === idx) {
      rect.setAttribute("fill", i === 0 ? "#FAE7E1" : i === 1 ? "#FBF1DA" : "#E2F0EC");
      rect.setAttribute("stroke", i === 0 ? "#D14D28" : i === 1 ? "#DFA02A" : "#1D5B4E");
      rect.setAttribute("stroke-width", "2.5");
    } else {
      rect.setAttribute("fill", "#F7F3EB");
      rect.setAttribute("stroke", "#8E8475");
      rect.setAttribute("stroke-width", "1.5");
    }
  });
}

function filterGames(filter, btnEl) {
  currentFilter = filter;
  document.querySelectorAll(".filter-pill").forEach((b) => b.classList.remove("active"));
  if (btnEl) btnEl.classList.add("active");
  renderGames();
}

function renderGames() {
  const container = document.getElementById("games-container");
  const filtered = GAMES.filter((g) => currentFilter === "all" || g.tags.includes(currentFilter));

  container.innerHTML = filtered
    .map((g) => {
      const d = g[currentLang];
      const steps = d.steps.map((s) => `<li>${s}</li>`).join("");
      return `
        <article class="field-card">
          <div>
            <div class="fc-top">
              <span class="fc-num">CARD 0${g.id}</span>
              <span class="fc-age">${d.age}</span>
            </div>
            <h3>${d.title}</h3>
            <ol class="fc-steps">${steps}</ol>
          </div>
          <div class="fc-why">${d.why}</div>
        </article>
      `;
    })
    .join("");
}

/* Interactive 4x4 Living-Room Floor Sequencer */
let program = ["FWD", "FWD", "RIGHT", "FWD"];
let bot = { r: 3, c: 0, dir: 0, state: "ready" }; // dir: 0=N, 1=E, 2=S, 3=W
const PILLOWS = ["1,0", "2,2"];
const GOAL = { r: 1, c: 2 };
const DIR_ICONS = ["⬆️", "➡️", "⬇️", "⬅️"];

function addCmd(cmd) {
  if (program.length >= 8) return;
  program.push(cmd);
  bot = { r: 3, c: 0, dir: 0, state: "ready" };
  renderProgram();
  renderFloorGrid();
}

function resetLab() {
  program = [];
  bot = { r: 3, c: 0, dir: 0, state: "ready" };
  renderProgram();
  renderFloorGrid();
}

function renderProgram() {
  const tape = document.getElementById("program-tape");
  if (!program.length) {
    tape.innerHTML = `<span style="color:#68707A">${TRANSLATIONS[currentLang].tapeEmpty}</span>`;
  } else {
    const labels = { FWD: "↑", RIGHT: "↻90°", LEFT: "↺90°" };
    tape.innerHTML = program.map((c) => `<span class="token">${labels[c]}</span>`).join("");
  }
  const statusEl = document.getElementById("lab-status");
  if (bot.state === "goal") statusEl.textContent = TRANSLATIONS[currentLang].statusGoal;
  else if (bot.state === "crash") statusEl.textContent = TRANSLATIONS[currentLang].statusCrash;
  else if (bot.state === "miss") statusEl.textContent = TRANSLATIONS[currentLang].statusMiss;
  else statusEl.textContent = TRANSLATIONS[currentLang].statusReady;
}

function runProgram() {
  bot = { r: 3, c: 0, dir: 0, state: "ready" };
  for (const cmd of program) {
    if (cmd === "RIGHT") bot.dir = (bot.dir + 1) % 4;
    else if (cmd === "LEFT") bot.dir = (bot.dir + 3) % 4;
    else if (cmd === "FWD") {
      const nr = bot.r + (bot.dir === 0 ? -1 : bot.dir === 2 ? 1 : 0);
      const nc = bot.c + (bot.dir === 1 ? 1 : bot.dir === 3 ? -1 : 0);
      if (nr >= 0 && nr < 4 && nc >= 0 && nc < 4) {
        bot.r = nr;
        bot.c = nc;
      }
      if (PILLOWS.includes(`${bot.r},${bot.c}`)) {
        bot.state = "crash";
        break;
      }
    }
  }
  if (bot.state !== "crash") {
    bot.state = bot.r === GOAL.r && bot.c === GOAL.c ? "goal" : "miss";
  }
  renderProgram();
  renderFloorGrid();
}

function renderFloorGrid() {
  const grid = document.getElementById("floor-grid");
  let html = "";
  for (let r = 0; r < 4; r++) {
    for (let c = 0; c < 4; c++) {
      const key = `${r},${c}`;
      const isBot = bot.r === r && bot.c === c;
      const isGoal = GOAL.r === r && GOAL.c === c;
      const isPillow = PILLOWS.includes(key);
      let cls = "tile";
      let icon = "";
      if (isPillow) {
        cls += " pillow";
        icon = "🛋️";
      }
      if (isGoal) {
        cls += " goal";
        icon = "🧸";
      }
      if (isBot) {
        cls += bot.state === "crash" ? " crash" : " active-bot";
        icon = bot.state === "crash" ? "💥" : DIR_ICONS[bot.dir];
      }
      html += `<div class="${cls}">${icon}</div>`;
    }
  }
  grid.innerHTML = html;
}

(function init() {
  let saved = null;
  try {
    saved = localStorage.getItem("embody_ai_lang");
  } catch (_) {}
  const browserPl = navigator.language && navigator.language.toLowerCase().startsWith("pl");
  setLanguage(saved || (browserPl ? "pl" : "en"));
})();

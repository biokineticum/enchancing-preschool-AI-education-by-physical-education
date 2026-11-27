const TRANSLATIONS = {
  en: {
    pageTitle: "EMBODY-AI | Movement Before Screens for Preschool AI Readiness",
    badgeScreenFree: "100% Screen-Free",
    navScience: "Why Movement?",
    navEvidence: "Research Findings",
    navGames: "Games at Home",
    navRepo: "Open Science",
    heroPill: "PRISMA 2020 Systematic Review • Parents Guide",
    heroTitle: "Preparing Preschoolers for an AI World — Through Movement, Not Screens",
    heroLead:
      "Many early coding programs sit 3-to-6-year-olds in front of tablets. Our systematic review of 35 empirical studies (2,071 children) shows that real, full-body physical play builds stronger algorithmic thinking, focus, and self-control—with zero screen time.",
    heroCtaGames: "Explore 5 Home Games",
    heroCtaRepo: "Read Open Research",
    statsTitle: "Evidence at a Glance",
    statStudies: "Empirical studies included (17 countries)",
    statKids: "Preschool children (ages 3–6)",
    statKappa: "Dual-reviewer agreement (492 screened)",
    statScreens: "Instructional screen time required",
    scienceTitle: "Why Real Movement Beats Tablets for Ages 3–6",
    scienceSub:
      "Global pediatric guidelines (WHO, AAP) urge limiting sedentary screens for young children. Developmental neuroscience explains why physical education is actually the ideal gateway to future AI literacy.",
    mech1Title: '1. Your Child Is the "Human Robot"',
    mech1Text:
      'Following Seymour Papert\'s Body Syntonicity principle, preschoolers grasp "step forward," "turn 90°," and "fix a mistake" when their own body executes the steps on the floor—long before abstract 2D screen arrows make sense.',
    mech2Title: "2. Freeing Young Working Memory",
    mech2Text:
      "Young children can hold only about 2±1 items in working memory at once. Painter's tape grids, hoops, and paper arrow cards act as external memory, eliminating the clutter of tablet menus.",
    mech3Title: "3. Brain–Movement Coupling",
    mech3Text:
      "Balancing, jumping, and stopping on a cue co-activate the cerebellum and prefrontal cortex—the exact brain network responsible for focus, impulse control, and flexible problem-solving.",
    evidenceTitle: "What Our PRISMA 2020 Review Found",
    evidenceSub:
      "Across 4 databases (PubMed, Europe PMC, OpenAlex, arXiv/bioRxiv), embodied physical interventions consistently outperformed sedentary screen-based instruction across core readiness skills.",
    eff1Name: "Inhibitory Control (Self-Regulation & Focus)",
    eff1Desc:
      'Strongest gains from "IF–THEN" rule games, stop-and-go circuits, and movement inhibition challenges.',
    eff2Name: "Algorithmic Sequencing & Planning",
    eff2Desc:
      "Walking and physically planning routes on life-size floor grids outperforms tablet-only coding apps.",
    eff3Name: "Spatial Problem Solving & Working Memory",
    eff3Desc:
      "Full-body rotation and obstacle navigation strengthen mental spatial maps needed for STEM and AI.",
    gapTitle: "The Crucial Research Gap We Identified",
    gapText:
      "While physical movement clearly boosts computational thinking and executive control, almost no existing studies directly connect gym or playroom movement to core AI concepts—such as how sensors perceive the world, how features are classified, or how feedback shapes decisions. That is why we designed the open-source EMBODY-AI curriculum and RCT study protocols.",
    gamesTitle: "5 Screen-Free Games You Can Play at Home Today",
    gamesSub:
      "Adapted directly from the EMBODY-AI curriculum. All you need is masking tape, a few cushions or hoops, and 15 minutes of active play.",
    fAll: "All Games (5)",
    fYoung: "Ages 3–4",
    fOlder: "Ages 5–6",
    fAI: "AI Concepts",
    plannerPill: "Parent Quick-Setup Guide (No Screen for Child)",
    plannerTitle: "How to Tape a 4×4 Living-Room Grid in 60 Seconds",
    plannerDesc:
      "Use painter's tape on the floor to mark 16 squares (each big enough for two feet). Place a pillow as an obstacle and a favorite toy as the goal. Click the sample routes below to see how your child's body acts out a program!",
    routeBtn1: "Sample Route: 3–4 yrs",
    routeBtn2: "Sample Route: 5–6 yrs (Turn)",
    routeCap1: "Simple 3-step sequence: Forward → Forward → Forward (reach the teddy bear!).",
    routeCap2: "Route with a 90° turn around the pillow: Forward → Forward → Turn Right → Forward → Forward.",
    repoTitle: "Open Science: Full Data, Protocol & Curriculum",
    repoSub:
      "Everything in this project is openly shared on GitHub for parents, teachers, and researchers to verify, adapt, and test.",
    doc1Title: "Full PRISMA 2020 Synthesis",
    doc1Desc: "15,600+ word systematic review manuscript, effect sizes, and research gap analysis.",
    doc2Title: "EMBODY-AI Curriculum (24 Lessons)",
    doc2Desc: "Complete 12-week, 100% screen-free preschool physical education lesson manual.",
    doc3Title: "International RCT Protocol (EN)",
    doc3Desc: "5-arm Cluster-RCT protocol compliant with SPIRIT 2013 & CONSORT 2010.",
    doc4Title: "Polish Preschool Study Protocol (PL)",
    doc4Desc: "Realistic 3-arm Cluster-RCT adapted for Polish public kindergartens.",
    doc5Title: "PRISMA Flow & Rayyan Screening",
    doc5Desc: "Transparent screening audit of all 492 candidate studies (κ = 0.8341).",
    doc6Title: "35-Study Evidence Matrix",
    doc6Desc: "Structured 30-variable dataset covering all 2,071 preschool participants.",
    footerText:
      "Open-Science Initiative • biokineticum/enchancing-preschool-AI-education-by-physical-education • Built for GitHub Pages"
  },
  pl: {
    pageTitle: "EMBODY-AI | Ruch zamiast ekranów w przygotowaniu przedszkolaka do AI",
    badgeScreenFree: "100% Bez ekranów",
    navScience: "Dlaczego ruch?",
    navEvidence: "Wyniki badań",
    navGames: "Zabawy w domu",
    navRepo: "Otwarta nauka",
    heroPill: "Przegląd systematyczny PRISMA 2020 • Poradnik dla rodziców",
    heroTitle: "Jak przygotować przedszkolaka na świat AI — przez ruch, a nie przed ekranem",
    heroLead:
      "Wiele programów wczesnego kodowania sadza 3–6-latki przed tabletami. Nasz przegląd systematyczny 35 badań empirycznych (2 071 dzieci) pokazuje, że prawdziwa aktywność ruchowa całego ciała skuteczniej rozwija myślenie algorytmiczne, koncentrację i samokontrolę — bez minuty czasu ekranowego.",
    heroCtaGames: "Zobacz 5 zabaw domowych",
    heroCtaRepo: "Przeczytaj badania (Open Science)",
    statsTitle: "Dowody naukowe w pigułce",
    statStudies: "Włączonych badań empirycznych (17 krajów)",
    statKids: "Dzieci w wieku przedszkolnym (3–6 lat)",
    statKappa: "Zgodność 2 niezależnych sędziów (492 prace)",
    statScreens: "Wymaganego czasu przed ekranem",
    scienceTitle: "Dlaczego prawdziwy ruch wygrywa z tabletem w wieku 3–6 lat",
    scienceSub:
      "Wytyczne pediatryczne (WHO, AAP) zalecają ograniczanie ekranów u małych dzieci. Neurobiologia rozwoju wyjaśnia, dlaczego to właśnie zajęcia ruchowe i WF są naturalną bramą do późniejszych kompetencji AI.",
    mech1Title: '1. Dziecko jako „Człowiek-Robot”',
    mech1Text:
      "Zgodnie z zasadą Body Syntonicity Seymoura Paperta, przedszkolak rozumie „krok w przód”, „obrót o 90°” i „poprawienie błędu” wtedy, gdy wykonuje je własnym ciałem na podłodze — zanim jeszcze zrozumie abstrakcyjne strzałki na ekranie.",
    mech2Title: "2. Odciążenie młodej pamięci roboczej",
    mech2Text:
      "Małe dziecko mieści w pamięci roboczej tylko ok. 2±1 elementy naraz. Siatka z taśmy malarskiej na podłodze, obręcze i papierowe karty działają jak zewnętrzna pamięć, bez zbędnych rozpraszaczy interfejsu.",
    mech3Title: "3. Sprzężenie mózg–ruch",
    mech3Text:
      "Równowaga, skoki i zatrzymanie na sygnał aktywują wspólną sieć móżdżku i kory przedczołowej — ten sam układ, który odpowiada za skupienie, hamowanie impulsów i elastyczne rozwiązywanie problemów.",
    evidenceTitle: "Co wykazał nasz przegląd PRISMA 2020",
    evidenceSub:
      "W 4 bazach naukowych (PubMed, Europe PMC, OpenAlex, arXiv/bioRxiv) interwencje ruchowe regularnie przewyższały naukę siedzącą przed ekranem.",
    eff1Name: "Kontrola hamowania (samoregulacja i uwaga)",
    eff1Desc:
      "Najsilniejszy efekt w zabawach z regułami „JEŚLI–TO”, torach przeszkód i zadaniach typu stop-start.",
    eff2Name: "Sekwencjonowanie algorytmiczne i planowanie",
    eff2Desc:
      "Fizyczne przechodzenie i planowanie tras na podłodze daje lepsze wyniki niż aplikacje na tablet.",
    eff3Name: "Rozwiązywanie problemów przestrzennych i pamięć",
    eff3Desc:
      "Obracanie własnego ciała i omijanie przeszkód buduje mapy mentalne kluczowe w STEM i AI.",
    gapTitle: "Kluczowa luka badawcza, którą odkryliśmy",
    gapText:
      "Choć ruch wyraźnie wzmacnia myślenie komputacyjne i funkcje wykonawcze, niemal żadne dotychczasowe badania nie łączą wychowania fizycznego bezpośrednio z pojęciami AI — takimi jak działanie sensorów, klasyfikacja cech czy uczenie przez informację zwrotną. Dlatego stworzyliśmy otwarty program EMBODY-AI oraz protokoły badań RCT.",
    gamesTitle: "5 bezekranowych zabaw, w które zagracie w domu już dziś",
    gamesSub:
      "Zaadaptowane bezpośrednio z programu EMBODY-AI. Potrzebujesz tylko taśmy malarskiej, kilku poduszek lub zabawek i 15 minut wspólnego ruchu.",
    fAll: "Wszystkie zabawy (5)",
    fYoung: "Wiek 3–4 lata",
    fOlder: "Wiek 5–6 lat",
    fAI: "Koncepcje AI",
    plannerPill: "Szybki instruktaż dla rodzica (0 ekranów dla dziecka)",
    plannerTitle: "Jak wykleić siatkę 4×4 w salonie w 60 sekund",
    plannerDesc:
      "Wyklej taśmą malarską na podłodze 16 kwadratów (każdy na dwie stopy). Połóż poduszkę jako przeszkodę, a ulubionego misia jako cel. Kliknij przykładowe trasy, aby zobaczyć, jak ciało dziecka „uruchamia” program!",
    routeBtn1: "Trasa przykładowa: 3–4 lata",
    routeBtn2: "Trasa przykładowa: 5–6 lat (z obrotem)",
    routeCap1: "Prosta sekwencja 3 kroków: Naprzód → Naprzód → Naprzód (dotrzyj do misia!).",
    routeCap2: "Trasa z obrotem o 90° wokół poduszki: Naprzód → Naprzód → Obrót w prawo → Naprzód → Naprzód.",
    repoTitle: "Otwarta Nauka: Pełne dane, protokoły i program zajęć",
    repoSub:
      "Cały dorobek projektu jest jawnie udostępniony na GitHubie dla rodziców, nauczycieli i badaczy.",
    doc1Title: "Pełna synteza PRISMA 2020 (EN)",
    doc1Desc: "Kompletny artykuł przeglądowy (>15 600 słów), wielkości efektów i analiza luki badawczej.",
    doc2Title: "Program EMBODY-AI (24 lekcje, EN)",
    doc2Desc: "12-tygodniowy, w 100% bezekranowy podręcznik zajęć WF dla przedszkoli.",
    doc3Title: "Międzynarodowy protokół RCT (EN)",
    doc3Desc: "5-ramienne badanie klastrowe zgodne ze standardami SPIRIT 2013 i CONSORT 2010.",
    doc4Title: "Polski protokół badania (PL)",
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
      title: "1. Human Robot on the Tape Grid",
      age: "Ages 3–6",
      skill: "Sequencing & 90° Turning",
      steps: [
        "Tape a 4×4 grid on the living-room floor; place a toy at the finish.",
        "Parent is the Programmer; child stands on Start as the Human Robot.",
        "Say or hold up paper arrows: 1 step = 1 command. Pivot the whole body 90° to turn!",
        "Swap roles so your child programs your steps."
      ],
      tip: "Why it works: Builds Body Syntonicity—children understand left/right turns through their own shoulders, not an abstract screen."
    },
    pl: {
      title: "1. Człowiek-Robot na siatce z taśmy",
      age: "Wiek 3–6 lat",
      skill: "Sekwencje i obrót o 90°",
      steps: [
        "Wyklej taśmą malarską siatkę 4×4 na podłodze; na mecie połóż ulubioną zabawkę.",
        "Rodzic jest Programistą, a dziecko staje na Starcie jako Człowiek-Robot.",
        "Wydawaj komendy lub pokazuj papierowe strzałki: 1 skok = 1 krok. Obrót to skręt całego ciała o 90°!",
        "Zamieńcie się rolami — niech dziecko zaprogramuje Twoje ruchy."
      ],
      tip: "Dlaczego to działa: Rozwija Body Syntonicity — dziecko uczy się skrętów w przestrzeni własnym ciałem, a nie na płaskim ekranie."
    }
  },
  {
    id: 2,
    tags: ["3-4", "5-6"],
    en: {
      title: "2. Bug Hunt! (Spot the Mistake)",
      age: "Ages 3–6",
      skill: "Debugging & Error Detection",
      steps: [
        "Lay out 4 paper arrow cards leading toward a cushion obstacle on purpose.",
        "Child walks the exact cards step-by-step until they bump softly into the cushion.",
        'Ask: "Oops! Which card sent you into the pillow? Can you swap it to fix the bug?"',
        "Child swaps the wrong card and re-runs the route."
      ],
      tip: "Why it works: Turns coding errors into a joyful physical 'aha!' moment with zero frustration."
    },
    pl: {
      title: "2. Polowanie na Błędy (Debugging)",
      age: "Wiek 3–6 lat",
      skill: "Wykrywanie i naprawa błędów",
      steps: [
        "Ułóż na podłodze 4 karty ze strzałkami tak, by celowo prowadziły prosto na poduszkę-przeszkodę.",
        "Dziecko idzie dokładnie według kart, aż bezpiecznie zatrzyma się przed poduszką.",
        "Zapytaj: „Ojej! Która karta wysłała Cię na poduszkę? Zamień ją, żeby naprawić błąd!”",
        "Dziecko wymienia błędną kartę i jeszcze raz przechodzi trasę."
      ],
      tip: "Dlaczego to działa: Zamienia błąd w radosne fizyczne odkrycie bez frustracji i bez klikania na ekranie."
    }
  },
  {
    id: 3,
    tags: ["3-4", "5-6"],
    en: {
      title: "3. Hoop-Hop Loops",
      age: "Ages 3–6",
      skill: "Loops & Pattern Rhythm",
      steps: [
        "Place 3 hoops (or floor cushions) in a row.",
        'Create a repeating movement pattern: "Jump + Clap" inside each hoop.',
        'Ask: "Instead of saying Jump-Clap three times, can we put a ×3 Loop card at the start?"',
        "Child executes the loop rhythmically, counting 1, 2, 3!"
      ],
      tip: "Why it works: Rhythmic gross-motor repetition anchors the concept of computational loops in muscle memory."
    },
    pl: {
      title: "3. Pętle w obręczach (Hoop-Hop Loops)",
      age: "Wiek 3–6 lat",
      skill: "Pętle i powtarzalność",
      steps: [
        "Rozłóż w rzędzie 3 obręcze (lub 3 płaskie poduszki).",
        "Ustalcie powtarzalny wzór ruchu: np. „Skok obunóż + Klaśnięcie” w każdym kole.",
        "Zapytaj: „Zamiast mówić Skok-Klaśnięcie trzy razy, czy możemy położyć na początku kartę Pętla ×3?”",
        "Dziecko wykonuje sekwencję rytmicznie, głośno odliczając: 1, 2, 3!"
      ],
      tip: "Dlaczego to działa: Rytmiczny ruch całego ciała utrwala ideę pętli programistycznej w pamięci mięśniowej."
    }
  },
  {
    id: 4,
    tags: ["5-6", "ai"],
    en: {
      title: "4. Opposite Freeze! (IF–THEN Rules)",
      age: "Ages 5–6",
      skill: "Conditional Logic & Self-Control",
      steps: [
        "Child jogs or marches freely around the room.",
        "Rule 1: IF parent claps ONCE → THEN freeze like a statue.",
        "Rule 2 (AI twist): IF parent raises a RED scarf → THEN jump; IF BLUE → THEN crouch low.",
        "Add an opposite rule to challenge impulse control!"
      ],
      tip: "Why it works: Trains IF–THEN conditional branching and prefrontal inhibitory control (effect sizes up to d = 1.49)."
    },
    pl: {
      title: "4. Stop na Przekór! (Reguły JEŚLI–TO)",
      age: "Wiek 5–6 lat",
      skill: "Logika warunkowa i samokontrola",
      steps: [
        "Dziecko swobodnie maszeruje lub truchta po pokoju.",
        "Zasada 1: JEŚLI rodzic klaśnie RAZ → TO zamień się w posąg.",
        "Zasada 2 (wariant AI): JEŚLI uniesiesz CZERWONĄ chustkę → TO podskocz; JEŚLI NIEBIESKĄ → TO kucnij.",
        "Odwróć reguły („na przekór”), aby dodatkowo poćwiczyć hamowanie impulsów!"
      ],
      tip: "Dlaczego to działa: Ćwiczy rozgałęzienia warunkowe JEŚLI–TO oraz korę przedczołową (wielkość efektu w badaniach do d = 1,49)."
    }
  },
  {
    id: 5,
    tags: ["5-6", "ai"],
    en: {
      title: "5. Toy Classifier & String Boundary",
      age: "Ages 5–6",
      skill: "AI Classification & Decision Boundaries",
      steps: [
        "Lay a long piece of yarn/string across the floor to divide the room into two zones.",
        'Child runs and sorts toys into Zone A ("Soft") vs. Zone B ("Hard") based on touch sensors.',
        "Introduce a tricky new toy (e.g., a plush doll with hard plastic eyes) and adjust the string boundary together!",
        'Explain: "Just like AI learns from new examples, we just updated our decision boundary!"'
      ],
      tip: "Why it works: Directly addresses the research gap by turning machine-learning classification into a physical relay game."
    },
    pl: {
      title: "5. Klasyfikator Zabawek i Sznurkowa Granica",
      age: "Wiek 5–6 lat",
      skill: "Klasyfikacja AI i granica decyzyjna",
      steps: [
        "Rozłóż na podłodze długi sznurek dzielący pokój na dwie strefy.",
        "Dziecko biega i sortuje zabawki do Strefy A („Miękkie”) oraz Strefy B („Twarde”), używając własnych dłoni jako sensorów.",
        "Dodaj podchwytliwy przykład (np. pluszaka z twardymi oczkami) i wspólnie przesuńcie sznurek!",
        "Powiedz: „Tak samo jak AI uczy się na nowych przykładach, właśnie poprawiliśmy naszą granicę decyzyjną!”"
      ],
      tip: "Dlaczego to działa: Wypełnia lukę badawczą, przekładając klasyfikację cech i granice decyzyjne AI na zabawę ruchową."
    }
  }
];

let currentLang = "en";
let currentFilter = "all";

function setLanguage(lang) {
  currentLang = lang;
  document.documentElement.lang = lang;
  document.getElementById("btn-en").classList.toggle("active", lang === "en");
  document.getElementById("btn-pl").classList.toggle("active", lang === "pl");
  document.title = TRANSLATIONS[lang].pageTitle;

  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (TRANSLATIONS[lang][key]) {
      el.textContent = TRANSLATIONS[lang][key];
    }
  });

  renderGames();
  showRoute(lastRoute);
  try {
    localStorage.setItem("embody_ai_lang", lang);
  } catch (_) {}
}

function filterGames(filter, btnEl) {
  currentFilter = filter;
  document.querySelectorAll(".filter-btn").forEach((b) => b.classList.remove("active"));
  if (btnEl) btnEl.classList.add("active");
  renderGames();
}

function renderGames() {
  const container = document.getElementById("games-container");
  const filtered = GAMES.filter((g) => currentFilter === "all" || g.tags.includes(currentFilter));

  container.innerHTML = filtered
    .map((g) => {
      const data = g[currentLang];
      const stepsHtml = data.steps.map((s) => `<li>${s}</li>`).join("");
      return `
        <article class="game-card">
          <div>
            <div class="game-meta">
              <span class="tag">${data.age}</span>
              <span class="tag ai">${data.skill}</span>
            </div>
            <h3>${data.title}</h3>
            <ul>${stepsHtml}</ul>
          </div>
          <div class="game-tip">${data.tip}</div>
        </article>
      `;
    })
    .join("");
}

let lastRoute = 1;
function showRoute(routeId) {
  lastRoute = routeId;
  const grid = document.getElementById("floor-grid");
  const caption = document.getElementById("route-caption");

  // 4x4 indices: 0..15 (row 0 = top, row 3 = bottom)
  // Start at bottom-left (12), Goal at top-right (3) or top-left (0)
  const cells = Array.from({ length: 16 }, () => ({ cls: "", icon: "" }));

  if (routeId === 1) {
    // Simple vertical path: 12 -> 8 -> 4 -> 0
    cells[12] = { cls: "start", icon: "🦶" };
    cells[8] = { cls: "path", icon: "⬆️" };
    cells[4] = { cls: "path", icon: "⬆️" };
    cells[0] = { cls: "goal", icon: "🧸" };
    cells[5] = { cls: "obstacle", icon: "🛋️" };
    caption.textContent = TRANSLATIONS[currentLang].routeCap1;
  } else {
    // Turn path: 12 -> 8 -> 4 -> 5 -> 6 -> 2 (avoiding obstacle at 0)
    cells[12] = { cls: "start", icon: "🦶" };
    cells[8] = { cls: "path", icon: "⬆️" };
    cells[4] = { cls: "path", icon: "↱" };
    cells[5] = { cls: "path", icon: "➡️" };
    cells[6] = { cls: "path", icon: "⬆️" };
    cells[2] = { cls: "goal", icon: "🧸" };
    cells[0] = { cls: "obstacle", icon: "🛋️" };
    cells[9] = { cls: "obstacle", icon: "🛋️" };
    caption.textContent = TRANSLATIONS[currentLang].routeCap2;
  }

  grid.innerHTML = cells
    .map((c) => `<div class="cell ${c.cls}">${c.icon}</div>`)
    .join("");
}

(function init() {
  let saved = null;
  try {
    saved = localStorage.getItem("embody_ai_lang");
  } catch (_) {}
  const browserPl = navigator.language && navigator.language.toLowerCase().startsWith("pl");
  setLanguage(saved || (browserPl ? "pl" : "en"));
})();

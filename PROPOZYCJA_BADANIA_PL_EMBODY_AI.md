# EMBODY-AI (Wersja Polska): Realistyczny Protokół Klastrowego Badania z Randomizacją (3-Ramienne RCT) w Polskich Przedszkolach Publicznych

**Akronim badania**: `EMBODY-AI-PL`  
**Wersja dokumentu**: `1.0 (Adaptacja do polskich warunków edukacyjnych)`  
**Data**: `24 listopada 2026`  
**Standard raportowania**: `SPIRIT 2013` oraz `CONSORT 2010` (rozszerzenie dla badań klastrowych)  
**Podstawa empiryczna**: Przegląd systematyczny PRISMA 2020 (`35` badań, N = 2 071 dzieci; `SYNTHESIS_AND_RESEARCH_GAP_REPORT.md`)

---

## 1. Dlaczego wersja polska i na czym polega realizm organizacyjny

W porównaniu z międzynarodowym protokołem wieloośrodkowym (`50` placówek, N = 1 000, śledzenie przez 4 lata, mobilne `fNIRS`), w polskich warunkach systemu oświaty — gdzie w przedszkolach publicznych **nie ma etatowego nauczyciela WF**, zajęcia ruchowe prowadzi **nauczyciel wychowania przedszkolnego**, a budżet projektu badawczego (np. grant uczelniany, NCN Preludium lub projekt doktorski) jest ograniczony — badanie musi być lekkie organizacyjnie, zgodne z **Podstawą programową wychowania przedszkolnego (MEN)** oraz przepisami **RODO**.

| Wymiar projektu | Założenie nierealistyczne (wersja USA/globalna) | Realistyczny model polski (`EMBODY-AI-PL`) |
| :--- | :--- | :--- |
| **Wielkość próby** | `50` placówek, N = 1 000 dzieci | **`12` grup przedszkolnych** (np. `6`–`12` publicznych przedszkoli; `4` grupy/ramię; **N = 240 dzieci** w wieku `4–6` lat) |
| **Liczba ramion** | `5` ramion równoległych | **`3` ramiona** (`1:1:1`): (1) `EMBODY-AI` (ruch + CT/AI bez ekranów), (2) Aktywna kontrola ruchowa (sam ruch), (3) Kontrola standardowa (podstawa programowa) |
| **Czas trwania** | `12` tyg. + obserwacja przez `4` lata do 3. kl. SP | **`10` tygodni** (`2 × 35 min/tydz.` = `20` spotkań = `11,7 godz.` — mieści się w jednym semestrze, np. X–XII lub III–V) |
| **Punkty pomiaru** | `T0–T4` (do `45.` miesiąca) | **`T0`** (przed), **`T1`** (bezpośrednio po `10` tyg.), **`T2`** (odroczony po `3` miesiącach w tym samym roku szkolnym) |
| **Kadra prowadząca** | Duet nauczyciel WF + nauczyciel przedszkolny (`12 h` szkolenia) | **Nauczyciel wychowania przedszkolnego** (wychowawca grupy) po **`4`-godzinnym szkoleniu praktycznym** + gotowe scenariusze i wsparcie badacza |
| **Warunki lokalowe** | Sala gimnastyczna min. `6 × 8 m` w każdej placówce | **Typowa sala przedszkolna lub sala rytmiczna** o wolnej powierzchni **`≥ 30–35 m²`** (po odsunięciu stolików na brzeg) |
| **Koszt pomocy** | Setki jednostek `ActiGraph`, tablety, mobilne `fNIRS` | **`~450–550 PLN / grupę`** (taśma malarska, obręcze, pachołki, woreczki, laminowane karty strzałek i cech, bębenek) — łącznie **`~6 000 PLN`** |
| **Ochrona danych i etyka** | `HIPAA/FERPA`, `REDCap` konsorcjalny | **RODO**, **Komisja Etyki Badań Naukowych uczelni**, zgoda dyrekcji, pisemna zgoda rodzica i ustna/obrazkowa zgoda dziecka |

---

## 2. Cel badania i hipotezy badawcze

### 2.1 Cel główny
Ocena skuteczności **10-tygodniowego, w 100% bezekranowego programu zajęć ruchowych z elementami myślenia komputacyjnego i podstaw AI (`EMBODY-AI-PL`)** w rozwijaniu:
1. wczesnych kompetencji algorytmicznych i gotowości do rozumienia AI (sekwencjonowanie, debugowanie, pętle, klasyfikacja cech, reguły warunkowe),
2. funkcji wykonawczych (pamięć robocza, hamowanie reakcji, giętkość poznawcza),
3. sprawności motorycznej dużej

w porównaniu z **samymi zajęciami ruchowymi o zbliżonej intensywności** (kontrola aktywna) oraz **standardową realizacją podstawy programowej** (kontrola bierna).

### 2.2 Hipotezy (`H1–H3`)
- **H1 (Efekt łączny względem podstawy programowej)**: Dzieci z grupy `EMBODY-AI-PL` uzyskają istotnie wyższe wyniki w zadaniach myślenia komputacyjnego i gotowości AI na pomiarze `T1` oraz `T2` niż dzieci z grupy kontrolnej standardowej (oczekiwana wielkość efektu `d ≥ 0,65`).
- **H2 (Synergia ruchu i logiki algorytmicznej ponad sam ruch)**: Grupa `EMBODY-AI-PL` przewyższy grupę aktywnej kontroli ruchowej pod względem myślenia komputacyjnego (`d ≥ 0,55`) oraz co najmniej dorówna jej pod względem sprawności motorycznej i funkcji wykonawczych.
- **H3 (Pośrednictwo funkcji wykonawczych)**: Poprawa pamięci roboczej i kontroli hamowania w `T1` będzie statystycznie mediować przyrost kompetencji algorytmicznych w `T2`.

---

## 3. Projekt badania, randomizacja i zaślepienie

- **Typ badania**: 3-ramienne, równoległe (`1:1:1`), zaślepione po stronie badaczy oceniających **klastrowe badanie z randomizacją (Cluster-RCT)**.
- **Jednostka randomizacji**: **Oddział/grupa przedszkolna** (lub całe przedszkole, jeśli z danej placówki bierze udział jedna grupa; w przypadku 2 grup z jednej placówki — przydział całych grup z różnymi wychowawcami i blokadą wymiany scenariuszy do zakończenia `T2`).
- **Stratyfikacja**: Liczba grup w każdej z 3 grup badawczych (`4` grupy na ramię) równoważona pod kątem wieku dzieci (grupy `4–5`-latków vs `5–6`-latków / „zerówki”) oraz wielkości miejscowości (duże miasto vs miasto powiatowe/gmina).
- **Kolejność procedur**: Najpierw rekrutacja przedszkoli, zgody rodziców i pełny pomiar wyjściowy **`T0`**, dopiero potem losowy przydział grup do ramion (`randomizacja utajniona` przez niezależnego statystyka).
- **Zaślepienie**: Osoby prowadzące testy indywidualne z dziećmi (`T0, T1, T2`) nie wiedzą, do którego ramienia należy dana grupa (testy odbywają się w osobnym gabinecie/kąciku bez materiałów z zajęć).

---

## 4. Uczestnicy badania i realistyczna kalkulacja mocy statystycznej

### 4.1 Kryteria włączenia i wyłączenia
- **Grupy**: Publiczne przedszkola i oddziały przedszkolne w szkołach podstawowych w Polsce (1–2 województwa), dysponujące salą o wolnej przestrzeni min. `30–35 m²` i zgodą dyrekcji.
- **Dzieci**: Wiek **`4,0–6,99` lat** (grupy średniaków, starszaków i „zerówki”), pisemna zgoda rodzica/opiekuna prawnego oraz brak przeciwwskazań lekarskich do zwykłej aktywności ruchowej w przedszkolu. Dzieci ze specjalnymi potrzebami edukacyjnymi (np. z orzeczeniem lub opinią o potrzebie wczesnego wspomagania rozwoju, ADHD, spektrum autyzmu, trudnościami koordynacyjnymi) uczestniczą w zajęciach w pełni inkluzywnie dzięki prostym adaptacjom (większe pola z taśmy, wyraźne karty obrazkowe, krótsze kolejki).

### 4.2 Kalkulacja wielkości próby (`N = 240` dzieci / `12` grup)
Obliczenia przeprowadzono dla modelu klastrowego przy realistycznych założeniach:
- **Liczba klastrów (grup)**: `12` grup (`k = 4` grupy na ramię), średnio `m = 20` dzieci w grupie → **N = 240 dzieci na starcie** (`80` na ramię).
- **Spadek próby (absencja/choroby)**: `10%` → `m_eff = 18` dzieci/grupę (**N = 216** dzieci w analizie końcowej, `72`/ramię).
- **Korelacja wewnątrzklastrowa (`ICC`)**: `0,03` (typowa dla zadań poznawczych w polskich grupach przedszkolnych).
- **Efekt projektu (`DEFF`)**: `1 + (18 - 1) × 0,03 = 1,51`, co daje efektywną liczebność próby **`N_eff = 47,7` na ramię** (a po uwzględnieniu kowariantu wyjściowego `T0` wyjaśniającego ok. `30%` wariancji: **`N_eff,cov = 68,1` na ramię**).
- **Moc statystyczna (`α = 0,05`, test dwustronny)**:
  - dla oczekiwanego efektu `d = 0,65`: **`84,6%`** (nieskorygowana) i **`94,5%`** (z kontrolą pomiaru `T0`),
  - dla efektu `d = 0,70`: **`89,4%`** (nieskorygowana) i **`96,9%`** (z kontrolą pomiaru `T0`).

---

## 5. Ramiona badania i przebieg interwencji (`10` tygodni)

Każda z grup realizuje program w ramach porannych zajęć kierowanych lub popołudniowych zajęć ruchowych (`2 × 35 min/tydz.` przez `10` tygodni = `20` spotkań):

| Ramię badania | Opis praktyczny w polskim przedszkolu | Czas i intensywność | Materiały i koszt |
| :--- | :--- | :--- | :--- |
| **Ramię 1: `EMBODY-AI-PL` (Interwencja)** | Bezekranowe zabawy ruchowe na siatce z taśmy malarskiej i torach przeszkód: `1` krok/skok = `1` komenda, obroty `90°`, szukanie „błędu” w trasie, pętle w obręczach, zabawy warunkowe `JEŚLI–TO–W PRZECIWNĄ STRONĘ` (hamowanie reakcji), klasyfikacja obiektów po cechach i zmiana granicy decyzyjnej ze sznurka. | `2 × 35 min/tydz.` × `10` tyg. (`20` zajęć); aktywność umiarkowana do wysokiej (brak siedzących kolejek dłuższych niż `20 s`). | Taśma malarska, obręcze, pachołki, woreczki, laminowane karty, bębenek (~`500 PLN` na grupę). **Zero ekranów**. |
| **Ramię 2: Aktywna kontrola ruchowa (Sam ruch)** | Gry i zabawy ruchowe o identycznym czasie i natężeniu wysiłku (biegi, skoki, tory przeszkód, rzuty woreczkami), lecz **bez** kart kierunkowych, kodowania tras, debugowania i pojęć AI/algorytmów. | `2 × 35 min/tydz.` × `10` tyg. (`20` zajęć). | Te same obręcze, pachołki i woreczki (bez kart algorytmicznych). |
| **Ramię 3: Kontrola standardowa (Podstawa programowa)** | Zwykła praca grupy zgodnie z podstawą programową wychowania przedszkolnego (zabawy dowolne, standardowa gimnastyka poranna, brak dodatkowego programu CT/AI). Po zakończeniu `T2` wychowawcy otrzymują komplet scenariuszy i zestaw materiałów `EMBODY-AI-PL` (kontrola odroczona). | Rutynowy plan dnia przedszkola. | Zestaw `EMBODY-AI-PL` przekazany po `T2`. |

---

## 6. Narzędzia pomiarowe dopasowane do polskich realiów (`T0`, `T1`, `T2`)

Wszystkie testy trwają łącznie ok. `25–30 minut` na dziecko (rozłożone na 2 krótkie sesje w cichej sali, w formie zabawy, bez ekranów i bez pisania):

1. **Główny punkt końcowy — Myślenie komputacyjne i gotowość AI**:
   - **Podłogowa Bateria Zadań `PE-AI-CT` (wersja skrócona `0–50 pkt`)**: 5 krótkich zadań na macie/siatce `4 × 4` (planowanie trasy `3–5` kroków z obrotem, znalezienie błędu w układzie kart, reakcja na sygnał dźwiękowy `JEŚLI–TO`, sortowanie klocków wg dwóch cech, korekta granicy ze sznurka po nowym przykładzie).
   - **`TechCheck-K` (polska adaptacja obrazkowa bezekranowa, `0–15 pkt`)**: wybór poprawnej ścieżki/sekwencji na laminowanych planszach.
2. **Funkcje wykonawcze (pomiar indywidualny stolikowy, bez ekranów)**:
   - **Pamięć robocza wzrokowo-przestrzenna**: Test klocków **`Corsi`** (drewniana plansza z `9` klockami, przód/tył).
   - **Kontrola hamowania**: Test **`HTKS`** (*Głowa–Palce–Kolana–Ramiona*) lub zadanie **`Dzień/Noc`** (karty obrazkowe).
   - **Giętkość poznawcza**: **`DCCS`** (*Dimensional Change Card Sort* — sortowanie kart wg koloru, następnie wg kształtu).
3. **Sprawność motoryczna duża**:
   - Wybrane próby **`TGMD-3`** (bieg, skok obunóż w dal, podskok na jednej nodze, chwyt, rzut/kopnięcie piłki — ocena jakościowa z arkusza lub wideo przez przeszkolonego sędziego nieznającego grupy).
4. **Wierność wdrożenia (Fidelity) i frekwencja**:
   - Krótka lista kontrolna wychowawcy po każdych zajęciach (`5` punktów: czas, brak ekranów, aktywność ruchowa, wykonanie zadania CT/AI, frekwencja dzieci) + `2` niezapowiedziane obserwacje badacza w trakcie `10` tygodni.

---

## 7. Analiza statystyczna i etyka (RODO)

- **Analiza danych**: Wielopoziomowe modele mieszane (`Linear Mixed Models`, REML) z uwzględnieniem zagnieżdżenia dzieci w grupach przedszkolnych (`random intercept` dla grupy), z analizą **Intention-to-Treat (ITT)** dla wszystkich zrandomizowanych dzieci oraz kontrolą wyniku wyjściowego `T0`, wieku i płci. Analiza mediacji (`T1` funkcje wykonawcze → `T2` wyniki CT/AI) metodą bootstrapową.
- **Zgodność z RODO i etyką**:
  - Zgoda właściwej **Komisji Etyki Badań Naukowych** uczelni przed rekrutacją pierwszej placówki.
  - Dane dzieci kodowane pseudonimami (`ID_GRUPA_DZIECKO`); klucz łączący z imieniem i nazwiskiem przechowywany wyłącznie u dyrekcji/kierownika badania w zaszyfrowanym pliku z ograniczonym dostępem.
  - Pełna dobrowolność udziału, możliwość rezygnacji w dowolnym momencie bez żadnych konsekwencji oraz przekazanie materiałów i szkolenia grupie kontrolnej po zakończeniu `T2`.

---

## 8. Orientacyjny budżet i harmonogram realizacji (`1` rok akademicki)

| Etap | Termin (przykładowy) | Główne działania |
| :--- | :--- | :--- |
| **Przygotowanie i etyka** | Sierpień – Wrzesień | Zgoda Komisji Etyki, druk/laminacja kart, kompletacja `12` zestawów materiałów (`~6 000 PLN`), rekrutacja `6–12` przedszkoli. |
| **Pomiar `T0` i szkolenie** | Wrzesień – Październik | Zgody rodziców, badania indywidualne `T0`, losowy przydział grup, `4`-godzinne szkolenie wychowawców grup `1` i `2`. |
| **Interwencja (`10` tyg.)** | Październik – Grudzień | Realizacja `20` zajęć (`2 × 35 min/tydz.`), bieżące wsparcie wychowawców i obserwacje wierności. |
| **Pomiar `T1`** | Grudzień / Styczeń | Pomiar bezpośredni po interwencji (zaślepieni badacze). |
| **Pomiar `T2` i przekazanie zestawów** | Marzec – Kwiecień | Pomiar odroczony (`3` miesiące po `T1`), przekazanie scenariuszy i pomocy grupie `3` (kontrola odroczona). |
| **Analiza i publikacja** | Maj – Czerwiec | Czyszczenie bazy, analizy LMM, przygotowanie artykułu empirycznego. |

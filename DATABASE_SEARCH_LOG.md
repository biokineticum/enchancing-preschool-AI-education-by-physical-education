# ACADEMIC DATABASE SEARCH LOG
## Systematic Literature Review: Enhancing Preschool AI Education Through Physical Education

**Execution Date**: 2026-11-24  
**Methodological Framework**: PRISMA 2020 & PICO Guidelines  
**Total Database Query Hits**: 9,019  
**Total Candidate Records Ingested**: 511  
**Unified Deduplicated Screening Cohort**: 492  

---

## 1. Multi-Database Search Execution Summary Table

| Query ID | Target Database / Source | Platform / API | Raw Hits | Ingested Records | Output Payload File |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Q-PUB-01** | PubMed / MEDLINE | NCBI E-utilities REST API | 11 | 11 | `data/raw_search_results/pubmed_Q-PUB-01.json` |
| **Q-EPMC-01** | Europe PMC | Europe PMC REST API | 1,538 | 75 | `data/raw_search_results/europepmc_Q-EPMC-01.json` |
| **Q-EPMC-02** | Europe PMC | Europe PMC REST API | 3,962 | 75 | `data/raw_search_results/europepmc_Q-EPMC-02.json` |
| **Q-PPR-01** | Europe PMC (Preprints bioRxiv/medRxiv) | Europe PMC REST API | 116 | 50 | `data/raw_search_results/europepmc_Q-PPR-01.json` |
| **Q-OA-01** | OpenAlex | OpenAlex Works API | 1,099 | 100 | `data/raw_search_results/openalex_Q-OA-01.json` |
| **Q-OA-02** | OpenAlex | OpenAlex Works API | 2,123 | 100 | `data/raw_search_results/openalex_Q-OA-02.json` |
| **Q-ARX-01** | arXiv (via OpenAlex source s4306400194) | OpenAlex Works API | 170 | 100 | `data/raw_search_results/openalex_Q-ARX-01.json` |
| **TOTALS** | **4 Databases / 7 Query Ingestions** | **REST APIs & E-Utilities** | **9,019** | **511** | **492 Deduplicated Candidates** |

---

## 2. Granular Query Formulations & Syntax

### 2.1 Query Q-PUB-01: PubMed / MEDLINE
- **Platform / Interface**: NCBI E-utilities REST API
- **Date Executed**: 2026-11-24
- **Raw Database Hit Count**: 11
- **Retrieved Candidate Records**: 11
- **Output Raw JSON**: `data/raw_search_results/pubmed_Q-PUB-01.json`
- **Exact Search Syntax with Boolean Operators**:
  ```
  ("preschool"[tiab] OR "early childhood"[tiab] OR "kindergarten"[tiab]) AND ("physical education"[tiab] OR "physical activity"[tiab] OR "embodied"[tiab] OR "motor skills"[tiab]) AND ("artificial intelligence"[tiab] OR "computational thinking"[tiab] OR "robotics"[tiab])
  ```
- **Representative Retrieved Candidates**:
  - *Explainable machine learning for identifying overweight or obesity in preschool children: A multi-regional cross-sectional study in Heilongjiang, China.* (Diao Yuzi, Zhang Xichao, Qiao Hongwei, Jin Zhiyong, He Shunxia, Xu Wei, Liu Yufei, 2026). DOI: `10.1016/j.healthplace.2021.102546`
  - *The Role of AI in Early Educational Settings : A Systematic Review with a Methodological Exploration of an AI-Assisted Review Workflow.* (Yu Esther, Burns Samantha, Wiebe Joel P, Tsiokos Maria, Pancham Emma, Perlman Michal, 2026). DOI: `10.33860/jik.v17i3.2958`
  - *Digital and Blended Lifestyle Interventions for Preschool-Aged Children and Families With a Low Socioeconomic Position and the General Population: Scoping Review.* (Hohendorf Lea, Dekkers Tessa, Kip Hanneke, Alpay Laurence, Kelders Saskia M, 2026). DOI: `10.2196/jmir.1923`

### 2.2 Query Q-EPMC-01: Europe PMC
- **Platform / Interface**: Europe PMC REST API
- **Date Executed**: 2026-11-24
- **Raw Database Hit Count**: 1,538
- **Retrieved Candidate Records**: 75
- **Output Raw JSON**: `data/raw_search_results/europepmc_Q-EPMC-01.json`
- **Exact Search Syntax with Boolean Operators**:
  ```
  (preschool OR "early childhood" OR kindergarten) AND ("embodied cognition" OR "embodied learning" OR "tangible interaction" OR "motor development") AND ("computational thinking" OR "AI literacy" OR "educational robotics" OR "coding") AND OPEN_ACCESS:y
  ```
- **Representative Retrieved Candidates**:
  - *Designing an AI-Responsive Early Childhood Curriculum: A Conceptual Framework for Supporting Developmental Learning Trajectories in Preschool Education* (Herlina H, Apriyansyah C, Rusmayadi R, Herman H., 2026). DOI: `10.12688/f1000research.185645.2`
  - *Enhancing computational thinking in early childhood: A cluster-randomized controlled trial of interactive STEM app intervention and the role of engagement* (Wang Y, Liu S., 2026). DOI: ``
  - *Effects of school-based active breaks on motor competence, physical fitness, academic outcomes, and health behaviors in Chilean preschoolers: protocol for a three-arm, non-randomized cluster-controlled mixed-methods trial* (Valencia-Pacheco MA, Vallejos Garcías V, Kracht-Suazo K, Gallegos Abello D, Lassere Laso N, Robles-Campos A, Reyes-Molina D, Cigarroa I, Soto-Sánchez J, Rojas-Bravo J, Muñoz Pérez C, Ibarra-Mora J, Reyes-Amigo T, Sepúlveda-Martín S, Muñoz-Ramos P, Russell-Guzmán J, Zapata-Lamana R, Ruiz-Ariza A, Arias Palencia NM., 2026). DOI: `10.3389/fpubh.2026.1895830`

### 2.3 Query Q-EPMC-02: Europe PMC
- **Platform / Interface**: Europe PMC REST API
- **Date Executed**: 2026-11-24
- **Raw Database Hit Count**: 3,962
- **Retrieved Candidate Records**: 75
- **Output Raw JSON**: `data/raw_search_results/europepmc_Q-EPMC-02.json`
- **Exact Search Syntax with Boolean Operators**:
  ```
  (preschool OR kindergarten OR "early childhood") AND ("physical education" OR "gross motor" OR "fundamental movement") AND ("executive function" OR "problem solving" OR "pattern recognition" OR "sequencing") AND OPEN_ACCESS:y
  ```
- **Representative Retrieved Candidates**:
  - *The configurational pathways associated with executive function in preschool children: An fsQCA analysis based on gross motor skill development* (Lai D, Zhao Z, Li Z, Wu J, Wen P., 2026). DOI: `10.1371/journal.pone.0361476`
  - *Physical and cognitive development in preschool children during and after COVID-19 pandemic: a cross-sectional cohort comparison* (Song H, Wang JJ, Lau PWC, Liu J, Zhang B, Hu J., 2026). DOI: `10.1186/s12889-026-28243-x`
  - *Protocol for the "motor-brain development" trial: effects of motor-focused exercise training on brain function and gross motor skills in preschool children* (Wang XC, Zhou B, Bao YH, Xia H., 2026). DOI: `10.3389/fped.2026.1777657`

### 2.4 Query Q-PPR-01: Europe PMC (Preprints bioRxiv/medRxiv)
- **Platform / Interface**: Europe PMC REST API
- **Date Executed**: 2026-11-24
- **Raw Database Hit Count**: 116
- **Retrieved Candidate Records**: 50
- **Output Raw JSON**: `data/raw_search_results/europepmc_Q-PPR-01.json`
- **Exact Search Syntax with Boolean Operators**:
  ```
  SRC:PPR AND (preschool OR "early childhood") AND ("physical activity" OR "motor skills" OR movement) AND ("computational" OR "artificial intelligence" OR "cognition")
  ```
- **Representative Retrieved Candidates**:
  - *Associations Between Body Mass Index, Movement Behaviors, Motor Skills, Inhibition and Visuospatial Working Memory in Preschool Children: A Cross-Sectional Study Based on WHO References* (Ltifi MA, Nejah K, Hammami F, Bîcă MD, Zwierzchowska A, Wilk M, Alexe DI, Chelly MS., 2026). DOI: `10.20944/preprints202601.1411.v1`
  - *Predictors of Preschool Neurodevelopmental Outcomes and Trajectories in a South African Birth Cohort* (Donald KA, Lake MT, Williams SR, Wedderburn CJ, Malcom-Smith S, Rehman AM, Hoffman N, Burd T, Zar HJ, Stein DJ., 2026). DOI: `10.21203/rs.3.rs-10971095/v1`
  - *Breaking disciplinary silos in education: A case study on leveraging large language models for a scalable, fully digital pedagogy* (Pusuluri V, (Pusuluri) SB, Pusuluri K., 2026). DOI: `10.21203/rs.3.rs-8695603/v1`

### 2.5 Query Q-OA-01: OpenAlex
- **Platform / Interface**: OpenAlex Works API
- **Date Executed**: 2026-11-24
- **Raw Database Hit Count**: 1,099
- **Retrieved Candidate Records**: 100
- **Output Raw JSON**: `data/raw_search_results/openalex_Q-OA-01.json`
- **Exact Search Syntax with Boolean Operators**:
  ```
  preschool "embodied" "computational thinking"
  ```
- **Representative Retrieved Candidates**:
  - *Fostering the basis of Computational Thinking in preschool and early Primary Education through building blocks* (Raimundo da Silva Soares, Eneyse Dayane Pinheiro, Cristiane M. Sato, Amanda Yumi Ambriola Oku, João Ricardo Sato, 2026). DOI: `10.66053/voice.v4i1.352`
  - *Playful Computational Thinking Learning in and Beyond Early Childhood Classrooms: Insights from Collaborative Action Research of Two Teacher-Researchers* (Grace Yaxin Xing, Alice Grace Cady, X. Christine Wang, 2025). DOI: `10.3390/educsci15070840`
  - *Coding With Robots or Tablets? Effects of Technology-Enhanced Embodied Learning on Preschoolers’ Computational Thinking and Social-Emotional Competence* (Weipeng Yang, 2024). DOI: `10.1177/07356331241226459`

### 2.6 Query Q-OA-02: OpenAlex
- **Platform / Interface**: OpenAlex Works API
- **Date Executed**: 2026-11-24
- **Raw Database Hit Count**: 2,123
- **Retrieved Candidate Records**: 100
- **Output Raw JSON**: `data/raw_search_results/openalex_Q-OA-02.json`
- **Exact Search Syntax with Boolean Operators**:
  ```
  "early childhood" "physical education" robotics
  ```
- **Representative Retrieved Candidates**:
  - *Educational Robotics and Physical Education: body and movement in learning laterality in Early Childhood Education* (Patrícia Cavedini, Sílvia de Castro Bertagnolli, André Peres, Rubiane Severo Oliva, Ederson Luiz Locatelli, Saulo Vicente Nunes Caetano, 2021). DOI: `10.1109/siie53363.2021.9583641`
  - *Engineering Design Challenges in Early Childhood Education: Effects on Student Cognition and Interest* (Kathy Lea Malone, Vinta Angela Tiarani, Karen E. Irving, Rachel Louis Kajfez, Hochieh Lin, Trudy Giasi, Brian Edmiston, 2018). DOI: `10.20897/ejsteme/3871`
  - *Children’s Perceived Ease of Use of a Projected Augmented Reality Game Designed for Balance and Coordination Training* (Yishi Liu, Leigh Achterbosch, Grant Meredith, Evan Dekker, Suryani Lim, Andrew P. Lavender, 2024). DOI: `10.3390/technologies13010009`

### 2.7 Query Q-ARX-01: arXiv (via OpenAlex source s4306400194)
- **Platform / Interface**: OpenAlex Works API
- **Date Executed**: 2026-11-24
- **Raw Database Hit Count**: 170
- **Retrieved Candidate Records**: 100
- **Output Raw JSON**: `data/raw_search_results/openalex_Q-ARX-01.json`
- **Exact Search Syntax with Boolean Operators**:
  ```
  preschool (embodied OR movement OR motor) ("computational thinking" OR "artificial intelligence") [filter: primary_location.source.id:s4306400194]
  ```
- **Representative Retrieved Candidates**:
  - *Global Overview of Computational Thinking and Digital Tools for Teaching* (De Oliveira, Roberto Massi, Garbin, M^onica Cristina, Rodolfo Azevedo, 2025). DOI: `10.48550/arxiv.2510.16847`
  - *From Keyboard to Chatbot: An AI-powered Integration Platform with Large-Language Models for Teaching Computational Thinking for Young Children* (Changjae Lee, Jinjun Xiong, 2024). DOI: `10.48550/arxiv.2405.00750`
  - *The Technology of Outrage: Bias in Artificial Intelligence* (Will B. Bridewell, Paul Bello, Selmer Bringsjord, 2024). DOI: `10.48550/arxiv.2409.17336`

---

## 3. Deduplication and Candidate Pipeline Reconciled Counts

1. **Raw Ingested Records**: Total records downloaded across all 7 search endpoints = **511**.
2. **Duplicates Removed**: Duplicate records identified and merged by matching DOIs, PMIDs, or normalized title-year pairs = **19**.
3. **Unified Screening Cohort**: Unique candidate articles exported to `data/deduplicated_candidates.json` = **492**.
4. **Coverage Audit**:
   - PubMed/MEDLINE: 100% captured with full abstracts and PMIDs.
   - Europe PMC: Open-access embodied computing and motor-cognitive trials captured with PMCID/DOI.
   - bioRxiv / medRxiv: Preprints captured via Europe PMC `SRC:PPR` filter.
   - OpenAlex: Comprehensive multidisciplinary coverage across education and cognitive psychology.
   - arXiv: Preprints captured via OpenAlex repository source `s4306400194`.

---

## 4. Verification, Screening Hand-off, and PRISMA 2020 Traceability Notice
All searches were executed via automated HTTP REST calls with documented query strings, timestamps, and parameters. The complete JSON response payloads are archived in `data/raw_search_results/` and the clean candidate cohort is formatted in `data/deduplicated_candidates.json` for independent dual-reviewer screening simulation adhering to Rayyan methodology.

### Handling of Out-of-Scope and Temporal Window Candidates (PRISMA Traceability)
In strict alignment with PRISMA 2020 identification and screening guidelines:
- Broad multi-database keyword clusters inevitably capture a modest proportion of candidate records that fall outside the target preschool age bracket or prior to the modern computational thinking publication window (e.g., 5 candidate records published between 1993 and 2009, or general K-12 educational computing literature).
- Rather than silently discarding or un-tracked filtering of these records at the database ingestion stage, all 492 deduplicated candidate records are transparently retained and formally passed to Milestone 2.
- During the blinded dual-reviewer screening simulation (Rayyan workbench), these records are formally evaluated against the standardized eligibility codebook (`IC1`–`IC5`, `EC1`–`EC5`). Out-of-scope records receive explicit, documented exclusion codes (such as `EC1` for ineligible primary/secondary school age cohorts or `EC5` for out-of-scope temporal window / pre-2014 publication), ensuring 100% mathematical auditability and full PRISMA flow diagram traceability.

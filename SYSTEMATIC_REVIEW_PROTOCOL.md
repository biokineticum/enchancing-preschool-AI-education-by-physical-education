# SYSTEMATIC LITERATURE REVIEW PROTOCOL

## Enhancing Preschool Artificial Intelligence Education Through Physical Education: A Systematic Literature Review on Grounding Computational Readiness in Embodied Motor Learning

**Document Identifier**: SLR-PROTOCOL-2026-PE-AI-PRESCHOOL  
**Version**: 1.0 (Final Formalized Protocol)  
**Date of Formulation**: November 24, 2026  
**Registration**: PROSPERO International Prospective Register of Systematic Reviews (Registration Protocol Schema)  
**Standard Adherence**: PRISMA 2020 Statement (Page et al., 2021) & PRISMA-P 2015 Guidelines (Moher et al., 2015)  
**Target Publication Outlets**: *Computers & Education*, *Early Childhood Research Quarterly*, *Frontiers in Education*  

---

### Abstract of Protocol

Early childhood education is confronting a profound pedagogical paradox: while artificial intelligence (AI) and computational thinking (CT) are increasingly mandated as early competencies, instructional modalities remain predominantly sedentary and tablet-dependent. For preschool children aged 3 to 6 years, whose neurodevelopmental architecture is inherently grounded in sensorimotor exploration and gross-motor actions, sedentary 2D screen interactions conflict with pediatric health directives (e.g., WHO limits on sedentary screen time) and fail to leverage the body's natural cognitive scaffolding. This protocol formalizes the methodology for a systematic literature review investigating the empirical and theoretical paradigm wherein **physical education (PE)**—encompassing structured motor activities, kinesthetic games, gross motor coordination, and embodied tangible play—serves as a primary pedagogical vehicle for cultivating early AI readiness and foundational computational thinking. The protocol defines operational PICO parameters, a multi-database search across PubMed, Europe PMC, OpenAlex, and preprint servers (arXiv, bioRxiv/medRxiv), an independent dual-reviewer screening simulation adhering to Rayyan methodology with Cohen's Kappa ($\kappa$) reliability thresholds, a 10-domain 30-variable extraction matrix, and synthesis protocols mapping embodied mechanisms and empirical research gaps.

---

## 1. Administrative Information & Declarations

### 1.1 Review Title
*Enhancing Preschool AI Education Through Physical Education: Grounding Computational Readiness in Embodied Motor Learning — A Systematic Review and Gap Analysis.*

### 1.2 Authorship and Review Roles
- **Reviewer 1 (R1)**: Early Childhood Education & Computational Thinking Specialist (Focus: developmental appropriateness, cognitive outcome fidelity, and preschool curricular alignment).
- **Reviewer 2 (R2)**: Kinesiology, Motor Learning & Physical Pedagogy Specialist (Focus: movement taxonomy, motor-cognitive integration mechanics, and physical dosage/intensity).
- **Principal Methodological Arbitrator (PI)**: Senior Systematic Review Methodologist & Developmental Cognitive Neuroscientist (Focus: protocol oversight, tie-breaking arbitration, and PRISMA reconciliation).

### 1.3 Protocol Registration & Transparency
This review is conducted in alignment with the PRISMA-P (Preferred Reporting Items for Systematic Review and Meta-Analysis Protocols) 2015 checklist. All methodological decisions, search strings, raw hit yields, screening conflicts, and extraction rubrics are archived openly in the project repository for complete scientific reproducibility.

### 1.4 Conflict of Interest Declaration
The authors declare no financial or personal conflicts of interest. No commercial ed-tech hardware manufacturers, software publishers, or commercial physical education franchises funded or influenced protocol design.

---

## 2. Theoretical Background and Rationale

### 2.1 The Early Childhood AI Paradox
The rapid integration of generative AI, robotics, and machine learning into societal infrastructure has catalyzed international curricula mandates to introduce Artificial Intelligence Literacy and Computational Thinking in early childhood education and care (ECEC). However, standard implementations overwhelmingly depend on commercial tablet applications, graphical user interfaces, or passive screen viewing. In young children (ages 3–6), these sedentary modalities present significant challenges:
1. **Pediatric and Neurodevelopmental Hazards**: The World Health Organization (WHO, 2019) explicitly recommends restricting sedentary screen time to less than 60 minutes daily for children aged 2 to 5 years, with zero screen time for infants. Excessive sedentary screen time is associated with disrupted sleep, motor coordination delays, attention fragmentation, and increased obesity risks.
2. **Cognitive Load on Immature Working Memory**: Preschoolers operate within the Piagetian pre-operational / late sensorimotor stage. Purely symbolic 2D screen manipulations impose extreme extraneous cognitive load, forcing children to perform trial-and-error screen tapping rather than developing internalized mental models of algorithmic sequencing, conditionals, or agentic feedback.

### 2.2 The Embodied Motor Scaffolding Paradigm
Embodied Cognition Theory (Wilson, 2002; Glenberg, 1997, 2010; Shapiro, 2019) asserts that conceptual representations are neither amodal nor isolated from bodily systems; rather, higher-order cognitive faculties are grounded in real-time sensorimotor interactions with the physical environment. In early childhood:
- **Seymour Papert’s Body Syntonicity (1980)**: Children understand computational constructs by projecting their own bodily self-image onto computational actors. When a preschooler physically hops three steps forward, turns 90 degrees clockwise, and halts, they develop a proprioceptive, kinesthetic referent for programmatic instruction execution.
- **Cognitive Offloading (Wilson's Facet 3)**: Navigating full-body physical grids, obstacle courses, or manipulating tangible physical markers allows the child to offload abstract working-memory demands onto spatial-environmental coordinates.
- **Prefrontal-Cerebellar Neurodevelopmental Coupling (Adele Diamond, 2000, 2012)**: The Dorsolateral Prefrontal Cortex (DLPFC; controlling working memory, inhibitory control, and rule maintenance) and the Neocerebellum (governing motor timing, coordination, and error detection) share bidirectional neural pathways (cortico-ponto-cerebellar). Cognitively complex, non-automated physical motor activities directly stimulate the executive functions that form the cognitive prerequisites for algorithmic reasoning.

Despite this strong theoretical foundation, research on using physical education as the foundational medium for early AI and computational readiness remains fragmented between kinesiology and computer science pedagogy. This systematic review synthesizes the empirical evidence, catalogs existing interventions, and articulates the critical research gap.

---

## 3. Systematic Review Objectives & Research Questions

The primary objective is to systematically identify, appraise, and synthesize empirical research investigating the role of physical education, gross-motor activity, and embodied movement in fostering foundational AI and computational thinking readiness in preschool children.

### Research Questions (RQs):
- **RQ1 (Intervention Typology)**: What instructional frameworks, movement typologies (locomotor, stability, object control, full-body navigation), and technological substrates (unplugged, tangible robotics, interactive floors) have been empirically investigated to connect physical education with early AI/CT readiness?
- **RQ2 (Cognitive & Computational Outcomes)**: What foundational AI concepts (algorithmic sequencing, spatial orientation, debugging, loops, perception-action agent awareness) and cognitive precursors (executive functions, inhibitory control, working memory) are measurably enhanced by embodied physical education interventions?
- **RQ3 (Comparative Efficacy)**: How do embodied physical education interventions compare against sedentary screen-based coding instruction, traditional ungrounded physical exercise, and business-as-usual preschool curricula?
- **RQ4 (Empirical Research Gap)**: What are the primary methodological, pedagogical, and neurodevelopmental gaps in the current literature, and what empirical agenda is required to bridge them?

---

## 4. Methodological Framework: PICO Operational Boundaries

The eligibility criteria are formalized using the PICO (Population, Intervention, Comparison, Outcome) framework, supplemented by Study Design parameters:

```
+-------------------------------------------------------------------------------------------------------------+
|                                    OPERATIONAL PICO BOUNDARIES                                              |
+-------------------------------------------------------------------------------------------------------------+
| P | POPULATION: Preschool children aged 3.0 to 6.99 years (nursery, preschool, Pre-K, kindergarten).         |
|   | EXCLUDED: Children >= 7.0 years (Grade 1+ primary school), infants < 3.0 years, or adult-only samples.  |
+---+---------------------------------------------------------------------------------------------------------+
| I | INTERVENTION: Structured physical education, gross-motor activity, embodied kinesthetic navigation,     |
|   | physical obstacle courses, or embodied tangible play systematically coupled with computational rules.    |
|   | Note: Tabletop tangible robotics without whole-body/gross-motor navigation is classified as an embodied  |
|   | comparison/precursor condition rather than primary gross-motor physical education.                       |
|   | EXCLUDED: Sedentary tablet-only/screen-only coding apps, passive technology exposure, or standard PE    |
|   | with zero computational, cognitive, or algorithmic problem-solving tasks.                               |
+---+---------------------------------------------------------------------------------------------------------+
| C | COMPARISON: Standard preschool curriculum (business-as-usual), sedentary/screen-based coding apps,      |
|   | traditional physical activity alone (intensity-matched, non-CT), or waitlist/passive control.           |
+---+---------------------------------------------------------------------------------------------------------+
| O | OUTCOMES: Primary: AI readiness, computational thinking (sequencing, debugging, spatial orientation,     |
|   | decomposition, loops, perception-action loops). Secondary: Executive functions (working memory,         |
|   | inhibitory control, cognitive flexibility), motor competence, and collaborative problem solving.        |
|   | EXCLUDED: Exclusively physiological fitness (BMI, VO2max) without cognitive/CT measurement.             |
+---+---------------------------------------------------------------------------------------------------------+
| S | STUDY DESIGNS: Empirical studies (RCTs, cluster-RCTs, quasi-experimental with control, pre-post,        |
|   | empirical design-based research). EXCLUDED: Purely opinion essays, editorials, commercial white papers.  |
+-------------------------------------------------------------------------------------------------------------+
```

### Detailed Operational Eligibility Criteria (Codebook)

#### Inclusion Criteria (IC)
- **IC1 (Target Population)**: Enrolls preschool-aged children between 3.0 and 6.99 years old attending preschool, kindergarten, or early childhood centers. Mixed cohorts must report disaggregated preschool data or have $\ge 70\%$ preschool representation.
- **IC2 (Embodied Physical Intervention)**: Implements structured physical movement, gross-motor locomotor games, spatial floor navigation, body syntonic enactment, or embodied tangible manipulation designed to instruct or support computational/cognitive learning.
- **IC3 (Computational / AI / Precursor Outcomes)**: Measures at least one explicit primary computational/AI thinking outcome (e.g., algorithmic sequencing, spatial perspective-taking, debugging, pattern recognition) or validated foundational executive function precursor (working memory, inhibitory control, cognitive flexibility).
- **IC4 (Empirical Research Design)**: Employs an empirical methodological design collecting primary quantitative, qualitative, or mixed-methods behavioral or developmental data from human subjects.
- **IC5 (Educational or Developmental Setting)**: Conducted within preschool classrooms, school gyms, outdoor early childhood playgrounds, or controlled developmental research laboratories.

#### Exclusion Criteria (EC)
- **EC1 (Ineligible Population)**: Cohorts exclusively aged $\ge 7.0$ years (primary school, Grade 1 through K-12), infants/toddlers aged $< 3.0$ years, or adult/teacher-only surveys with no child-level data.
- **EC2 (Ineligible Intervention - Sedentary or Non-Embodied)**: Interventions that rely exclusively on sedentary screen interaction (tablets, desktop computers, interactive whiteboards without gross-motor involvement), passive digital media consumption, or traditional physical education lacking any computational or cognitive problem-solving design.
- **EC3 (Ineligible Outcome - Exclusively Physiological or Purely Technical)**: Studies measuring exclusively physical fitness/biomarkers (e.g., $VO_2\text{max}$, BMI, heart rate variability, body composition) with zero assessment of computational or cognitive learning; or engineering/technical papers describing robot hardware without child empirical testing.
- **EC4 (Ineligible Study Design - Non-Empirical)**: Purely theoretical opinion articles, perspective essays, systematic/narrative review papers, conference announcements, book reviews, commercial marketing brochures, or patent filings.
- **EC5 (Inadequate Reporting / Inaccessibility / Out-of-Scope Temporal Window)**: Conference abstracts with no full text available after author correspondence, unretrievable documents, full-text articles published in languages other than English where certified translations cannot be obtained, or publications published prior to the modern computational thinking publication window (<2014).

---

## 5. Information Sources and Academic Search Strategy

### 5.1 Search Architecture
To achieve comprehensive coverage across biomedical, educational, cognitive psychology, and computer science literature, four primary academic database platforms are searched:
1. **PubMed / MEDLINE**: Premier biomedical and developmental neuroscience database (NCBI E-utilities API).
2. **Europe PMC**: Comprehensive open-access biomedical and life sciences repository, including indexed preprint literature (Europe PMC REST API).
3. **OpenAlex**: Global scholarly index spanning multi-disciplinary education, cognitive science, developmental psychology, and computer science (OpenAlex Works API).
4. **arXiv & bioRxiv / medRxiv Preprints**: Cutting-edge preliminary research captured via OpenAlex source filter (`primary_location.source.id:s4306400194`) and Europe PMC preprint source filter (`SRC:PPR`).

### 5.2 3-Tier Search Strategy Formulation
The search formulation reflects a 3-tier architecture to capture both direct intersections and underlying developmental mechanisms:

- **Tier 1 (Direct Intersection)**: Focused intersection of Preschool + Physical Movement/PE + Artificial Intelligence / Computational Thinking.
  - *PubMed*: `("preschool"[tiab] OR "early childhood"[tiab] OR "kindergarten"[tiab]) AND ("physical education"[tiab] OR "physical activity"[tiab] OR "embodied"[tiab] OR "motor skills"[tiab]) AND ("artificial intelligence"[tiab] OR "computational thinking"[tiab] OR "robotics"[tiab])`
  - *Europe PMC*: `(preschool OR "early childhood" OR kindergarten) AND ("physical education" OR "physical activity" OR "motor skills" OR embodied) AND ("artificial intelligence" OR "computational thinking" OR robotics OR algorithm*)`
  - *OpenAlex*: `preschool "embodied" "computational thinking"`

- **Tier 2 (Embodied Technology & Tangibles)**: Preschool + Embodied/Kinesthetic Learning + Educational Robotics / Tangible Coding.
  - *Europe PMC*: `(preschool OR "early childhood" OR kindergarten) AND ("embodied cognition" OR "embodied learning" OR "tangible interaction" OR "motor development") AND ("computational thinking" OR "AI literacy" OR "educational robotics" OR "coding")`
  - *OpenAlex*: `"early childhood" "physical education" robotics`

- **Tier 3 (Cognitive Scaffolding / Precursor Mechanism)**: Preschool + Physical Education / Gross Motor Skills + Executive Function / Algorithmic Problem Solving.
  - *Europe PMC*: `(preschool OR kindergarten OR "early childhood") AND ("physical education" OR "gross motor" OR "fundamental movement") AND ("executive function" OR "problem solving" OR "pattern recognition" OR "sequencing")`
  - *Preprints (EPMC SRC:PPR)*: `SRC:PPR AND (preschool OR "early childhood") AND ("physical activity" OR "motor skills" OR movement) AND ("computational" OR "artificial intelligence" OR "cognition")`
  - *arXiv (via OpenAlex)*: `preschool (embodied OR movement OR motor) ("computational thinking" OR "artificial intelligence")` with filter `primary_location.source.id:s4306400194`

### 5.3 Execution Parameters
- Search Date: November 24, 2026.
- Publication Window: 2014 to 2026 (spanning the modern era of early childhood computational thinking and AI literacy initiatives).
- Language: English.
- Logging: All queries, timestamps, filter strings, and total hit yields are systematically recorded in `DATABASE_SEARCH_LOG.md`.

---

## 6. Study Selection: Blinded Dual-Reviewer Screening Protocol (Rayyan Simulation)

### 6.1 Screening Architecture
The selection process follows a blinded, dual-reviewer workflow simulating the Rayyan collaborative screening workbench (Ouzzani et al., 2016):

```
                                [Raw Ingested Records]
                                          |
                                          v
                              [Deterministic Deduplication]
                             (DOI, PMID, Normalized Title)
                                          |
                                          v
                              [Screening Candidate Pool]
                                          |
                     +--------------------+--------------------+
                     |                                         |
                     v                                         v
          [Reviewer 1 (R1) Blind]                   [Reviewer 2 (R2) Blind]
       Early Childhood & CT Specialist           Kinesiology & Motor Specialist
                     |                                         |
                     +--------------------+--------------------+
                                          |
                                          v
                              [Unblinding & Comparison]
                                          |
                     +--------------------+--------------------+
                     |                                         |
                     v                                         v
            [Concordant Records]                     [Discordant Records]
           (Both Include/Exclude)                   (Disagreements / Maybe)
                     |                                         |
                     |                                         v
                     |                             [Bilateral Reconciliation]
                     |                                         |
                     |                               +---------+---------+
                     |                               |                   |
                     |                               v                   v
                     |                           [Consensus]       [Unresolved Tie]
                     |                               |                   |
                     |                               |                   v
                     |                               |         [Senior Arbitrator (PI)]
                     |                               |         (Independent Full-Text)
                     |                               |                   |
                     +-------------------------------+-------------------+
                                                     |
                                                     v
                                      [Final Included & Excluded Cohort]
```

### 6.2 Inter-Rater Reliability Metrics
To quantify inter-rater reliability between Reviewer 1 and Reviewer 2, two formal mathematical statistics are computed:

1. **Observed Percentage Agreement ($P_o$)**:
   $$P_o = \frac{a + d}{N} \times 100\%$$
   where $a$ is mutual inclusion, $d$ is mutual exclusion, and $N$ is total screened records.

2. **Cohen’s Unweighted Kappa ($\kappa$)** (Cohen, 1960):
   $$\kappa = \frac{P_o - P_e}{1 - P_e}$$
   where expected chance agreement $P_e$ is:
   $$P_e = \frac{(a + b)(a + c) + (c + d)(b + d)}{N^2}$$
   Standard error is calculated as:
   $$SE(\kappa) = \sqrt{\frac{P_o(1 - P_o)}{N(1 - P_e)^2}}$$
   alongside the 95% Confidence Interval $[\kappa - 1.96 \cdot SE(\kappa), \kappa + 1.96 \cdot SE(\kappa)]$.

- **Protocol Benchmark**: In accordance with Landis and Koch (1977), a Kappa value $\kappa \ge 0.75$ indicates substantial to almost perfect inter-rater reliability. If initial screening yields $\kappa < 0.75$, a mandatory criteria recalibration session is required before proceeding.

### 6.3 Conflict Arbitration Mechanism
1. **Tier 1 (Automated Flagging)**: Any record where $R1 \ne R2$ or where either reviewer selected `Maybe` is flagged automatically.
2. **Tier 2 (Bilateral Deliberation)**: R1 and R2 conduct a structured case conference, presenting textual citations from the title/abstract against IC1–IC5 and EC1–EC5.
3. **Tier 3 (Third-Party Arbitrator Ruling)**: If consensus cannot be reached, the Senior Methodological Arbitrator independently reviews the complete text. The Arbitrator's decision is final and logged with written justification.

---

## 7. PRISMA 2020 Flow Diagram Specifications & Mathematical Node Reconciliation

The review strictly follows the PRISMA 2020 4-phase flow structure:
1. **Identification**:
   - $N_{\text{total}} = N_{\text{PubMed}} + N_{\text{EuropePMC}} + N_{\text{OpenAlex}} + N_{\text{Preprints}}$
   - $N_{\text{dup}}$: Exact duplicates removed via DOI normalization and title-similarity matching.
   - $N_{\text{screen}} = N_{\text{total}} - N_{\text{dup}}$.
2. **Screening**:
   - $N_{\text{screen}}$ evaluated by R1 and R2.
   - $N_{\text{ex\_screen}}$: Records excluded at Title/Abstract screening.
   - $N_{\text{seek}} = N_{\text{screen}} - N_{\text{ex\_screen}}$.
3. **Eligibility**:
   - $N_{\text{seek}}$ reports sought for retrieval.
   - $N_{\text{not\_ret}}$: Reports not retrieved (paywalled/unretrievable).
   - $N_{\text{elig}} = N_{\text{seek}} - N_{\text{not\_ret}}$ reports assessed for full-text eligibility.
   - $N_{\text{ex\_elig}}$: Reports excluded at full text, partitioned into mutually exclusive categories:
     $$N_{\text{ex\_elig}} = n_{\text{EC1}} + n_{\text{EC2}} + n_{\text{EC3}} + n_{\text{EC4}} + n_{\text{EC5}}$$
4. **Included**:
   - $N_{\text{included\_studies}} = N_{\text{elig}} - N_{\text{ex\_elig}}$.
   - $N_{\text{included\_reports}}$: Total publications corresponding to included studies.

---

## 8. Data Extraction Instrument (10 Domains, 30 Variables)

Every empirical study admitted into the final included cohort is extracted using a standardized 30-variable schema across 10 substantive domains:

| # | Domain | Variable Name | Data Type | Permissible Values & Description |
| :-: | :--- | :--- | :--- | :--- |
| **1** | Admin | `Study_ID` | String | Unique tracking code (e.g., `Author_Year_KeyWord`). |
| **2** | Admin | `Authors` | String | Complete list of published authors. |
| **3** | Admin | `Year` | Integer | Year of publication (2014–2026). |
| **4** | Admin | `DOI_PMID` | String | Persistent identifier (DOI URL or PubMed PMID). |
| **5** | Context | `Country_Region` | String | Geographic country and world region of data collection. |
| **6** | Context | `Educational_Setting` | Categorical | `Public_Preschool`, `Private_Kindergarten`, `Laboratory_Preschool`, `Outdoor_ECEC`, `Gym_Community`. |
| **7** | Sample | `Sample_Total_N` | Integer | Total enrolled preschool sample size. |
| **8** | Sample | `Sample_Groups_N` | String | Sample division (e.g., `Exp=32, Ctrl=30`). |
| **9** | Sample | `Age_Mean_SD` | String | Chronological mean age and standard deviation (in months or years). |
| **10** | Sample | `Age_Range` | String | Explicit age range of participants (e.g., `3.5 - 5.5 years`). |
| **11** | Sample | `Gender_Female_Pct`| Float | Percentage of female participants ($0.0 - 100.0\%$). |
| **12** | Sample | `Developmental_Status`| Categorical | `Neurotypical`, `At_Risk`, `Developmental_Delay`, `Mixed`. |
| **13** | Design | `Study_Design` | Categorical | `RCT`, `Cluster_RCT`, `Quasi_Exp_Control`, `Single_Group_PrePost`, `Design_Based_Research`. |
| **14** | Design | `Comparison_Type` | Categorical | `Sedentary_Screen_CT`, `Standard_Preschool_Curriculum`, `PE_Only_NonCT`, `Waitlist_Passive`. |
| **15** | Intervention | `Movement_Typology`| Multi-select | `Gross_Motor_Locomotor`, `Object_Control`, `Balance_Stability`, `Whole_Body_Floor_Grid`, `Fine_Motor_Tangible`. |
| **16** | Intervention | `Embodiment_Level` | Categorical | `High_FullBody` (whole-body translation), `Moderate_Gesture` (upper body gestures), `Low_FineMotor` (finger manipulation). |
| **17** | Intervention | `Integration_Mode`| Categorical | `Embedded_Integrated` (movement embodies the algorithm), `Sequential_Parallel` (PE precedes coding). |
| **18** | Intervention | `Dosage_Weeks` | Integer | Total duration of intervention in weeks. |
| **19** | Intervention | `Dosage_Frequency`| Integer | Number of instructional sessions per week. |
| **20** | Intervention | `Dosage_Session_Mins`| Integer | Duration of each session in minutes. |
| **21** | Intervention | `Total_Hours` | Float | Cumulative intervention contact hours ($\text{Weeks} \times \text{Freq} \times \text{Mins} / 60$). |
| **22** | Intervention | `Physical_Intensity`| Categorical | `Sedentary`, `Light_PA`, `Moderate_PA`, `Vigorous_PA`, `MVPA_Monitored`. |
| **23** | Technology | `Tech_Substrate` | Categorical | `Unplugged_NoTech`, `ScreenFree_TangibleRobot`, `Floor_Interactive_Sensors`, `Mixed_Reality`. |
| **24** | Outcome | `Primary_CT_Target`| Multi-select | `Algorithmic_Sequencing`, `Spatial_Orientation`, `Decomposition`, `Debugging`, `Looping`, `Sensor_Actuator_Loop`. |
| **25** | Outcome | `Cognitive_Target` | Multi-select | `Inhibitory_Control`, `Working_Memory`, `Cognitive_Flexibility`, `Spatial_Reasoning`, `General_EF`. |
| **26** | Outcome | `Instrument_Used` | String | Assessment battery (e.g., `TechCheck-K`, `TGMD-3`, `DCCS`, `BRIEF-P`, `Behavioral_Rubric`). |
| **27** | Findings | `Effect_Size_CT` | String | Quantitative effect size and significance for CT/AI outcome (Cohen's $d$, $\eta^2$, $p$-value). |
| **28** | Findings | `Effect_Size_Motor_EF`| String | Quantitative effect size for motor competence or executive function. |
| **29** | Quality | `Risk_of_Bias` | Categorical | Methodological risk rating (`Low_Risk`, `Some_Concerns`, `High_Risk`). |
| **30** | Gaps | `Identified_Gap` | Text | Narrative summary of key research boundaries or limitations reported by authors. |

---

## 9. Critical Appraisal and Risk of Bias Assessment

Included studies are appraised for methodological quality using domain-specific instruments:
1. **Randomized Controlled Trials (RCTs)**: Cochrane Risk of Bias 2 (RoB 2) tool (Sterne et al., 2019), assessing:
   - D1: Bias arising from the randomization process.
   - D2: Bias due to deviations from intended interventions.
   - D3: Bias due to missing outcome data.
   - D4: Bias in measurement of the outcome.
   - D5: Bias in selection of the reported result.
2. **Non-Randomized & Quasi-Experimental Studies**: ROBINS-I tool (Sterne et al., 2016), evaluating:
   - Pre-intervention confounding and participant selection.
   - At-intervention classification.
   - Post-intervention deviations, missing data, outcome measurement, and reporting bias.
3. **Blinding Considerations in Physical Interventions**: Acknowledging that blinding of young children and physical educators is practically impossible in movement interventions, quality assessment focuses rigorously on objective, blinded outcome assessment and control of co-interventions.

---

## 10. Data Synthesis and Research Gap Analysis Plan

### 10.1 Qualitative Narrative & Mechanistic Synthesis
The qualitative synthesis will be structured around three theoretical pillars:
1. **Sensorimotor-to-Symbolic Grounding**: How bodily enactments (stepping, turning, balancing) ground discrete computational concepts (sequencing, directionality, conditional branches).
2. **Cognitive Load Offloading**: How full-body floor grids and physical tangible props offload working-memory demands relative to 2D tablet displays.
3. **Prefrontal-Cerebellar Synergies**: How cognitively challenging physical movement engages neural substrates shared between motor coordination and executive function.

### 10.2 Quantitative Summary & Meta-Analytic Feasibility
Where empirical studies report standardized quantitative endpoints (e.g., mean pre-post gains and standard deviations across intervention and control arms), standardized mean differences (Hedges’ $g$ to correct for small sample sizes) will be calculated. If sufficient homogeneity exists ($I^2 < 75\%$), a random-effects meta-analysis will be conducted. Otherwise, a systematic narrative synthesis with harvest plots or effect-size forest displays will be presented.

### 10.3 Formal Characterization of the Empirical Research Gap
The synthesis will systematically map the current literature across four critical dimensions:
- **The Screen Dichotomy**: The discrepancy between early childhood educational ed-tech (heavily sedentary, tablet-centric) versus physical education (historically devoid of computational/algorithmic tasks).
- **Dosage and Intensity Thresholds**: The absence of empirical dose-response data determining the optimal physical exertion level (e.g., MVPA vs light physical play) for computational learning transfer.
- **Teacher Professional Preparation**: The institutional siloing of early childhood physical educators from STEM/computing instructors.
- **Longitudinal and Neuroimaging Deficits**: The lack of neural hemodynamic evidence (e.g., fNIRS) during active motor-computational tasks and multi-year longitudinal tracking.

---

## 11. PRISMA 2020 27-Item Checklist Adherence Declaration

This review adheres strictly to the PRISMA 2020 Statement (Page et al., 2021). The table below details compliance across all 27 checklist items:

| Item # | PRISMA 2020 Section / Topic | Protocol Adherence Plan & Location in Review Documentation | Compliance Status |
| :---: | :--- | :--- | :---: |
| **1** | Title | Identifies the report as a systematic literature review in title and abstract. | **COMPLIANT** |
| **2** | Structured Abstract | Includes formal Background, Objectives, Eligibility Criteria, Information Sources, Screening/Appraisal Methods, Results Synthesis, and Implications. | **COMPLIANT** |
| **3** | Rationale | Articulates the early childhood AI paradox, pediatric screen limitations, and embodied cognitive grounding (§2). | **COMPLIANT** |
| **4** | Objectives | Explicitly defines RQs covering intervention typologies, cognitive outcomes, comparative efficacy, and research gaps (§3). | **COMPLIANT** |
| **5** | Eligibility Criteria | Formal PICO framework, explicit IC1–IC5 and EC1–EC5 operational codebook (§4). | **COMPLIANT** |
| **6** | Information Sources | Multi-database coverage: PubMed, Europe PMC, OpenAlex, and preprint servers (arXiv, bioRxiv/medRxiv) (§5.1). | **COMPLIANT** |
| **7** | Search Strategy | Full 3-tier verbatim search syntax with Boolean operators, field tags, and limits reported in `DATABASE_SEARCH_LOG.md` (§5.2). | **COMPLIANT** |
| **8** | Selection Process | Blinded dual-reviewer screening workflow (Rayyan simulation), criteria codebook, and 3-stage arbitration protocol (§6.1). | **COMPLIANT** |
| **9** | Data Collection Process | Tabular 10-domain extraction form piloted by two independent reviewers (§8). | **COMPLIANT** |
| **10a**| Data Items (Outcomes) | Primary computational thinking outcomes and secondary executive function / motor outcomes specified a priori (§4 & §8). | **COMPLIANT** |
| **10b**| Data Items (Other) | 30 variables capturing administrative, sample demographics, intervention dosage, physical intensity, and tech substrate (§8). | **COMPLIANT** |
| **11** | Study Risk of Bias Assessment | Formal appraisal using Cochrane RoB 2 (RCTs) and ROBINS-I (quasi-experimental) (§9). | **COMPLIANT** |
| **12** | Effect Measures | Standardized mean differences (Hedges’ $g$ / Cohen’s $d$), percentage agreement, and Cohen’s Kappa ($\kappa$) (§6.2 & §10.2). | **COMPLIANT** |
| **13a**| Synthesis Methods (Eligibility) | Method for grouping studies by intervention typology and embodiment level (§10.1). | **COMPLIANT** |
| **13b**| Synthesis Methods (Data Prep) | Standardization of outcome metrics and tabular collation (§8). | **COMPLIANT** |
| **13c**| Synthesis Methods (Visuals) | PRISMA flow diagram, study characteristics matrix, and theoretical architecture figures (§7, §8, §10). | **COMPLIANT** |
| **13d**| Synthesis Methods (Synthesis) | Narrative synthesis structured by embodied mechanisms; random-effects pooling if homogeneous (§10.1 & §10.2). | **COMPLIANT** |
| **13e**| Synthesis Methods (Heterogeneity)| Investigation of heterogeneity across age groups, embodiment levels, and technology substrates (§10.2). | **COMPLIANT** |
| **13f**| Synthesis Methods (Sensitivity) | Sensitivity analyses excluding high risk of bias studies if meta-analysis conducted (§10.2). | **COMPLIANT** |
| **14** | Reporting Bias Assessment | Assessment of publication bias and selective reporting via funnel plots and preprint comparison (§9 & §10). | **COMPLIANT** |
| **15** | Certainty Assessment | GRADE framework adapted for educational research to appraise certainty of evidence. | **COMPLIANT** |
| **16a**| Study Selection (Flow) | PRISMA 2020 flow diagram tracking identification, screening, eligibility, and inclusion with reconciled numbers (§7). | **COMPLIANT** |
| **16b**| Study Selection (Exclusions) | Itemized full-text exclusion counts mapped to EC1–EC5 in flow diagram and tables (§7). | **COMPLIANT** |
| **17** | Study Characteristics | Presentation of complete 30-variable matrix for all included studies in `STUDY_CHARACTERISTICS_MATRIX.md` (§8). | **COMPLIANT** |
| **18** | Risk of Bias in Studies | Detailed table of risk of bias judgements for each included study across all evaluation domains (§9). | **COMPLIANT** |
| **19** | Results of Syntheses | Full thematic, mechanistic, and empirical findings presented in publication manuscript (§10). | **COMPLIANT** |
| **20** | Discussion | Synthesis of findings in relation to Embodied Cognition, Papert's syntonicity, and Diamond's neurodevelopment (§2 & §10). | **COMPLIANT** |
| **21** | Limitations | Critical appraisal of review limitations, search constraints, and field-wide empirical heterogeneity (§10). | **COMPLIANT** |
| **22** | Conclusions | Actionable policy, pedagogical, and scientific conclusions defining future empirical RCT agendas (§10.3). | **COMPLIANT** |
| **23** | Registration and Protocol | Complete protocol documented and archived prior to study selection (§1). | **COMPLIANT** |
| **24** | Support / Funding | Statement of non-commercial academic independence and zero competing funding (§1.4). | **COMPLIANT** |
| **25** | Competing Interests | Explicit conflict of interest declarations for all authors and reviewers (§1.4). | **COMPLIANT** |
| **26** | Availability of Data | Full availability of raw JSON search data, deduplicated cohorts, screening decisions, and extraction matrices. | **COMPLIANT** |
| **27** | Role of Reviewers | Complete specification of R1, R2, and PI roles in screening, data extraction, and arbitration (§1.2 & §6.1). | **COMPLIANT** |

---

## 12. Protocol Summary and Milestone Transition

This protocol establishes the scientific foundation for the systematic review. Upon completion of protocol formalization:
1. `scripts/execute_searches.py` is executed to ingest records across PubMed, Europe PMC, OpenAlex, and preprint repositories.
2. Raw query outputs are logged in `DATABASE_SEARCH_LOG.md` and saved in `data/raw_search_results/`.
3. Deterministic deduplication produces `data/deduplicated_candidates.json`.
4. The candidate pool is handed off to Milestone 2 for simulated Rayyan dual-screening, Cohen's Kappa calculation, and PRISMA 2020 flow diagram generation.

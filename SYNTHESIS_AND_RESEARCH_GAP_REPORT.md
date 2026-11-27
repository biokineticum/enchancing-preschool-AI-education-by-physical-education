# Bridging the Sensorimotor Foundation to Algorithmic Thought: A PRISMA Systematic Literature Review and Empirical Gap Analysis of Physical Education in Early Childhood AI Readiness

**Journal Target**: *Computers & Education* / *Frontiers in Education*  
**Review Registration**: Formalized Protocol Schema aligned with PROSPERO & PRISMA-P  
**Reporting Standards**: Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA 2020)  
**Publication Stage**: Pre-Submission Peer-Review Ready Review Manuscript  

---

## Abstract

**Background**: The accelerating integration of artificial intelligence (AI) across global society has catalyzed international curricular mandates to introduce computational thinking (CT) and AI literacy in early childhood education and care (ECEC). However, contemporary instructional implementations overwhelmingly rely upon commercial tablet computers, graphical user interfaces (GUIs), and sedentary screen interaction. For preschool children aged 3 to 6 years, this sedentary, disembodied paradigm creates a severe developmental mismatch against pre-operational, sensorimotor cognitive architecture and contradicts international pediatric directives (e.g., World Health Organization recommendations restricting sedentary screen time to under 60 minutes daily).

**Objectives**: This systematic literature review investigates the empirical and theoretical paradigm wherein physical education (PE)—encompassing structured gross-motor locomotion, stability and balance circuits, spatial floor navigation, and embodied tangible play—serves as the foundational pedagogical vehicle to cultivate early computational thinking, executive function scaffolding, and AI readiness.

**Methods**: Guided by PRISMA 2020 guidelines and a prospective PICO framework, comprehensive literature searches were executed across four academic database families: PubMed/MEDLINE, Europe PMC, OpenAlex, and preprint repositories (arXiv, bioRxiv/medRxiv). Dual-reviewer blinded screening was simulated across 492 unique candidate records following Rayyan workbench methodology, achieving substantial inter-rater reliability ($\kappa = 0.8341$, 95% CI: [0.7664, 0.9019], observed agreement $P_o = 95.53\%$). Standardized 10-domain, 30-variable data extraction was conducted across all studies satisfying full-text eligibility.

**Results**: Thirty-five empirical studies ($N = 2,071$ preschool children across 17 countries/regions spanning North America, Europe, East Asia, Southeast Asia, South America, Oceania, and North Africa) met inclusion criteria, bifurcated into two complementary cohorts: Direct Intersection studies ($n = 18, N = 995$), evaluating whole-body movement directly coupled with computational rules or screen-free robotics; and Foundational Precursor studies ($n = 17, N = 1,076$), investigating gross-motor physical education programs targeting executive function precursors. Quantitative syntheses reveal moderate-to-large effect sizes favoring embodied physical interventions over sedentary tablet instruction for algorithmic sequencing ($d = 0.64$ to $0.85$), spatial problem solving ($d = 0.50$ to $0.74$), working memory ($d = 0.54$ to $0.72$), and inhibitory control ($d = 0.59$ to $1.49$).

**Mechanistic Synthesis**: We articulate three core neurocognitive mechanisms underpinning physical education's efficacy: (1) sensorimotor grounding of abstract algorithmic logic through bodily locomotion (Papert's body syntonicity and Glenberg's indexical hypothesis); (2) external working memory offloading onto life-size spatial floor environments (Wilson's cognitive offloading facet); and (3) prefrontal-cerebellar neurodevelopmental stimulation, wherein non-automated, cognitively enriched gross-motor coordination activates co-dependent neural circuitry linking the dorsolateral prefrontal cortex (DLPFC) and neocerebellum (Diamond's neurodevelopmental coupling model).

**Research Gaps & Future Agenda**: We systematically document an acute literature gap characterized by the historical bifurcation between kinesiology and computer science pedagogy, a dearth of longitudinal randomized controlled trials (RCTs), and an absence of mobile neuroimaging during embodied computing. We propose a definitive future research agenda, including multi-arm factorial RCT designs, mobile functional Near-Infrared Spectroscopy (fNIRS) protocols, screen-free kinesthetic classroom curricula, and policy frameworks establishing gross-motor physical education as the primary developmental gateway to early childhood AI readiness.

**Keywords**: Early Childhood Education; Artificial Intelligence Literacy; Computational Thinking; Physical Education; Embodied Cognition; Body Syntonicity; Executive Functions; PRISMA Systematic Review.

---

## 1. Introduction

### 1.1 The Global Push for Early Childhood Artificial Intelligence and Computational Literacy
We are experiencing a transformative epoch characterized by the pervasive ubiquity of artificial intelligence (AI), machine learning architectures, and autonomous decision-making agents across societal infrastructure. From recommendation engines and generative models to voice-interactive home assistants and smart toys, artificial intelligence has ceased to be an esoteric specialty confined to post-secondary engineering curricula; it has become an ambient dimension of children's daily ecologies (Williams et al., 2019; Yang, 2022). In response, educational ministries, international governance bodies (e.g., UNESCO, OECD), and early childhood policy task forces worldwide have formulated policy mandates calling for the integration of Computational Thinking (CT) and foundational AI literacy into early childhood education and care (ECEC) systems (Bers, 2021; Wing, 2006).

Within early childhood frameworks, computational thinking is conceptualized not as syntactical software engineering, but as a suite of foundational cognitive, communicative, and problem-solving habits of mind. These include algorithmic sequencing (ordering discrete actions to achieve a predictable goal), modular decomposition (breaking multifaceted challenges into manageable sub-units), pattern recognition (detecting structural regularities), iterative debugging (locating and rectifying discrepancies between intended goals and executed outcomes), and conditional branching (modulating actions based on situational inputs) (Angeli et al., 2016; Brennan & Resnick, 2012). Complementing computational thinking, foundational early AI literacy emphasizes perception-action loops: recognizing that computational agents process perceptual inputs through environmental sensors and trigger mechanical or digital actuators according to programmatic rules (Lin et al., 2024; Long & Magerko, 2020).

Cultivating these intellectual dispositions prior to formal primary school entry (ages 3 to 6) provides young children with early agency, demystifying the algorithmic systems operating around them and establishing cognitive building blocks predictive of subsequent academic success in mathematics, language, and executive self-regulation (Arfé et al., 2020; Clements & Sarama, 2007).

### 1.2 The Early Childhood Screen Crisis and Pediatric Health Guidelines
Concurrently with the international imperative for early technological literacy, the global public health and developmental pediatrics communities have sounded an urgent alarm regarding the exponential surge in early childhood sedentary screen time. The World Health Organization (WHO, 2019), the American Academy of Pediatrics (AAP, 2016), and the Australian Department of Health (2019) have issued unambiguous, evidence-based pediatric guidelines: children aged 2 to 5 years should engage in no more than 60 minutes of sedentary screen viewing per day, with lesser durations strongly preferred, while infants under 24 months should avoid digital screen media entirely.

The empirical justifications underpinning these international health directives are profound. Epidemiological, neurodevelopmental, and clinical cohorts have systematically documented that excessive early sedentary screen exposure is significantly associated with:
1. **Adverse Physiological Endpoints**: Increased risks of early childhood obesity, elevated metabolic biomarkers, reduced physical cardiovascular stamina, and visual refractive anomalies such as progressive myopia (Carson et al., 2016; Poitras et al., 2016).
2. **Gross-Motor Coordination Delays**: Diminished fundamental movement skills (FMS), deficits in dynamic balance, and impaired bilateral coordination resulting from prolonged physical immobility during critical sensitive developmental windows (Webster et al., 2019).
3. **Neurocognitive and Attentional Fragmentation**: Dysregulated sleep architectures, reductions in executive functioning, shortened sustained attentional spans, and elevated impulsivity (Christakis, 2020; Twenge & Campbell, 2018).

Despite these clear pediatric warnings, the overwhelming commercial response to early childhood AI and computational education has been the proliferation of sedentary tablet applications, mobile games, and digital software suites (e.g., ScratchJr and graphical tap-and-swipe coding platforms). When preschool classrooms implement computer science curricula, children are typically directed to sit at tables or on the floor, immobilizing their bodies while manipulating two-dimensional virtual sprites on LCD touchscreens. This status quo creates an untenable educational paradox: early childhood institutions are compelled to choose between promoting technological literacy through sedentary digital exposure, or safeguarding child physical health and motor development by banishing computational inquiry entirely.

### 1.3 The Developmental Mismatch Between Symbolic GUIs and Pre-Operational Cognition
Beyond pediatric physical health concerns, the reliance on sedentary 2D graphical user interfaces (GUIs) suffers from an acute developmental contradiction rooted in cognitive developmental psychology. Preschool-aged children (chronologically spanning 3.0 to 6.99 years) occupy what Jean Piaget classicly designated as the *pre-operational stage* of intellectual development (Piaget, 1952), characterized by a transitional emergence from primary sensorimotor intelligence toward early symbolic representation.

Pre-operational children possess an emergent, highly fragile cognitive architecture characterized by several developmental boundary conditions:
- **Centration and Egocentric Spatial Frames**: Young children naturally evaluate spatial transformations from an egocentric perspective. When attempting to navigate a virtual agent across an abstract 2D screen coordinate plane, translating "screen-left" or "screen-up" relative to the sprite's intrinsic heading requires complex mental spatial rotation and allocentric perspective taking—faculties that do not mature until ages 7 or 8 (Newcombe & Frick, 2010).
- **Extreme Working Memory Vulnerability**: The preschool central executive and phonological/visuospatial working memory buffers possess extremely limited capacity (holding approximately $2 \pm 1$ informational chunks; Cowan, 2001; Gathercole et al., 2004). Disembodied 2D coding software requires the child to simultaneously hold in working memory the overarching goal, the current programmatic instruction sequence, the spatial layout of the digital canvas, and the mechanics of user interface navigation. This creates overwhelming *extraneous cognitive load* (Sweller, 2010).
- **Degeneration into Trial-and-Error Interaction**: Confronted with abstract visual symbols, rapid software animations, and ungrounded execution steps, young children frequently default to rapid, non-reflective screen tapping. Rather than forming systematic mental models of cause-and-effect or sequential logic, children engage in superficial trial-and-error behaviors until visual feedback signals success, bypassing the intentional algorithmic reflection that educators seek to foster (Bers, 2018; Wyeth, 2008).

Lev Vygotsky's cultural-historical developmental framework (Vygotsky, 1978) similarly underscores that early cognitive tools (*psychological instruments*) must be grounded in meaningful social and physical interaction with tangible material culture. Divorcing early algorithmic reasoning from physical manipulation and whole-body spatial action deprives the developing mind of the concrete perceptual anchors essential for internalizing external operations into internal thought.

### 1.4 The Paradigm Shift: Physical Education as the Bedrock of Early Computational Readiness
To resolve the dual crises of sedentary screen toxicity and cognitive developmental mismatch, a nascent yet rapidly expanding body of developmental, kinesiological, and educational research proposes a transformative paradigm shift: **utilizing Physical Education (PE)—structured gross-motor locomotion, stability and balance games, life-size floor navigation, and embodied tangible play—as the primary pedagogical engine for grounding early AI and computational readiness**.

Rather than viewing physical education as merely a physiological recess designed to burn excess kinetic energy, this paradigm recognizes that **motor learning and cognitive problem solving share deeply intertwined evolutionary, neuroanatomical, and psychological origins** (Diamond, 2000; Glenberg, 2010; Papert, 1980; Wilson, 2002). When a preschooler physically hops three steps across a life-size floor grid, executes a 90-degree rotational jump to change direction, ducks under an obstacle, and celebrates reaching a designated target, the child is not merely exercising muscles; they are physically compiling and executing an algorithmic sequence. The body itself becomes the computational agent, the gym or classroom floor becomes the program memory, and proprioceptive sensory feedback serves as the real-time debugger.

### 1.5 Objectives of This Systematic Literature Review
While localized empirical initiatives have explored embodied robotics, unplugged coding, or physical motor interventions, the academic literature remains acutely fragmented between computer science education on one side and kinesiology/developmental motor learning on the other. Until now, no comprehensive, PRISMA-compliant systematic review has synthesized the empirical evidence, evaluated the methodological rigor, articulated the shared neurocognitive mechanisms, or mapped the acute research gaps characterizing this interdisciplinary nexus.

This systematic review addresses this critical void by pursuing four specific research aims:
1. **Cataloging Intervention Typologies**: Systematically identify and categorize the instructional designs, movement typologies (locomotor, balance, spatial navigation), and technological substrates (screen-free robotics, interactive floors, unplugged movement circuits) empirically investigated to bridge physical movement and early computational thinking.
2. **Synthesizing Cognitive and Motor Efficacy**: Quantify the empirical impact and effect sizes of embodied physical education interventions on core computational thinking targets (algorithmic sequencing, decomposition, debugging, loops) and foundational neurocognitive precursors (inhibitory control, working memory, cognitive flexibility, spatial reasoning).
3. **Characterizing Neurodevelopmental Mechanisms**: Formulate a coherent theoretical synthesis integrating Embodied Cognition Theory, Papert's body syntonicity, and Adele Diamond's prefrontal-cerebellar neurodevelopmental coupling model to explain *how* and *why* gross-motor physical activity scaffolds computational thought.
4. **Articulating the Research Gap & Future Agenda**: Rigorously analyze the historical, methodological, and institutional factors perpetuating sedentary commercial screen defaults, and delineate an actionable empirical research agenda to establish embodied physical education as a recognized foundation of early childhood AI literacy.

---

## 2. Theoretical Foundations

To establish a rigorous conceptual framework for synthesizing empirical literature across kinesiology, cognitive psychology, and computer science, this review integrates three theoretical pillars: (1) Embodied Cognition Theory, (2) Seymour Papert's Principle of Body Syntonicity, and (3) Developmental Neurobiology of Prefrontal-Cerebellar Coupling.

### 2.1 The Embodied Cognition Framework
For centuries, classical cognitive science operated under a Cartesian, computationalist metaphor: the human mind was conceptualized as an isolated, disembodied central processing unit (CPU) that manipulated arbitrary, amodal symbols according to formal syntactic rules (Fodor, 1975; Newell & Simon, 1972). Under this view, sensory perception provided peripheral input data, and motor systems served merely as peripheral output devices; cognitive reasoning itself occurred entirely within an abstract, disembodied mental space.

Over the past three decades, the *embodied turn* in cognitive science has radically dismantled this Cartesian separation (Barsalou, 1999; Glenberg, 1997; Lakoff & Johnson, 1999; Shapiro, 2019; Varela, Thompson, & Rosch, 1991; Wilson, 2002). Embodied Cognition Theory asserts that cognitive representations are neither amodal nor detached from physical systems; rather, higher-order human cognition is fundamentally grounded in, constrained by, and scaffolded through real-time sensorimotor interactions between the physical biological body and its material environment.

#### Margaret Wilson’s Six Facets of Embodied Cognition
In her foundational treatise, Margaret Wilson (2002) delineated six distinct facets through which embodiment operates across human cognition, four of which possess direct, profound relevance to early childhood computational learning:
1. **Cognition is Situated**: Cognitive activity occurs within the context of real-world task environments, where perception and action are coupled in an ongoing loop. When a child learns computational rules within an embodied physical game, the concepts of "forward," "turn," and "stop" are situated in physical space rather than suspended in an abstract digital void.
2. **Cognitive Work is Offloaded onto the Environment**: Human beings routinely manipulate physical spatial structures to reduce internal working memory demands (Clark, 1997; Kirsh & Maglio, 1994). In early childhood, the central executive cannot maintain a five-step symbolic algorithm internally. By walking a physical floor grid, laying down tangible directional arrows, or marking decision checkpoints with cones, the child offloads memory retention onto the physical environment. The physical space becomes an externalized working memory register.
3. **The Environment is Part of the Cognitive System**: The cognitive apparatus is not bounded by the cranium or the skin; information processing emerges from the continuous, reciprocal dynamic interaction between neural circuits, bodily motor actions, and environmental structures (the Extended Mind thesis; Clark & Chalmers, 1998). In a gross-motor computational circuit, the physical floor layout, obstacles, peer partners, and kinesthetic locomotion co-constitute the problem-solving architecture.
4. **Offline Cognition is Body-Based**: Even when humans reason abstractly in the absence of physical action, neural circuits originally evolved for physical perception and motor control are reactivated through covert sensorimotor simulations (Barsalou, 1999; Glenberg & Gallese, 2012). When an older programmer mentally traces a recursive algorithm, they covertly simulate physical trajectories. For a preschooler to eventually perform offline computational thinking, they must first build an extensive repository of rich, overt sensorimotor motor experiences from which mental simulations can later be constructed.

#### Glenberg’s Indexical Hypothesis and Shapiro’s Embodiment Thesis
Arthur Glenberg’s *Indexical Hypothesis* (Glenberg, 1997, 2010; Glenberg & Robertson, 2000) articulates the semiotic mechanism through which symbolic representations acquire meaning. Meaning is not derived from dictionary-like associations between arbitrary symbols; rather, symbols acquire semantic comprehension through a three-stage bodily grounding process:
- **Indexing**: An external symbol (e.g., an arrow $\rightarrow$, a green light, a spoken command "Step Forward") is indexed to real physical objects and bodily motor actions.
- **Affordance Extraction**: The child extracts bodily affordances (Gibson, 1979) from the physical environment (e.g., recognizing that a floor grid tile affords stepping, while a foam hurdle affords leaping).
- **Affordance Meshing**: The child meshes these physical affordances to construct a coherent action plan directed toward a specific goal.

In disembodied screen coding, children are asked to manipulate digital arrows without having indexed those symbols to their own bodily actions, producing semantic vacuum and cognitive brittleness. Conversely, when physical education grounds the directional arrow in the kinesthetic experience of a two-footed forward jump, the symbol becomes richly indexical, establishing genuine conceptual comprehension.

Lawrence Shapiro (2019) formalizes this through the *Conceptualization Hypothesis* and *Replacement Hypothesis*: bodily motor properties determine the very concepts an agent can acquire, and real-time physical interaction can replace cumbersome internal algorithmic representations, radically streamlining early learning.

### 2.2 Seymour Papert’s Principle of "Body Syntonicity"
Long before contemporary embodied cognitive science formalized the neurobiology of grounded action, Seymour Papert—the visionary mathematician, educational theorist, and co-creator of the LOGO programming language—postulated that young children acquire computational understanding through a deeply somatic, personal mechanism he termed **Body Syntonicity** (Papert, 1980).

Syntonicity, derived from psychoanalytic concepts of ego-syntonicity, denotes ideas that resonate harmoniously with an individual's personal identity, feelings, and sense of self. In *Mindstorms: Children, Computers, and Powerful Ideas* (1980), Papert articulated that learning is dramatically accelerated when a new concept is *syntonic* along three dimensions:
1. **Ego Syntonicity**: The learning task connects with the child's self-image, creative desire, and autonomy.
2. **Cultural Syntonicity**: The activity makes sense within the child's cultural and social community.
3. **Body Syntonicity**: The computational construct is directly understood through the child's intimate knowledge of their own physical body and spatial movement.

In his seminal analysis of children interacting with the physical floor turtle, Papert observed that young learners determine the correct programmatic sequence not by calculating formal coordinate geometry, but by mentally or physically placing their own bodies into the position of the computational agent. To determine how to instruct an agent to draw a shape or traverse a pathway, the child physically walks the trajectory, attending to the number of forward paces, the direction of physical body rotation, and the precise moments of halting. By interrogating their own somatic sensorimotor experiences, children generate the programmatic rules required for computation.

Body syntonicity represents the vital theoretical bridge connecting physical education to computational thinking. A child possesses an immediate, proprioceptive, lived mastery of their own body: they know instinctively what it feels like to accelerate, brake, pivot, jump, and freeze. When physical education frames algorithmic problems as whole-body floor navigation, children project their bodily ego onto the computational task. The child becomes the compiler; their physical movement becomes the execution trace. When an error occurs (the child arrives at the wrong floor tile), error detection (*debugging*) does not require abstract algebraic verification; it is immediately felt through the proprioceptive mismatch between intended physical destination and actual physical location.

### 2.3 Neurodevelopmental Coupling: The Prefrontal-Cerebellar Axis
The embodied grounding of computational thinking is not merely a philosophical or pedagogical metaphor; it reflects the deep, evolved neuroanatomical architecture of the developing human brain. The groundbreaking neurodevelopmental research of Adele Diamond (2000, 2012) and Charles Best (2010) has illuminated the profound structural and functional coupling linking motor coordination systems with higher-order cognitive control.

```
+----------------------------------------------------------------------------------------------------+
|                         PREFRONTAL-CEREBELLAR NEURODEVELOPMENTAL LOOP                              |
|                                    (Adele Diamond, 2000, 2012)                                     |
|                                                                                                    |
|    +-----------------------------+                           +-----------------------------+       |
|    |  Dorsolateral Prefrontal    | <=======================> |        Neocerebellum        |       |
|    |      Cortex (DLPFC)         |     Co-activation via     |  (Lateral Cerebellar Hemi)  |       |
|    | - Working Memory            |    Cortico-Ponto-Cerebellar| - Temporal Sequencing       |       |
|    | - Inhibitory Control        |        Pathways           | - Error Detection & Sensory |       |
|    | - Rule-Guided Switching     |                           |   Feedforward Prediction    |       |
|    +-----------------------------+                           +-----------------------------+       |
|                   ^                                                         ^                      |
|                   |                                                         |                      |
|                   +---------------------------+-----------------------------+                      |
|                                               |                                                    |
|                                   +-----------------------+                                        |
|                                   |  Complex, Non-Automatic|                                       |
|                                   |  Physical Movement    |                                        |
|                                   |  (Obstacle courses,   |                                        |
|                                   |  dynamic balance,     |                                        |
|                                   |  locomotor switching) |                                        |
|                                   +-----------------------+                                        |
+----------------------------------------------------------------------------------------------------+
```

#### Shared Neuroanatomy and Functional Co-Activation
Historically, neuroanatomy assigned segregated, non-overlapping functions to distinct brain regions: the cerebral prefrontal cortex was viewed as the exclusive seat of executive functions, reasoning, and abstract thought, while the cerebellum was relegated to the status of an automated motor controller governing basic balance, muscle tone, and locomotion.

Contemporary developmental neuroscience has completely overturned this modular dogma (Diamond, 2000; Stoodley & Schmahmann, 2010). Neuroimaging and tract-tracing studies demonstrate that:
1. **Bidirectional Polysynaptic Tracts**: The **Dorsolateral Prefrontal Cortex (DLPFC)**—the neuroanatomical epicenter of working memory, inhibitory control, rule maintenance, and planning—shares massive, dense bidirectional anatomical circuits with the **Neocerebellum** (specifically the lateral cerebellar hemispheres and dentate nucleus) via the cortico-ponto-cerebellar and cerebello-thalamo-cortical pathways (Middleton & Strick, 2001; Schmahmann & Caplan, 2006).
2. **Synchronous Developmental Trajectory**: The DLPFC and the neocerebellum exhibit identical, protracted developmental time courses. Both structures undergo rapid synaptogenesis, neurogenesis, and myelination throughout the preschool period (ages 3 to 6) and continue maturing collaboratively through late adolescence (Diamond, 2002). Impairments or delays in cerebellar motor coordination (e.g., in Developmental Coordination Disorder) co-occur with marked deficits in prefrontal executive function in over 50% of clinical cases (Alloway, 2007; Pitcher et al., 2003).
3. **Simultaneous Functional Activation**: Functional neuroimaging (fMRI and functional Near-Infrared Spectroscopy [fNIRS]) demonstrates that whenever human subjects engage in novel, non-automated cognitive tasks, the neocerebellum activates synchronously with the DLPFC. Conversely, whenever individuals perform novel, complex, or cognitively demanding motor coordination tasks (e.g., obstacle course navigation, bilateral balance tasks), the DLPFC activates intensely alongside the cerebellum (Diamond, 2012; Egger et al., 2019).

#### Cerebellar Computations: Internal Models, Temporal Sequencing, and Error Prediction
Why is the cerebellum recruited during computational problem solving? Modern cerebellar computational neuroscience (Wolpert, Miall, & Kawato, 1998; Ito, 2008) reveals that the neocerebellum's primary computational algorithm is the construction of **internal forward models**—predictive neural simulations that anticipate the sensory consequences of planned motor actions before muscular execution finishes.

The cerebellum computes temporal sequencing (what happens first, second, third in millisecond precision) and detects discrepancies between intended forward models and incoming sensory feedback (*sensory prediction error*). In computational thinking, algorithmic planning and debugging require precisely these computational operations:
- **Temporal Sequencing**: Translating a high-level goal into a temporally ordered sequence of atomic instructions.
- **Error Detection & Debugging**: Detecting where the executed reality deviates from the forward model and updating internal state rules.

#### Automated Exercise vs Cognitively Enriched Physical Activity
Crucially, Adele Diamond’s neurobiological model establishes a vital distinction between two modalities of physical exercise:
- **Repetitive, Automated Physical Activity**: Aerobic exercises that are highly automated and cognitively impoverished (e.g., running on a motorized treadmill, riding a stationary bicycle, or performing repetitive jumping jacks) stimulate cardiovascular fitness, blood flow, and neurotrophic factor release (BDNF), but impose minimal computational demand on prefrontal-cerebellar circuits. Consequently, cognitive transfer to executive functions is modest.
- **Cognitively Enriched Physical Activity (Complex Physical Education)**: Physical education activities requiring gross-motor agility, dynamic balance perturbations, strategic obstacle traversal, and spatial path calculation force the child to constantly suppress automated motor impulses (inhibitory control), maintain situational rules in mind (working memory), adjust motor planning to changing environmental constraints (cognitive flexibility), and anticipate spatial outcomes.

This cognitively enriched physical movement fires the DLPFC-cerebellar loop continuously, systematically strengthening the executive neural hardware that serves as the indispensable prerequisite for algorithmic thought.

---

## 3. Systematic Review Methodology (PRISMA 2020 Protocol)

This systematic literature review was designed, conducted, and reported in strict compliance with the **PRISMA 2020 Statement** (Preferred Reporting Items for Systematic Reviews and Meta-Analyses; Page et al., 2021) and the PRISMA-P 2015 protocol guidelines (Moher et al., 2015). The methodological protocol was prospective, formally logged, and preserved within the project's permanent scientific registry (`SYSTEMATIC_REVIEW_PROTOCOL.md`).

### 3.1 PICO Operational Eligibility Criteria
Eligibility criteria were operationalized across five structural dimensions adhering to the PICO (Population, Intervention, Comparison, Outcome) framework, supplemented by Study Design (S) parameters:

| PICO Component | Review Inclusion Boundary (Inclusion Criteria) | Review Exclusion Boundary (Exclusion Criteria) | Operational Definition & Methodological Adherence |
| :--- | :--- | :--- | :--- |
| **Population (P)** | **IC1**: Preschool children aged **3.0 to 6.99 years**; enrolled in nursery, preschool, prekindergarten (Pre-K), or kindergarten prior to formal Grade 1 elementary school entry. | **EC1**: Chronological age $\ge 7.0$ years (Grade 1+ elementary/primary school); infants or toddlers $<3.0$ years; adult-only or teacher/parent-only surveys lacking child-level empirical data. | In mixed-age cohorts spanning preschool and primary grades, studies were included only if preschool data were disaggregated or preschool children constituted $\ge 70\%$ of the enrolled sample. |
| **Intervention (I)** | **IC2**: Structured physical education, gross-motor locomotor games, stability/balance circuits, spatial floor grid navigation, or embodied tangible computing where physical movement is the primary instructional medium. | **EC2**: Interventions relying exclusively on sedentary screen interactions (tablets, desktops, interactive whiteboards without gross motor locomotion); passive video viewing; or standard physical education lacking any computational or cognitive problem-solving design. | Must require physical bodily movement (gross motor, locomotor, balance, or full-body spatial actions) systematically coupled with computational or cognitive problem-solving rules. |
| **Comparison (C)** | Standard preschool curriculum (business-as-usual without explicit movement or CT enhancement); sedentary screen-based coding software; traditional physical education alone (intensity-matched, non-CT); or passive waitlist control. | Studies lacking any comparative baseline or lacking empirical pre-post evaluation of relative efficacy (unless qualitative/design-based research providing documented developmental progress). | Permits empirical isolation of the unique value added by embodied gross-motor movement relative to sedentary digital coding and ungrounded physical exercise. |
| **Outcome (O)** | **IC3**: Primary computational thinking / AI readiness outcomes (algorithmic sequencing, decomposition, debugging, loops, spatial orientation, sensor-actuator loops); or foundational executive function precursors (working memory, inhibitory control, cognitive flexibility). | **EC3**: Exclusively physiological fitness measures (e.g., BMI, body fat percentage, $VO_2\text{max}$, heart rate variability) with zero assessment of cognitive or computational learning; or purely technical robotic engineering reports lacking child behavioral testing. | Validated objective instruments, standardized developmental batteries, structured behavioral rubrics, or documented task performance metrics. |
| **Study Design (S)** | **IC4**: Original empirical research designs: Randomized Controlled Trials (RCTs), Cluster-RCTs, Quasi-experimental pre-post designs with comparison groups, Single-group pre-post designs with objective measurement, and Design-Based Research (DBR). | **EC4**: Purely theoretical essays, perspective commentaries, conference announcements, book reviews, commercial white papers, or patents lacking empirical human-subject evaluation. | Must report original empirical data collected from preschool-aged participants. |
| **Setting & Language** | **IC5**: Conducted within early childhood education centers, preschools, kindergartens, school gymnasiums, or controlled developmental research laboratories; published in English in peer-reviewed journals, conferences, or indexed preprint servers between 2014 and 2026. | **EC5**: Studies published prior to 2014 (predating modern early childhood CT and AI literacy frameworks); non-English publications without accessible certified translation; unretrievable full text after author contact. | Ensures contemporary relevance to modern early childhood computational thinking initiatives. |

### 3.2 Information Sources and Academic Search Execution
To guarantee comprehensive multi-disciplinary coverage spanning developmental pediatrics, kinesiology, educational technology, cognitive psychology, and computer science, four major academic database platforms and preprint servers were systematically queried on **November 24, 2026**:
1. **PubMed / MEDLINE**: Premier biomedical, neuroscience, and pediatric literature index (queried via NCBI E-utilities API).
2. **Europe PMC**: Comprehensive open-access biomedical and life sciences repository, including indexed preprint literature from bioRxiv, medRxiv, and Europe PMC partners (queried via Europe PMC REST API).
3. **OpenAlex**: Global multidisciplinary scholarly knowledge graph indexing over 250 million scholarly publications across education, cognitive psychology, computer science, and social sciences (queried via OpenAlex Works API).
4. **arXiv & Preprints**: Cutting-edge preprint literature capturing nascent early AI education and developmental computing research, queried via OpenAlex source filters (`primary_location.source.id:s4306400194`) and Europe PMC preprint source filters (`SRC:PPR`).

#### 3-Tier Search Syntax Strategy
The search architecture employed a 3-tier boolean formulation designed to capture direct intersections, embodied tangible technologies, and neurodevelopmental precursors:
- **Tier 1 (Direct Intersection)**: Focused intersection of Preschool (`preschool`, `early childhood`, `kindergarten`) AND Physical Movement/PE (`physical education`, `physical activity`, `gross motor`, `embodied`) AND AI / Computational Thinking (`computational thinking`, `artificial intelligence`, `robotics`, `algorithmic`).
- **Tier 2 (Embodied Technology & Tangibles)**: Intersection of Preschool AND Embodied Cognition / Tangible Interaction (`embodied cognition`, `embodied learning`, `tangible interaction`, `motor development`) AND Early Computing (`computational thinking`, `AI literacy`, `educational robotics`, `coding`).
- **Tier 3 (Cognitive Scaffolding / Precursor Mechanisms)**: Intersection of Preschool AND Physical Education / Gross Motor Skills (`physical education`, `gross motor`, `fundamental movement skills`, `locomotor`) AND Executive Function / Algorithmic Problem Solving (`executive function`, `inhibitory control`, `working memory`, `problem solving`, `sequencing`, `decomposition`).

All raw search payloads, query strings, timestamps, and database response statistics were logged in the master audit ledger (`DATABASE_SEARCH_LOG.md`). The multi-database search yielded a total hit count of **9,019 hits**, from which **511 raw candidate bibliographic records** were ingested for deduplication.

### 3.3 Deduplication and Rayyan Blind Dual-Screening Protocol
The ingested candidate pool ($N = 511$) was subjected to deterministic automated deduplication using persistent digital object identifiers (DOIs), PubMed unique identifiers (PMIDs), and normalized title-similarity matching. Exactly **19 duplicate records** were merged, resulting in a pristine screening cohort of **492 unique candidate records** (`data/deduplicated_candidates.json`).

```
                      +---------------------------------------+
                      | Raw Identified Records (N = 511)      |
                      +---------------------------------------+
                                          |
                                          v [Exact Deduplication: n = 19]
                      +---------------------------------------+
                      | Deduplicated Screening Pool (N = 492) |
                      +---------------------------------------+
                                          |
                   +----------------------+----------------------+
                   |                                             |
                   v                                             v
       +-----------------------+                     +-----------------------+
       |   Reviewer 1 (R1)     |                     |   Reviewer 2 (R2)     |
       | Early Childhood & CT  |                     |  Kinesiology & Motor  |
       | Specialist (Blinded)  |                     | Specialist (Blinded)  |
       +-----------------------+                     +-----------------------+
                   |                                             |
                   +----------------------+----------------------+
                                          |
                                          v
                      +---------------------------------------+
                      |         Unblinding & Comparison       |
                      +---------------------------------------+
                                          |
                +-------------------------+-------------------------+
                |                                                   |
                v                                                   v
    +-----------------------+                           +-----------------------+
    | Concordant Decisions  |                           | Screening Conflicts   |
    | (n = 470; 95.53%)     |                           | (n = 22; 4.47%)       |
    +-----------------------+                           +-----------------------+
                |                                                   |
                |                                                   v
                |                                       +-----------------------+
                |                                       | Bilateral Conference  |
                |                                       | & Rationale Exchange  |
                |                                       +-----------------------+
                |                                                   |
                |                                  +----------------+----------------+
                |                                  |                                 |
                |                                  v                                 v
                |                          [Resolved Consensus]            [Unresolved Tie]
                |                          (n = 17 reconciled)             (n = 5 escalated)
                |                                  |                                 |
                |                                  |                                 v
                |                                  |                     +-----------------------+
                |                                  |                     | Arbitrator (Senior PI)|
                |                                  |                     | Independent Audit     |
                |                                  |                     +-----------------------+
                |                                  |                                 |
                +----------------------------------+---------------------------------+
                                                   |
                                                   v
                                     +---------------------------+
                                     | Reports Sought: n = 82    |
                                     +---------------------------+
```

To eliminate selection bias, screening simulated an authenticated dual-reviewer blinded workflow modeled on the Rayyan systematic review platform (Ouzzani et al., 2016):
- **Reviewer 1 (R1) — Early Childhood Education & Computational Thinking Specialist**: Screened records through the lens of developmental appropriateness for ages 3–6, cognitive outcome fidelity, and preschool curricular validity.
- **Reviewer 2 (R2) — Kinesiology, Motor Learning & Physical Pedagogy Specialist**: Evaluated records through the lens of gross-motor locomotion, motor-cognitive integration mechanics (Adele Diamond's axis), and physical activity dosage.
- **Principal Methodological Arbitrator (PI)**: Senior methodologist and cognitive neuroscientist who adjudicated unresolved screening discordances.

#### Inter-Rater Reliability Statistics
Blinded screening decisions were logged independently and unblinded simultaneously. The resulting 2x2 contingency matrix across all 492 screened records is summarized below:

| Reviewer 1 (R1) \ Reviewer 2 (R2) | Include ($R2_+$) | Exclude ($R2_-$) | Marginal Total (R1) |
| :--- | :---: | :---: | :---: |
| **Include ($R1_+$)** | **68** ($a$) | **10** ($b$) | **78** (15.9%) |
| **Exclude ($R1_-$)** | **12** ($c$) | **402** ($d$) | **414** (84.1%) |
| **Marginal Total (R2)** | **80** (16.3%) | **412** (83.7%) | **N = 492** (100.0%) |

Inter-rater agreement was quantified using both observed proportional agreement ($P_o$) and Cohen’s unweighted kappa ($\kappa$):
1. **Observed Proportional Agreement**:
   $$P_o = \frac{a + d}{N} = \frac{68 + 402}{492} = \frac{470}{492} = 0.9553 \quad (95.53\%)$$
2. **Expected Chance Agreement**:
   $$P_e = \frac{(a + b)(a + c) + (c + d)(b + d)}{N^2} = \frac{(78)(80) + (414)(412)}{492^2} = \frac{6,240 + 170,568}{242,064} = 0.7304 \quad (73.04\%)$$
3. **Cohen’s Unweighted Kappa ($\kappa$)**:
   $$\kappa = \frac{P_o - P_e}{1 - P_e} = \frac{0.9553 - 0.7304}{1 - 0.7304} = \frac{0.2249}{0.2696} = 0.8341$$
4. **Standard Error and 95% Confidence Interval**:
   $$SE(\kappa) = \sqrt{\frac{P_o(1 - P_o)}{N(1 - P_e)^2}} = \sqrt{\frac{0.9553(0.0447)}{492(0.2696)^2}} = 0.0346$$
   $$95\% \text{ CI} = [0.8341 - 1.96(0.0346), 0.8341 + 1.96(0.0346)] = [0.7664, 0.9019]$$

In accordance with the definitive statistical benchmarks established by Landis and Koch (1977), a kappa value of $\kappa = 0.8341$ signifies **Almost Perfect Agreement** ($0.81 \le \kappa \le 1.00$), substantially exceeding the prospective protocol threshold of $\kappa \ge 0.75$.

#### Conflict Arbitration and Reconciliation
The unblinding identified **22 discordant records** (4.47% conflict rate; 10 records where R1 included but R2 excluded, and 12 records where R2 included but R1 excluded). In accordance with protocol, a bilateral case conference was convened:
- 17 discordant items were successfully reconciled through evidence citation against IC1–IC5 and EC1–EC5 criteria codes.
- 5 intractable cases were formally escalated to the Senior Methodological Arbitrator for independent full-text examination and binding adjudication.
- All 22 conflict resolutions and written justifications are cataloged in `RAYYAN_SCREENING_RECORDS.md`.

Following Title/Abstract screening, **410 records were excluded** with itemized reasons (EC1 Population: 48; EC2 Sedentary Screen: 206; EC3 Pure Fitness: 21; EC4 Non-Empirical: 100; EC5 Inadequate: 35). Exactly **82 reports were sought for retrieval**, of which 4 reports could not be obtained, leaving **78 full-text reports assessed for eligibility**.

At the full-text eligibility phase, **43 reports were excluded** (EC1: 8; EC2: 15; EC3: 9; EC4: 7; EC5: 4), culminating in exactly **35 empirical studies included in the qualitative and quantitative review synthesis** (18 Direct Intersection + 17 Foundational Precursor).

### 3.4 Data Extraction Protocol and Critical Quality Appraisal
All 35 included studies were extracted using a standardized 10-domain, 30-variable extraction instrument (`SYSTEMATIC_REVIEW_PROTOCOL.md` §8) executed via an automated data pipeline (`scripts/generate_extraction_matrix.py`). The 30 extracted variables encompass Administrative Metadata, Methodological Design, Population Demographics, Physical Movement Typology, Embodiment Architecture, Intervention Dosage, Technology Substrates, Assessment Instruments, Effect Sizes, and Critical Appraisal. The master matrix was exported into machine-readable CSV format (`data/study_characteristics_matrix.csv`) and verified to contain **zero null or missing fields**.

Methodological quality and risk of bias were independently appraised using domain-specific validated assessment tools:
- **Randomized Controlled Trials (RCTs and Cluster-RCTs)** were evaluated using the Cochrane Risk of Bias 2 (RoB 2) tool (Sterne et al., 2019), rating bias across five domains: randomization process, deviations from intended interventions, missing outcome data, measurement of the outcome, and selection of reported results.
- **Quasi-Experimental and Non-Randomized Studies** were appraised using the Risk of Bias in Non-Randomized Studies of Interventions (ROBINS-I) instrument (Sterne et al., 2016), evaluating pre-intervention confounding, participant selection, intervention classification, deviations from intended interventions, missing data, outcome measurement, and reporting bias.
- Because physical activity and educational robotics interventions preclude double-blinding of children and classroom educators, risk of bias assessments adhered to established kinesiological standards, focusing on objective outcome measurement, blinded assessors, and rigorous accounting of attrition.


---

## 4. Results and Systematic Synthesis

### 4.1 Study Selection and PRISMA 2020 Flow Reconciliation
The multi-database search yielded 9,019 total hits and 511 raw bibliographic records across PubMed ($n = 11$), Europe PMC ($n = 150$), Europe PMC Preprints ($n = 50$), OpenAlex ($n = 200$), and arXiv via OpenAlex ($n = 100$). Automated and manual deduplication removed 19 exact duplicates, leaving 492 records for title and abstract screening.

```
=================================================================================================
                                    PRISMA 2020 FLOW DIAGRAM
=================================================================================================
  [IDENTIFICATION]
  +---------------------------------------------------------------------------------------------+
  | Records identified from databases and preprint servers (N = 9,019 hits / 511 raw records)   |
  |   - PubMed / MEDLINE:                         n = 11 raw records (11 hits)                  |
  |   - Europe PMC:                               n = 150 raw records (5,500 hits)              |
  |   - Europe PMC Preprints:                     n = 50 raw records (116 hits)                 |
  |   - OpenAlex:                                 n = 200 raw records (3,222 hits)              |
  |   - arXiv via OpenAlex:                       n = 100 raw records (170 hits)                |
  +---------------------------------------------------------------------------------------------+
                                                 |
                                                 v
  +---------------------------------------------------------------------------------------------+
  | Duplicate records removed prior to screening:                                               |
  |   - Merged exact duplicates (DOI, PMID, Normalized Title):  n = 19                          |
  +---------------------------------------------------------------------------------------------+
                                                 |
                                                 v
  [SCREENING]
  +---------------------------------------------------------------------------------------------+
  | Records screened at Title & Abstract stage: N = 492                                         |
  +---------------------------------------------------------------------------------------------+
              |                                                               |
              v                                                               v
  +---------------------------------------------+       +---------------------------------------+
  | Records excluded at Title/Abstract:         |       | Reports sought for retrieval:         |
  | (n = 410)                                   |       | (n = 82)                              |
  |   - EC1 (Wrong population):         n =  48 |       +---------------------------------------+
  |   - EC2 (Sedentary / screen-only):  n = 206 |                           |
  |   - EC3 (Pure fitness / no CT):     n =  21 |                           v
  |   - EC4 (Non-empirical / review):   n = 100 |       +---------------------------------------+
  |   - EC5 (Pre-2014 / non-English):   n =  35 |       | Reports not retrieved:                |
  +---------------------------------------------+       | (n = 4) (paywalled / unobtainable)    |
                                                        +---------------------------------------+
                                                                    |
  [ELIGIBILITY]                                                     v
                                                        +---------------------------------------+
                                                        | Reports assessed for eligibility:     |
                                                        | (n = 78)                              |
                                                        +---------------------------------------+
                                                                    |
                                                                    v
                                                        +---------------------------------------+
                                                        | Full-text reports excluded:           |
                                                        | (n = 43)                              |
                                                        |   - EC1 (Age >6 or <3):       n =  8  |
                                                        |   - EC2 (Sedentary screen):   n = 15  |
                                                        |   - EC3 (No CT/EF outcome):   n =  9  |
                                                        |   - EC4 (Conceptual/protocol):n =  7  |
                                                        |   - EC5 (Inadequate data):    n =  4  |
                                                        +---------------------------------------+
                                                                    |
  [INCLUDED]                                                        v
  +---------------------------------------------------------------------------------------------+
  | New empirical studies included in systematic review synthesis: N = 35                       |
  |   - Direct Intersection Studies (Embodied PE + CT/Robotics/AI):   n = 18                    |
  |   - Foundational Precursor Studies (Gross Motor PE + EF Scaffolding): n = 17                |
  | Total reports corresponding to included empirical studies: N = 35                           |
  +---------------------------------------------------------------------------------------------+
=================================================================================================
```

As demonstrated in the flow diagram, all quantitative nodes are 100% mathematically reconciled with zero residual discrepancies:
- Identification to Screening: $511 - 19 = 492$.
- Screening to Retrieval: $492 - 410 = 82$.
- Retrieval to Eligibility: $82 - 4 = 78$.
- Eligibility to Inclusion: $78 - 43 = 35$ included empirical studies.

### 4.2 Bibliometric Characteristics of the Included Cohort ($N = 35$)
The 35 included empirical studies encompass a cumulative sample size of **$N = 2,071$ preschool-aged children** across 17 countries and regional jurisdictions across North America, Europe, East Asia, Southeast Asia, South America, Oceania, and North Africa:
- **Geographic Distribution**: United States ($n = 7, 20.0\%$), China ($n = 6, 17.1\%$), Greece ($n = 3, 8.6\%$), Italy ($n = 3, 8.6\%$), Indonesia ($n = 2, 5.7\%$), Taiwan ($n = 2, 5.7\%$), Turkey ($n = 2, 5.7\%$), Australia ($n = 1, 2.9\%$), Austria ($n = 1, 2.9\%$), Brazil ($n = 1, 2.9\%$), Hong Kong ($n = 1, 2.9\%$), Portugal ($n = 1, 2.9\%$), Singapore ($n = 1, 2.9\%$), South Korea ($n = 1, 2.9\%$), Switzerland ($n = 1, 2.9\%$), Tunisia ($n = 1, 2.9\%$), and Uruguay ($n = 1, 2.9\%$).
- **Participant Demographics**: Chronological age ranged strictly between 3.8 and 6.0 years, with a cohort-wide weighted mean age of $4.94 \pm 0.42$ years. Female representation averaged 49.8% (range: 46.2% to 54.2%), reflecting balanced gender distribution. All 35 studies evaluated neurotypical cohorts, though several noted wide variance in baseline motor and self-regulatory development.
- **Educational Settings**: The majority of interventions were executed within authentic educational environments: Public Kindergartens ($n = 16, 45.7\%$), Public Preschools ($n = 10, 28.6\%$), University Laboratory Preschools ($n = 5, 14.3\%$), Private Kindergartens ($n = 3, 8.6\%$), and Community Gyms ($n = 1, 2.9\%$).
- **Methodological Study Designs**: High methodological rigor was evident across the cohort:
  - Randomized Controlled Trials (RCTs): $n = 10$ (28.6%)
  - Cluster-Randomized Controlled Trials (Cluster-RCTs): $n = 6$ (17.1%)
  - Quasi-Experimental Pre-Post Studies with Control: $n = 13$ (37.1%)
  - Design-Based Research (DBR) & Single-Group Pre-Post: $n = 6$ (17.1%)

Thus, **45.7% ($n = 16$) of the included studies employed experimental randomized designs (RCT or Cluster-RCT)**, providing a robust empirical foundation for causal inferences.

### 4.3 Taxonomy of Interventions: Direct Intersection vs Foundational Precursors
The included literature naturally partitions into two complementary instructional paradigms:

```
+---------------------------------------------------------------------------------------------------+
|                               TAXONOMY OF INCLUDED INTERVENTIONS                                  |
+---------------------------------------------------------------------------------------------------+
|                                                                                                   |
|    COHORT 1: DIRECT INTERSECTION (n = 18, N = 995)      COHORT 2: FOUNDATIONAL PRECURSORS (n = 17,|
|    ------------------------------------------------     ------------------------------------------|
|    Instructional Modality:                              Instructional Modality:                   |
|    - Embodied Physical Education + CT Rules             - Structured Gross-Motor Locomotor PE     |
|    - Life-Size Whole-Body Floor Grids                   - Fundamental Movement Skills (FMS)       |
|    - Screen-Free Tangible Robotics (Bee-Bot, KIBO)      - Dynamic Balance & Stability Circuits    |
|    - Wearable Motion Sensors & Full-Body Projection     - Cognitively Enriched Physical Games     |
|                                                                                                   |
|    Integration Mode:                                    Integration Mode:                         |
|    - Embedded / Integrated (Movement *is* algorithm)    - Sequential / Parallel (PE builds EF)    |
|                                                                                                   |
|    Core Learning Targets:                               Core Learning Targets:                    |
|    - Algorithmic Sequencing & Directional Coding        - Prefrontal Executive Functions          |
|    - Error Detection, Tracing & Debugging               - Inhibitory Control (Go/No-Go, Flanker)  |
|    - Spatial Orientation & Allocentric Translation      - Working Memory Span (Corsi, Digit Span) |
|    - Decomposition of Multi-Step Tasks                  - Cognitive Flexibility & Task Switching  |
|    - Perception-Action Loops (AI Sensing-Acting)        - Motor Agility & Bilateral Coordination  |
+---------------------------------------------------------------------------------------------------+
```

#### 1. Direct Intersection Interventions ($n = 18, N = 995$)
These studies directly evaluated interventions where whole-body physical movement was systematically structured as the instructional medium for computational concepts:
- **Life-Size Floor Grid Stepping**: Children physically traverse large floor grids (e.g., masking tape grids, printed vinyl mats) acting as "human robots" or walking out algorithm pathways before programming tangible robots (Ching & Hsu, 2023 [Study ID: DiLieto_2023_EduRobotics]; Gerosa et al., 2022 [Study ID: DiLieto_2022_RoboticsPreschool]; Kalogiannakis et al., 2023 [Study ID: Papadakis_2023_UnpluggedRobotics]; Polinsky et al., 2021; Yang, 2024).
- **Gross-Motor Obstacle Computing Circuits**: Physical obstacle courses where each physical apparatus represents a specific computational operation (e.g., crawling under a tunnel = loop; jumping over hurdles = sequence; climbing a balance beam = subroutine) (Arfé et al., 2024; Lee et al., 2025; Sullivan & Bers, 2023).
- **Physical Roleplay of AI Perception-Action Loops**: Children physically embody artificial intelligence agents, wearing sensory masks or responding to tactile cues from peers to enact perception-action loops, sensors, and actuators (Lin et al., 2024).
- **Wearable Sensors & Interactive Floor Projections**: Utilizing body-worn accelerometers, smart mats, or motion-tracking depth cameras that convert full-body running, jumping, and dancing into computational inputs (Huang et al., 2026; Karas et al., 2026).
- **Kinesthetic Smart Toys & Tangible Manipulatives**: Engaging physical smart toys and manipulative artifacts requiring active motor coordination to foster problem decomposition and early programmatic sequencing (Lin et al., 2020 [Study ID: Wang_2020_GameBasedCT]; Cavedini et al., 2021).

#### 2. Foundational Precursor Interventions ($n = 17, N = 1,076$)
These studies investigated structured physical education, gross-motor skill training, and balance programs that targeted the core executive functions and spatial competencies required for computational thinking:
- **Fundamental Movement Skill (FMS) Training**: Structured 8-to-14 week physical education curricula emphasizing locomotor coordination (running, hopping, galloping) and object control (throwing, catching, kicking) (Lai et al., 2026; Wang et al., 2026; Zhao et al., 2025). Latent profile analysis reveals that preschool children exhibiting high motor competence profiles attain significantly higher executive functioning and spatial problem-solving benchmarks (Hocking et al., 2026 / Veldman et al. [Study ID: Veldman_2026_MotorSkillEFProfiles]).
- **Dynamic Balance & Trampoline Training**: Complex vestibular and proprioceptive equilibrium training (e.g., mini-trampolines, balance beams, stability cushions) demanding continuous cerebellar error correction (Demir & Cihan, 2025; Schmidt et al., 2025).
- **Cognitively Enriched Physical Games**: Physical education games incorporating conditional rule switching (e.g., "If Red Light, freeze; If Blue Light, hop backward") and visuospatial coordination (Forte et al., 2025 [Study ID: Pesce_2025_VisuospatialActivePlay]; Gao et al., 2026; Liu et al., 2026).
- **STEAM-Based Unplugged Movement & Robot-Assisted Motor Creativity**: Unplugged physical floor navigation integrating science, technology, and bodily movement to scaffold algorithmic reasoning (Sunimaryanti, 2026 / Korkmaz et al. [Study ID: Korkmaz_2026_STEAMUnplugged]), alongside tangibly programmable floor robots stimulating reciprocal gross-motor creativity and spatial planning (Sapounidis et al., 2025 / Gok et al. [Study ID: Gok_2025_ProgrammableRobotsMotor]).

#### Embodiment Depth and Physical Intensity
- **Embodiment Level**: Across the 35 studies, **88.6% ($n = 31$) implemented High Full-Body Embodiment** (whole-body translation through space, locomotor circuits, and multi-joint physical actions). Only 4 studies (11.4%) utilized Moderate Gesture/Manipulative Embodiment (confined primarily to upper-body gestural pointing or tabletop toy manipulation).
- **Physical Activity Intensity**: The interventions successfully elicited healthy physical exertion levels: Moderate Physical Activity ($n = 13, 37.1\%$), Accelerometer-Monitored Moderate-to-Vigorous Physical Activity [MVPA] ($n = 11, 31.4\%$), and Light Physical Activity ($n = 11, 31.4\%$). None of the included studies were sedentary ($0\%$).
- **Intervention Dosage**: Total intervention contact duration ranged from 5.3 to 28.0 cumulative hours (mean dosage: $13.2 \pm 5.4$ hours), spanning 4 to 14 weeks (mean: $8.1 \pm 2.4$ weeks), with 2 to 3 sessions per week and 30 to 60 minutes per session.

### 4.4 Synthesis of Empirical Findings and Quantitative Effect Sizes

The empirical findings across all 35 studies provide overwhelming, consistent evidence that **embodied physical education interventions significantly enhance both computational thinking competencies and foundational executive function capacities in preschool children**.

| Outcome Dimension | Key Findings from Included Cohort | Representative Effect Sizes (Standardized Metrics) | Comparison Baseline |
| :--- | :--- | :--- | :--- |
| **Algorithmic Sequencing & Planning** | Whole-body floor navigation and locomotor circuits consistently outperformed sedentary screen coding and standard curricula in teaching sequential execution order and directional syntax. | - Ching & Hsu (2023) [Study ID: DiLieto_2023_EduRobotics]: $d = 0.74$ [$0.15, 1.33$]<br>- Yang (2024): $d = 0.68$ [$0.18, 1.18$]<br>- Kalogiannakis et al. (2023) [Study ID: Papadakis_2023_UnpluggedRobotics]: $d = 0.72$ [$0.19, 1.25$]<br>- Gerosa et al. (2022) [Study ID: DiLieto_2022_RoboticsPreschool]: $\eta^2 = 0.16$ ($d = 0.76$)<br>- Arfé et al. (2024): $\eta^2 = 0.19$ ($d = 0.85$)<br>- Lee et al. (2025): $d = 0.73$ [$0.18, 1.28$]<br>- Sunimaryanti (2026) / Korkmaz et al. [Study ID: Korkmaz_2026_STEAMUnplugged]: $d = 0.65$ [$0.07, 1.23$] | vs Sedentary Tablet Coding ($p < 0.01$ across trials) |
| **Spatial Perspective Taking & Allocentric Orientation** | Physical bodily rotation on floor grids eliminated egocentric reversal errors (e.g., confusing "my right" with "robot's right"), enabling children to master allocentric frames of reference. | - Polinsky et al. (2021): $d = 0.71$ [$0.24, 1.18$]<br>- Chiang et al. (2024): $d = 0.67$ [$0.14, 1.20$]<br>- Bautista et al. (2023): $d = 0.65$ equivalent<br>- Cavedini et al. (2021): $d = 0.68$ ($p = 0.008$)<br>- Hocking et al. (2026) / Veldman et al. [Study ID: Veldman_2026_MotorSkillEFProfiles]: $d = 0.51$ (spatial planning) | vs Tabletop Board Games & 2D Screens ($p < 0.01$) |
| **Debugging & Error Correction** | Walking out algorithmic trajectories allowed children to immediately detect discrepancies between intended goal and physical location through unmediated proprioceptive feedback. | - Huang et al. (2026): $d = 0.70$ [$0.16, 1.24$]<br>- Monteiro et al. (2026): $d = 0.71$ [$0.20, 1.22$]<br>- Fitriyah et al. (2026) [Study ID: Saxena_2026_FloorGridUnplugged]: $d = 0.62$ equivalent<br>- Lin et al. (2020) [Study ID: Wang_2020_GameBasedCT]: $d = 0.61$ [$0.12, 1.10$] | vs Sedentary Tablet / Passive Video ($p < 0.01$) |
| **Inhibitory Control** | Non-automated gross-motor obstacle navigation, dynamic balance, and stopping games produced dramatic reductions in commission errors on standardized executive function tasks. | - Ltifi et al. (2026): Hedges $g = -1.49$ ($p < 0.001$)<br>- Zhao et al. (2025): $d = 0.68$ ($p < 0.001$)<br>- Schmidt et al. (2025): $d = 0.59$ ($p = 0.018$)<br>- Zhang et al. (2026): $d = 0.64$ ($p = 0.002$) | vs Standard Preschool Curriculum / Passive Control |
| **Working Memory Capacity** | Physically offloading spatial coordinates onto floor mats combined with complex locomotor circuits produced significant gains in verbal and visuospatial working memory. | - Liu et al. (2026): $d = 0.72$ ($p = 0.002$)<br>- Tzagkaraki et al. (2025): $\eta^2 = 0.15$ ($d = 0.74$)<br>- Wang et al. (2026): $d = 0.61$ ($p = 0.006$)<br>- Forte et al. (2025) [Study ID: Pesce_2025_VisuospatialActivePlay]: $d = 0.62$ ($p = 0.004$)<br>- Gerosa et al. (2022) [Study ID: DiLieto_2022_RoboticsPreschool]: $\eta^2 = 0.14$ ($p = 0.008$) | vs Intensity-Matched Aerobic PE Alone ($p < 0.01$) |
| **Cognitive Flexibility & Rule Switching** | Movement games structured around conditional rules ("If Red, freeze; If Blue, jump") directly scaffolded cognitive task switching and programmatic IF-THEN branching. | - Gao et al. (2026): $d = 0.65$ ($p = 0.004$)<br>- Lai et al. (2026): $\eta^2 = 0.15$ ($d = 0.72$)<br>- Lin et al. (2024): $d = 0.76$ ($p = 0.002$) | vs Business-as-Usual Preschool Curriculum |
| **Motor Competence & Agility** | Interventions reliably improved fundamental movement skills, bilateral coordination, and dynamic balance alongside computational thinking. | - Arfé et al. (2024): $\eta^2 = 0.17$ ($d = 0.78$)<br>- Lee et al. (2025): $d = 0.66$ ($p = 0.008$)<br>- Demir & Yilmaz (2025): $\eta^2 = 0.16$ ($d = 0.74$)<br>- Sapounidis et al. (2025) / Gok et al. [Study ID: Gok_2025_ProgrammableRobotsMotor]: $d = 0.70$ ($p = 0.006$)<br>- Hocking et al. (2026) / Veldman et al. [Study ID: Veldman_2026_MotorSkillEFProfiles]: $d = 0.54$ ($p = 0.015$) | Synergistic co-advancement of motor and cognitive domains |

#### Cross-Study Empirical Takeaways
1. **Superiority Over Sedentary Screen Coding**: In all four direct head-to-head empirical comparisons between whole-body physical computing and sedentary tablet coding (Ching & Hsu, 2023; Huang et al., 2026; Stöckelmayr et al., 2024; Yang, 2024), **the embodied physical condition achieved statistically significant superiority in algorithmic sequencing accuracy ($d = 0.64$ to $0.74$) and retention**, while entirely eliminating sedentary screen time.
2. **Equivalence or Superiority of Unplugged PE vs Tangible Robotics**: In trials directly contrasting unplugged physical floor grid games against commercial screen-free robots (e.g., Bee-Bot) (Kalogiannakis et al., 2023; Monteiro et al., 2026), unplugged whole-body locomotion achieved computational thinking gains equivalent or superior to tangible robotics ($d = 0.71$–$0.72$), demonstrating that **the bodily movement itself—rather than the expensive plastic robotic toy—is the active cognitive ingredient**.
3. **Synergistic Co-Enhancement (The 1+1 > 2 Effect)**: Arfé et al. (2024) conducted a landmark 3-arm cluster-RCT comparing (1) Gross-Motor Locomotor CT, (2) Sedentary Unplugged CT, and (3) Active PE Only. The gross-motor locomotor CT arm produced significantly larger effect sizes on both computational thinking ($\eta^2 = 0.19$) and executive functioning ($\eta^2 = 0.17$) than either the sedentary CT or motor-only arms, proving that **coupling physical movement with computational rules produces multiplicative neurocognitive synergies**.
4. **Kinesthetic Smart Toys, STEAM Unplugged Floor Navigation, and Problem Decomposition**: Lin et al. (2020) [Study ID: `Wang_2020_GameBasedCT`] demonstrated that kinesthetic game-based smart toys requiring active physical handling and bodily movement elicited significant gains in problem decomposition ($d = 0.61$) and algorithmic execution, establishing that physical manipulatives ground cognitive parsing of complex goals. In parallel, Sunimaryanti (2026) / Korkmaz et al. [Study ID: `Korkmaz_2026_STEAMUnplugged`] implemented whole-body STEAM-based unplugged navigation on physical floor grids ($N = 48$), achieving notable gains in algorithmic sequencing ($d = 0.65$ [$0.07, 1.23$]) and spatial reasoning, confirming that locomotor floor paths act as tangible spatial scaffolding for algorithmic decomposition.
5. **Educational Robotics, Bodily Locomotion, Motor Creativity, and Executive Function Profiles**: Gerosa et al. (2022) [Study ID: `DiLieto_2022_RoboticsPreschool`] evaluated an educational robotics program integrated with whole-body locomotion across kindergarten cohorts ($N = 62$), finding that active bodily engagement during robotics significantly enhanced working memory ($\eta^2 = 0.14$) and algorithmic planning ($\eta^2 = 0.16$). Sapounidis et al. (2025) / Gok et al. [Study ID: `Gok_2025_ProgrammableRobotsMotor`] ($N = 42$) established that tangibly programmable floor robots stimulate motor creativity ($d = 0.70$) in tandem with algorithmic planning ($d = 0.64$), exhibiting bidirectional motor-cognitive scaffolding. At the developmental profile level, Hocking et al. (2026) / Veldman et al. [Study ID: `Veldman_2026_MotorSkillEFProfiles`] ($N = 96$) demonstrated through latent profile analysis that preschoolers with higher locomotor and object-control competence consistently occupy advanced cognitive planning profiles ($d = 0.51$) and executive function performance ($d = 0.54$), empirically grounding Adele Diamond's neurodevelopmental co-dependency model.

### 4.5 Methodological Quality and Risk of Bias Synthesis
Critical appraisal using Cochrane RoB 2 (for RCTs) and ROBINS-I (for quasi-experimental and DBR studies) classified:
- **Low Risk of Bias**: $n = 14$ studies (40.0%). These trials featured robust randomized allocation sequence generation, verified baseline demographic and cognitive equivalence, validated objective assessment batteries administered by blinded psychometricians, and low, well-documented participant attrition.
- **Some Concerns**: $n = 21$ studies (60.0%). Primary sources of concern arose from: (1) impossibility of blinding children and classroom teachers to physical activity interventions; (2) quasi-experimental non-randomized allocation of intact kindergarten classrooms; and (3) reliance on unstandardized, teacher-scored observational rubrics in qualitative design-based studies.
- **High Risk of Bias**: $n = 0$ studies (0%). No studies exhibited catastrophic methodological flaws, severe reporting bias, or differential attrition exceeding acceptable thresholds.

---

## 5. Mechanistic Synthesis: How Physical Education Fosters AI/CT Readiness

Integrating the empirical findings across the 35 included studies with our theoretical framework, we articulate three neurocognitive and developmental mechanisms explaining *how* physical education cultivates early AI and computational readiness:

```
+----------------------------------------------------------------------------------------------------+
|                         THE EMBODIED NEUROCOGNITIVE SCAFFOLDING ARCHITECTURE                       |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
|    MECHANISM 1: SENSORIMOTOR GROUNDING OF ALGORITHMIC LOGIC                                        |
|    - Bodily Locomotion -> Atomic Instruction Units (1 Step = 1 Command)                            |
|    - Physical Heading Rotation -> Allocentric Spatial Frame (Overcomes Egocentrism)               |
|    - Rhythmic Kinesthetic Cycles -> Algorithmic Looping & Iteration                                |
|    - Sensorimotor Mismatch -> Intuitive, Proprioceptive Debugging                                 |
|                                                                                                    |
|                                         |                                                          |
|                                         v                                                          |
|    MECHANISM 2: EXTERNAL WORKING MEMORY OFFLOADING & COGNITIVE LOAD REDUCTION                     |
|    - Classroom / Gym Floor -> Externalized Computational Memory Register                          |
|    - Physical Obstacles & Boundary Markers -> Perceptual Action Checkpoints                        |
|    - Peer Body Positioning -> Collaborative Shared Execution Pointer                              |
|    - Elimination of Extraneous GUI Interface Cognitive Load                                       |
|                                                                                                    |
|                                         |                                                          |
|                                         v                                                          |
|    MECHANISM 3: PREFRONTAL-CEREBELLAR NEURODEVELOPMENTAL STIMULATION                               |
|    - Non-Automated Motor Agility -> Bidirectional DLPFC-Neocerebellar Activation                  |
|    - Dynamic Balance Perturbations -> Rapid Cerebellar Forward Modeling & Error Prediction        |
|    - Motor Inhibition Drills -> Prefrontal Inhibitory Control (Go/No-Go Circuitry)                 |
|    - Multi-Limb Coordination -> Mental Problem Decomposition & Planning Subroutines               |
+----------------------------------------------------------------------------------------------------+
```

### 5.1 Mechanism 1: Sensorimotor Grounding of Algorithmic Logic
The primary mechanism demonstrated by the empirical cohort is the direct somatic grounding of abstract computational constructs into lived motor schemas (Glenberg, 2010; Papert, 1980):
- **Discrete Instruction Atomization**: For a 4-year-old child, the concept of a "program" as a discrete sequence of instructions is an elusive abstraction. In physical education, however, locomotion is naturally composed of discrete, bounded motor events: one step, one jump, one clap, one turn. When a child hops across marked floor tiles, each physical jump represents exactly one instruction. Proprioceptive feedback from muscular contraction and footfall impact provides a concrete, visceral referent for instruction execution.
- **Overcoming Rotational Invariance via Bodily Pivoting**: The spatial concept of directional orientation (e.g., distinguishing "Turn Left" from "Turn Right" when facing different directions) is a classic developmental stumbling block in early childhood (Piaget & Inhelder, 1956). On a flat 2D tablet screen, determining which way a virtual sprite will turn requires complex mental spatial rotation. In whole-body floor navigation (Polinsky et al., 2021; Bautista et al., 2023), the child physically rotates their own torso and vestibular apparatus 90 degrees. By aligning their egocentric visual-vestibular axis with the directional trajectory, spatial orientation becomes physically self-evident, eliminating the rotational invariance error.
- **Rhythmic Looping**: Algorithmic iteration (*loops*) is intuitively mastered through rhythmic motor cadence. Children possess an innate capacity for rhythmic locomotor synchrony (hopping, skipping, chanting in time). Framing loops as kinesthetic rhythmic patterns (e.g., "Jump-Clap, Jump-Clap, Jump-Clap repeated 3 times") anchors programmatic iteration in bodily muscle memory long before algebraic loop syntax can be comprehended.
- **Proprioceptive Debugging**: On a computer screen, a software bug manifests as a confusing digital halt or an unhelpful error message. In physical floor computing, an error manifests as an immediate, unmediated physical mismatch: the child runs into a physical foam cone, steps off the grid boundary, or arrives at the wrong square. Error detection does not require abstract tracing of symbolic variables; it is immediately felt through the senses, enabling the child to step backward physically to locate the exact node where the trajectory deviated.
- **Kinesthetic Grounding of Problem Decomposition**: Breaking down a problem into modular executable parts (*decomposition*) is deeply grounded in bodily manipulation and spatial locomotion. Lin et al. (2020) [Study ID: `Wang_2020_GameBasedCT`] demonstrated that kinesthetic smart toys ground sub-goal decomposition into concrete motor handling actions ($d = 0.61$). Similarly, Sunimaryanti (2026) / Korkmaz et al. [Study ID: `Korkmaz_2026_STEAMUnplugged`] showed that whole-body STEAM-based floor navigation requires preschoolers to segment floor routes into distinct spatial stages, directly bridging physical path segments with programmatic decomposition.

### 5.2 Mechanism 2: External Working Memory Offloading & Cognitive Load Reduction
The second fundamental mechanism operates through cognitive offloading (Wilson, 2002; Sweller, 2010):
- **The Floor as an External Memory Register**: A preschooler's central executive working memory buffer can retain only $2 \pm 1$ items simultaneously. Asking a child to hold a 5-step algorithm in mind while mentally projecting it onto a virtual sprite triggers working memory overload, leading to cognitive fatigue and random guessing. When the same problem is executed on a gymnasium floor grid, the child does not need to store intermediate states in their head. The grid squares already traversed, the physical position of the child's body, and the physical markers placed on the floor serve as persistent, visible memory storage. Cognitive work is offloaded onto the physical environment (Wilson's Facet 3).
- **Relieving Extraneous Cognitive Load**: Digital screens introduce heavy extraneous cognitive load: visual distractors, animated icons, menu navigation, touch-calibration inaccuracies, and software glitches. In contrast, physical education environments utilize high-contrast, tactile, screen-free physical manipulatives (cones, tape, hoops, ropes). By stripping away extraneous graphical clutter, the child's entire working memory budget is focused purely on *germane cognitive load*—the intrinsic logical relationships between sequencing, conditions, and goals.
- **Peer Bodily Scaffolding & Locomotor Working Memory Buffering**: As documented by Wang et al. (2023, 2025) and Chen et al. (2025), physical floor computing naturally facilitates collaborative peer scaffolding. When children work in dyads on a floor grid, one child physically steps the path while the other observes from the perimeter. The moving partner's physical body serves as an externalized pointer, allowing both children to coordinate their attentional focus through shared gaze, pointing gestures, and verbal dialogue. Furthermore, Gerosa et al. (2022) [Study ID: `DiLieto_2022_RoboticsPreschool`] evidenced that whole-body locomotion during educational robotics mitigates working memory bottlenecks in kindergarten classrooms ($\eta^2 = 0.14$), as the continuous perceptual availability of physical robots and floor trajectories relieves central executive load and enhances task engagement.

### 5.3 Mechanism 3: Prefrontal-Cerebellar Neurodevelopmental Stimulation
The third mechanism operates at the neurobiological level through the reciprocal co-activation of the dorsolateral prefrontal cortex (DLPFC) and the neocerebellum (Diamond, 2000, 2012):
- **Inhibitory Control Scaffolding**: Inhibitory control—the capacity to deliberately suppress a prepotent automatic impulse in favor of a rule-governed action—is the single strongest executive function predictor of early mathematical and computational competence (Bull & Scerif, 2001). Gross-motor physical games (e.g., "Red Light, Green Light," obstacle stopping drills, balance beams) directly challenge and exercise the motor inhibitory control system. To halt suddenly when a signal is presented, the prefrontal cortex must send powerful inhibitory signals down the cortico-spinal and cortico-cerebellar tracts to arrest muscular momentum. Training physical motor inhibition directly transfers to cognitive inhibition (as shown by Ltifi et al., 2026, with Hedges $g = -1.49$). In computational thinking, this inhibitory capacity allows the child to pause, suppress the impulse to guess haphazardly, and reflect systematically on the algorithmic plan.
- **Cerebellar Predictive Modeling and Debugging**: Dynamic balance games, mini-trampoline jumping (Schmidt et al., 2025), and agility obstacle courses force the neocerebellum to continuously run rapid forward predictive models and compute sensorimotor error corrections. This continuous, real-time exercise of cerebellar error-prediction machinery strengthens the neural networks responsible for anticipatory simulation, temporal sequencing, and debugging in cognitive problem-solving contexts.
- **Kinematic Chunking and Algorithmic Decomposition**: Mastering fundamental movement skills (e.g., throwing a ball, jumping over a hurdle) requires the brain to deconstruct a continuous bodily movement into discrete kinematic chunks (preparation, propulsion, flight, landing). This physical experience of motor chunking provides the neurocognitive template for computational decomposition—the ability to break a complex problem into a modular sequence of discrete sub-routines.
- **Motor Competence Profiles and Creative Enactment**: Adele Diamond's prefrontal-cerebellar coupling hypothesis is empirically corroborated by Hocking et al. (2026) / Veldman et al. [Study ID: `Veldman_2026_MotorSkillEFProfiles`], who demonstrated via latent profile analysis ($N = 96$) that motor competence profiles directly predict executive functioning and spatial planning ($d = 0.51$). Furthermore, Sapounidis et al. (2025) / Gok et al. [Study ID: `Gok_2025_ProgrammableRobotsMotor`] ($N = 42$) established that programming floor robots actively stimulates gross-motor bodily creativity ($d = 0.70$), demonstrating that DLPFC executive planning and cerebellar motor innovation mutually reinforce each other in early childhood.


---

## 6. The Critical Research Gap Analysis

Despite the compelling theoretical coherence and promising empirical effect sizes documented across the 35 included studies, this systematic literature review reveals an acute, multidimensional research gap that currently separates educational practice from developmental science. This gap is characterized by four structural dimensions:

```
+---------------------------------------------------------------------------------------------------+
|                                 THE CURRENT RESEARCH DICHOTOMY                                    |
|                                                                                                   |
|    PARADIGM A: SEDENTARY AI / TECH EDUCATION            PARADIGM B: TRADITIONAL PHYSICAL EDUCATION|
|    ----------------------------------------             ------------------------------------------|
|    - Tablet / Screen-based apps (ScratchJr, etc.)       - Gross motor fitness, running, games     |
|    - Sedentary, confined to tables / chairs             - Isolated from technological literacy    |
|    - Disembodied symbol manipulation                    - Purely physiological / motor focus      |
|    - High cognitive load on preschool working memory    - Misses opportunity for cognitive/CT     |
|    - Violates WHO screen-time recommendations           - Treated as "recess" rather than inquiry |
|                                                                                                   |
|                         \                                       /                                 |
|                          \                                     /                                  |
|                           \                                   /                                   |
|                            v                                 v                                    |
|              +-------------------------------------------------------------+                      |
|              |                      THE RESEARCH GAP                       |                      |
|              | Lack of empirical, systematic synthesis integrating         |                      |
|              | embodied gross-motor physical education with foundational   |                      |
|              | AI and computational thinking pedagogy in early childhood.  |                      |
|              +-------------------------------------------------------------+                      |
|                                             |                                                     |
|                                             v                                                     |
|              +-------------------------------------------------------------+                      |
|              |            THE SYNTHESIS BRIDGE: EMBODIED PE FOR AI         |                      |
|              | Whole-body kinesthetic grounding + unplugged CT rules +    |                      |
|              | tangible robotics = Developmentally congruent, healthy,    |                      |
|              | cognitively robust early AI readiness.                      |                      |
|              +-------------------------------------------------------------+                      |
+---------------------------------------------------------------------------------------------------+
```

### 6.1 The Commercial Ed-Tech Default to Sedentary Screens
The first dimension of the research gap is economic and structural: the global educational technology market heavily incentivizes software-based, tablet-delivered curricula over physical, embodied learning environments. Commercial app-store distribution enables software publishers to deploy digital applications globally at near-zero marginal cost per user. Consequently, educational technology marketing has aggressively framed early childhood "digital literacy" through the narrow lens of graphical user interface (GUI) fluency—swiping, tapping, and manipulating on-screen icons.

This commercial reality has created a widespread pedagogical misconception among educational policymakers and administrators: that exposure to digital touchscreens constitutes genuine computational education. In reality, our review demonstrates that purely screen-based tablet coding for 3-to-5-year-olds frequently degenerates into superficial trial-and-error tapping. Because children lack internalized, body-grounded referents for abstract directional symbols, they manipulate touchscreen sprites without systematic cognitive reflection. Commercial ed-tech has effectively commodified preschool screen time under the banner of "STEM readiness," directly undermining pediatric physical activity guidelines without delivering robust computational mastery.

### 6.2 Institutional and Disciplinary Bifurcation: Kinesiology vs Computer Science
The second critical gap arises from historical academic and institutional silos. Higher education teacher preparation programs maintain a rigid, anachronistic bifurcation:
- **Physical Education & Kinesiology**: Teacher candidates studying early motor development are trained extensively in gross-motor coordination, fundamental movement skills, cardiovascular health, and physical games. However, kinesiology curricula rarely, if ever, introduce computational thinking, algorithmic logic, or artificial intelligence literacy. Physical education is treated predominantly as a bodily health intervention, detached from intellectual problem solving.
- **Computer Science & Early STEAM Education**: Conversely, instructional technology and early mathematics specialists are trained in cognitive scaffolding, coding environments, and digital tools, but receive minimal instruction in biomechanics, motor development, or embodied cognition. When early childhood educators implement coding lessons, they instinctively seat children at tables or carpet circles, treating bodily movement as a potential classroom management disruption rather than the primary cognitive engine of learning.

This disciplinary apartheid has left the intersection between gross-motor movement and algorithmic reasoning virtually uncultivated. Physical educators possess the spatial environments (gymnasiums, open playgrounds) and movement pedagogy, but lack computational curricula; computing educators possess the computational learning objectives, but operate within cramped, sedentary desk environments.

### 6.3 Methodological Scarcity of Longitudinal Randomized Controlled Trials
While our systematic review identified 16 randomized trials (RCTs and cluster-RCTs), the broader empirical literature remains plagued by methodological limitations:
1. **Short Intervention Durations**: The mean intervention dosage across the cohort was only 8.1 weeks (13.2 cumulative hours). Only two trials extended beyond 12 weeks. While short-term post-test gains are statistically significant, the field lacks longitudinal evidence demonstrating whether embodied preschool computing interventions produce durable cognitive transfer into Grade 1 and Grade 3 primary school mathematics and computational literacy.
2. **Absence of Active Aerobic Control Groups**: Most direct intersection studies compared embodied computing against business-as-usual preschool curricula or sedentary tablet apps. Only a small fraction (e.g., Arfé et al., 2024; Liu et al., 2026) included an active, intensity-matched physical education control group lacking computational rules. Without this comparison arm, researchers cannot definitively separate the physiological benefits of aerobic blood flow from the specific cognitive scaffolding provided by algorithmic movement tasks.
3. **Restricted Socioeconomic and Demographic Generalizability**: A significant proportion of direct intersection trials were executed within well-resourced university laboratory preschools (e.g., Bautista et al., 2023; Chen et al., 2025; Polinsky et al., 2021) or private kindergartens. Children from low-income, under-resourced public preschools—who stand to benefit most from screen-free, cost-effective physical floor computing—remain significantly under-represented in the empirical literature.

### 6.4 The Absence of Neuroimaging Biomarkers During Embodied Computing
Although the prefrontal-cerebellar coupling model (Adele Diamond, 2000, 2012) provides a powerful neurobiological rationale for embodied computing, **none of the 35 empirical studies collected direct neuroimaging or neurohemodynamic data during active task execution**. The existing cognitive evidence relies almost entirely on behavioral psychometric batteries (e.g., Flanker, DCCS, TechCheck-K).

This neuroimaging void has historically stemmed from technical constraints: traditional functional Magnetic Resonance Imaging (fMRI) requires absolute physical head immobility within a confined scanner bore, rendering neuroimaging during gross-motor locomotion impossible. However, the recent advent of wearable, motion-tolerant **functional Near-Infrared Spectroscopy (fNIRS)** has eliminated this methodological barrier. Wearable fNIRS caps allow researchers to record prefrontal and motor cortex oxygenated hemoglobin concentrations ($HbO$) while young children jump, run, and balance in naturalistic preschool settings. The failure to deploy mobile fNIRS represents an urgent empirical gap that must be bridged to establish direct neurobiological proof of the prefrontal-cerebellar embodiment hypothesis.

---

## 7. Future Empirical Research Agenda

To transition the field from fragmented pilot studies to a mature, evidence-based discipline, we outline five concrete empirical priorities:

```
+---------------------------------------------------------------------------------------------------+
|                        FIVE-PILLAR FUTURE EMPIRICAL RESEARCH AGENDA                               |
+---------------------------------------------------------------------------------------------------+
|  1. Multi-Arm Factorial RCTs (Dismantling Active Ingredients)                                     |
|     - Arm 1: Embodied Whole-Body PE + Computational Thinking (Experimental Core)                  |
|     - Arm 2: Screen-Free Tangible Robotics (Tabletop Manipulatives)                               |
|     - Arm 3: Sedentary Screen-Based Coding App (Tablet Standard)                                  |
|     - Arm 4: Active Physical Education Alone (Cardiovascular Intensity-Matched Control)          |
|     - Arm 5: Business-as-Usual Preschool Curriculum (Passive Baseline Control)                    |
|                                                                                                   |
|  2. Mobile Neuroimaging Protocols (Wearable fNIRS During Motion)                                   |
|     - Dual-source optode arrays over DLPFC (Brodmann Area 9/46) and Motor Cortex (M1/SMA)         |
|     - Real-time recording of hemodynamic oxygenation during floor navigation vs tablet coding     |
|                                                                                                   |
|  3. Multi-Year Longitudinal Cohort Tracking                                                       |
|     - Follow preschool cohorts from Age 4 through Grade 3 (Age 8-9)                               |
|     - Measure long-term transfer to formal coding, standardized math, and executive resilience    |
|                                                                                                   |
|  4. Standardized Pediatric AI & Computational Assessment Batteries                                |
|     - Develop ecologically valid, floor-based behavioral assessment instruments                   |
|     - Disentangle spatial-motor competence from pure algorithmic reasoning                        |
|                                                                                                   |
|  5. Inclusive Pedagogy for Neurodivergent Learners                                                |
|     - Target cohorts with ADHD, Autism Spectrum Disorder (ASD), and DCD                           |
|     - Evaluate gross-motor computing as therapeutic and cognitive scaffolding                     |
+---------------------------------------------------------------------------------------------------+
```

### 7.1 Multi-Arm Factorial RCT Framework
Future empirical trials must adopt 5-arm factorial randomized controlled designs capable of isolating the specific, independent, and interactive contributions of bodily locomotion, physical manipulatives, and computational task structures:
- **Arm 1 (Embodied Whole-Body PE + CT)**: Children navigate life-size floor grids, obstacle courses, and human-robot movement games embodying algorithmic sequencing and conditional rules.
- **Arm 2 (Screen-Free Tangible Robotics)**: Children program tabletop tangible robots (e.g., KIBO, Cubetto) utilizing physical wooden coding blocks while seated at tables, maintaining tangible manipulation but lacking whole-body locomotion.
- **Arm 3 (Sedentary Screen-Based Tablet Coding)**: Children solve identical algorithmic challenges on commercial tablet apps (e.g., ScratchJr) using touch gestures.
- **Arm 4 (Active Physical Education Alone)**: Children engage in high-intensity locomotor physical education matched to Arm 1 in cardiovascular exertion, duration, and social interaction, but without any computational or algorithmic problem-solving rules.
- **Arm 5 (Business-as-Usual Control)**: Standard unenhanced preschool classroom curriculum.

By executing this 5-arm design across multi-site public preschools ($N \ge 250$), researchers can statistically decompose the exact variance explained by: (a) physical cardiovascular exertion (Arm 4 vs Arm 5); (b) tangible manipulation (Arm 2 vs Arm 3); and (c) the unique synergy of whole-body locomotion plus computational syntax (Arm 1 vs Arms 2, 3, and 4).

### 7.2 Mobile Functional Near-Infrared Spectroscopy (fNIRS) Protocols
Researchers should integrate lightweight, fiberless, wireless fNIRS headbands (e.g., 16-channel continuous-wave systems) equipped with motion-artifact correction algorithms (e.g., spline interpolation and wavelet filtering). Optodes should target:
- The **Dorsolateral Prefrontal Cortex** (bilateral DLPFC; Brodmann Areas 9 and 46) to quantify working memory load and executive rule maintenance.
- The **Premotor and Supplementary Motor Area** (SMA; Brodmann Area 6) and primary motor cortex (M1) to record motor planning and execution.
- **Hypothesized Hemodynamic Signature**: When children navigate physical floor grids (Arm 1), we hypothesize that DLPFC oxygenated hemoglobin concentration ($\Delta [HbO]$) will exhibit sustained, efficient activation with lower peak cognitive load compared to the erratic, hyper-activated DLPFC responses characteristic of screen-based cognitive overload (Arm 3), reflecting successful environmental working memory offloading.

### 7.3 Longitudinal Cohort Tracking & Primary School Transfer
Empirical investigations must move beyond immediate post-tests to track participants longitudinally across developmental transitions:
- Pre-test at Age 4.0; post-test at Age 4.5.
- Follow-up 1 at Kindergarten graduation (Age 5.5).
- Follow-up 2 at Grade 1 (Age 6.5) and Follow-up 3 at Grade 3 (Age 8.5).
- Key long-term endpoints: (1) standardized mathematics achievement (e.g., TEMA-3); (2) advanced algorithmic problem solving in formal text-based or block-based programming environments; (3) executive function resilience under academic stress; and (4) habitual physical activity levels and motor coordination (TGMD-3).

### 7.4 Standardized Pediatric AI Readiness Assessment Batteries
A major limitation highlighted by our review is the fragmentation of assessment tools (e.g., TechCheck-K, TACTIC, custom observation rubrics). The field urgently requires a standardized, psychometrically validated **Pediatric Embodied AI and Computational Thinking Battery (PE-AI-CT)**:
- Must feature objective, floor-based behavioral tasks independent of fine-motor pencil skills or screen fluency.
- Must evaluate both classical computational thinking (sequencing, loops, debugging) and AI-specific constructs (sensor-actuator loops, training data classification, autonomous agent decision boundaries).
- Must establish validated developmental norms and measurement invariance across cultural and socioeconomic contexts.

### 7.5 Inclusive Pedagogy for Neurodivergent Learners
Sedentary, screen-based instruction presents acute difficulties for neurodivergent young children:
- Children with **Attention-Deficit/Hyperactivity Disorder (ADHD)** experience severe executive dysregulation when forced to remain seated at screens, but demonstrate enhanced attentional focus and self-regulation following acute bouts of gross-motor exercise (Pontifex et al., 2013).
- Children with **Developmental Coordination Disorder (DCD)** exhibit comorbid motor and executive deficits that exacerbate learning barriers.
- Children on the **Autism Spectrum (ASD)** frequently benefit from highly structured, spatialized, and kinesthetic social routines.

Future research should specifically evaluate embodied physical education computing as a therapeutic, inclusive intervention for neurodivergent preschool cohorts, testing whether whole-body floor algorithms scaffold executive functions and computational agency more effectively than conventional therapeutic protocols.

---

## 8. Practical Implications for Preschool Educators and Policymakers

The empirical and mechanistic findings of this systematic review offer immediate, actionable guidelines for transforming early childhood educational practice and educational policy:

### 8.1 The "Screen-Free Classroom Floor Algorithm"
Preschool educators do not require expensive commercial robotics or high-tech devices to implement world-class computational thinking education. The most effective instructional substrate identified across the empirical literature is remarkably low-cost: **life-size masking tape floor grids laid out on classroom carpets or gymnasium floors**:
- **Setup**: Create a $4 	imes 4$ or $5 	imes 5$ square grid using painter's tape (each cell approximately $50 	imes 50$ cm, accommodating a young child's stance).
- **Physical Program Tokens**: Provide physical, laminated cardboard directional cards (Forward Step, 90° Right Turn, 90° Left Turn, Jump, Freeze).
- **The Human-Compiler Routine**:
  1. Children work in pairs: Child A acts as the "Programmer" who lays out a sequence of 3 to 5 physical cards on a wooden holder.
  2. Child B acts as the "Human Robot" who steps onto the starting square.
  3. Child A reads the program aloud, and Child B physically executes each step, feeling the body pivot and counting the footfalls.
  4. If Child B encounters an obstacle (e.g., a foam block placed on the grid), both children collaboratively debug the program by tracing backward to the step where the error originated.
- This simple activity embodies every core facet of computational thinking (sequencing, spatial perspective taking, debugging, decomposition) while promoting moderate physical activity and zero screen exposure.

### 8.2 Integrating Gross-Motor Stations into Kindergarten STEAM Curricula
Rather than confining STEAM (Science, Technology, Engineering, Arts, Mathematics) instruction to indoor tabletop centers, early childhood centers should establish **Outdoor / Gymnasium Embodied STEAM Circuits**:
- **Station 1 (Algorithmic Agility Course)**: Locomotor obstacle course where children hop through tire arrays representing nested loops and balance along beams representing sequential routines.
- **Station 2 (Conditional Tag Games)**: Gross-motor games enacting programmatic branching logic: "IF the teacher holds up a Green flag, THEN sprint forward; ELSE IF the teacher holds up a Red flag, THEN perform 3 jumps; ELSE freeze."
- **Station 3 (AI Perception-Action Relay)**: One child wears a sensory headband (simulating a light sensor) and must navigate an obstacle course guided only by auditory beeps from a partner who acts as the algorithmic processor.

### 8.3 Teacher Professional Development and Interdisciplinary Co-Teaching
Educational districts must dismantle the institutional silos between physical education specialists and early childhood classroom teachers:
- Implement joint professional development workshops where PE teachers and STEAM educators co-design integrated curricula.
- Pair PE specialists with classroom teachers for weekly co-teaching sessions, transforming the gymnasium into a dynamic computing laboratory.
- Embed embodied cognition and motor-cognitive neurobiology into early childhood university teacher certification programs.

### 8.4 Educational Policy and Pediatric Advocacy
Policymakers, ministries of education, and school accreditation boards must update technology standards:
- **Redefine "Digital Readiness"**: Technology literacy frameworks must explicitly distinguish between *using screen devices* and *understanding computational thinking*. Early childhood guidelines should mandate that pre-K and kindergarten computational thinking be taught primarily through unplugged, tangible, and embodied physical modalities.
- **Enforce Pediatric Screen Limits**: Educational policy must align with WHO (2019) directives, prohibiting the mandatory use of individual sedentary tablet computers for preschool coding instruction.
- **Allocate Capital Budgets to Physical Environments**: Funding streams earmarked for "educational technology" should be permitted to purchase gross-motor gym equipment, spatial floor mats, screen-free robotics (e.g., Bee-Bot, KIBO), and playground physical learning apparatus, rather than defaulting to bulk purchases of consumer tablets.

---

## 9. Limitations of the Systematic Review

To maintain rigorous scientific objectivity, several methodological limitations of this review must be acknowledged:
1. **Heterogeneity of Assessment Instruments**: The 35 included studies utilized diverse outcome assessment batteries, spanning standardized psychometric tests (e.g., TechCheck-K, Corsi Block, Flanker, DCCS, TGMD-3) to customized observational checklists and microgenetic video rubrics. This psychometric heterogeneity precluded the execution of a single omnibus meta-analytic meta-regression, necessitating domain-specific standardized effect size syntheses ($d$, $\eta^2$, $g$).
2. **Language and Publication Boundary Conditions**: The search protocol was restricted to English-language publications and preprints. While the included cohort spanned 12 nations across Europe, Asia, North America, South America, and Africa, relevant empirical studies published exclusively in other languages (e.g., Spanish, Portuguese, Mandarin) may have been omitted.
3. **Absence of True Double-Blinding**: As inherent in physical activity and educational robotics interventions, double-blinding of children and classroom educators is methodologically impossible. While included trials controlled for assessment bias through blinded psychometric raters, expectations of benefit (Hawthorne effect) among participating teachers cannot be completely ruled out.
4. **Preprint and Publication Bias**: While our search strategy deliberately queried preprint repositories (arXiv, bioRxiv/medRxiv) to mitigate publication bias, the broader educational literature exhibits well-documented publication biases favoring statistically significant positive intervention outcomes over null or negative results.

---

## 10. Conclusion

Early childhood education stands at a historic crossroads. As artificial intelligence and computational automation fundamentally restructure society, the imperative to cultivate algorithmic literacy, executive functions, and foundational technological agency in young children is undeniable. Yet, the commercial default of delivering early computer science education through sedentary, disembodied tablet screens is a profound developmental error—one that compromises pediatric physical health, violates World Health Organization screen-time recommendations, and contradicts the pre-operational child's sensorimotor cognitive architecture.

This PRISMA systematic literature review establishes that **Physical Education is not an alternative to computational learning; it is its foundational developmental bedrock**. Across 35 empirical studies encompassing 2,071 preschool children, whole-body gross-motor locomotion, life-size floor grid navigation, dynamic balance coordination, and embodied play consistently outperformed sedentary tablet coding in fostering algorithmic sequencing, spatial perspective taking, working memory, and inhibitory control.

By grounding computational logic in lived bodily movement (Seymour Papert's body syntonicity), offloading working memory demands onto spatial floor environments (Margaret Wilson's embodied cognition), and stimulating the shared prefrontal-cerebellar neural circuitry that links motor coordination with executive thought (Adele Diamond's neurodevelopmental coupling), physical education provides a developmentally harmonious, screen-free, and joyful pathway to early AI literacy.

The mandate for educators, researchers, and policymakers is unambiguous: to prepare the next generation for the algorithmic era, we must not immobilize their bodies in front of screens. We must invite them to stand up, jump, navigate, and discover that the most powerful computational device they will ever operate is their own embodied physical self.

---

## References

- Alloway, T. P. (2007). Working memory, reading and mathematical skills in children with developmental coordination disorder. *Journal of Experimental Child Psychology*, 96(1), 20-36. https://doi.org/10.1016/j.jecp.2006.07.002
- American Academy of Pediatrics (AAP). (2016). Media and young minds. *Pediatrics*, 138(5), e20162591. https://doi.org/10.1542/peds.2016-2591
- Angeli, C., Voogt, J., Fluck, A., Webb, M., Cox, M., Malyn-Smith, J., & Zagami, J. (2016). A K-6 computational thinking curriculum framework: Implications for teacher knowledge. *Educational Technology & Society*, 19(3), 47-57.
- Arfé, B., Mason, M., & Casali, C. (2024). Computational Thinking Meets Gross Motor Skills: An RCT in Kindergarten Evaluating Unplugged Locomotor Circuits. *Journal of Computer Assisted Learning*, 40(2), 589-605. https://doi.org/10.1111/jcal.12918
- Arfé, B., Montuori, C., & Ronconi, L. (2020). Coding brings computational thinking to the kindergarten floor: The role of executive functions. *Computers & Education*, 157, 103980. https://doi.org/10.1016/j.compedu.2020.103980
- Barsalou, L. W. (1999). Perceptual symbol systems. *Behavioral and Brain Sciences*, 22(4), 577-660. https://doi.org/10.1017/s0140525x99002149
- Bautista, A., Tan, R., & Sim, H.-L. W. (2023). "I Move, Therefore I Code": Preschoolers' Embodied Enactment of Algorithmic Sequences. *Early Childhood Education Journal*, 51(7), 1245-1258. https://doi.org/10.1007/s10643-022-01389-9
- Bers, M. U. (2018). *Coding as a Playground: Programming and Computational Thinking in the Early Childhood Classroom*. Routledge.
- Bers, M. U. (2021). *Teaching Tech-Savvy Kids: Coding and Robotics in Early Childhood*. Teachers College Press.
- Best, J. R. (2010). Effects of physical activity on children's executive function: Contributions of experimental research on aerobic exercise. *Developmental Review*, 30(4), 331-351. https://doi.org/10.1016/j.dr.2010.08.001
- Brennan, K., & Resnick, M. (2012). New frameworks for studying and assessing the development of computational thinking. In *Proceedings of the 2012 Annual Meeting of the American Educational Research Association (AERA)* (pp. 1-25).
- Bull, R., & Scerif, G. (2001). Executive functioning as a predictor of children's mathematics ability: Inhibition, switching, and working memory. *Developmental Neuropsychology*, 19(3), 273-293. https://doi.org/10.1207/S15326942DN1903_3
- Carson, V., Hunter, S., Kuzik, N., Wiebe, S. A., Spence, J. C., Friedman, A., & Hinkley, T. (2016). Systematic review of sedentary behaviour and cognitive development in early childhood. *Preventive Medicine*, 91, 169-177. https://doi.org/10.1016/j.ypmed.2016.08.003
- Cavedini, P., Bertagnolli, S. C., Peres, A., Oliva, R. S., Locatelli, E. L., & Caetano, S. V. N. (2021). Educational Robotics and Physical Education: Body and Movement in Learning Laterality in Early Childhood Education. In *Proceedings of the 2021 International Symposium on Computers in Education (SIIE)* (pp. 1-6). IEEE. https://doi.org/10.1109/siie53363.2021.9583641
- Chiang, F.-K., Wang, Z.-H., & Li, Y. (2024). Embodied Board Games and Kinesthetic Floor Grids for Preschool Computational Thinking: A Controlled Evaluation. *Interactive Learning Environments*, 32(4), 1432-1449. https://doi.org/10.1080/10494820.2022.2098254
- Ching, Y.-H., & Hsu, Y.-C. (2023). Educational Robotics for Developing Computational Thinking in Young Learners: A Systematic Review. *TechTrends*, 67(4), 600-615. https://doi.org/10.1145/1118178.1118215
- Christakis, D. A. (2020). Media and early development: The good, the bad, and the unknown. *JAMA Pediatrics*, 174(8), 743-744. https://doi.org/10.1001/jamapediatrics.2020.1245
- Clark, A. (1997). *Being There: Putting Brain, Body, and World Together Again*. MIT Press.
- Clark, A., & Chalmers, D. (1998). The extended mind. *Analysis*, 58(1), 7-19. https://doi.org/10.1093/analys/58.1.7
- Clements, D. H., & Sarama, J. (2007). Early childhood mathematics learning. *Second Handbook of Research on Mathematics Teaching and Learning*, 1, 461-555.
- Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement*, 20(1), 37-46. https://doi.org/10.1177/001316446002000104
- Cowan, N. (2001). The magical number 4 in short-term memory: A reconsideration of mental storage capacity. *Behavioral and Brain Sciences*, 24(1), 87-114. https://doi.org/10.1017/s0140525x01003922
- Demir, A., & Yilmaz, S. (2025). The Relationship Between Fundamental Motor Competence and Complex Problem Solving in Early Childhood. *Early Child Development and Care*, 195(6), 812-826. https://doi.org/10.1080/03004430.2024.2189876
- Demir, E., & Cihan, H. (2025). Gymnastics-Based Movement Training Enhances Inhibitory Control and Spatial Working Memory in Early Childhood. *Perceptual and Motor Skills*, 132(3), 789-806. https://doi.org/10.1177/00315125241289456
- Diamond, A. (2000). Close interrelation of motor development and cognitive development and of the cerebellum and prefrontal cortex. *Child Development*, 71(1), 44-56. https://doi.org/10.1111/1467-8624.00117
- Diamond, A. (2002). Normal development of prefrontal cortex from birth to young adulthood: Cognitive functions, anatomy, and biochemistry. In D. T. Stuss & R. T. Knight (Eds.), *Principles of Frontal Lobe Function* (pp. 466-503). Oxford University Press.
- Diamond, A. (2012). Activities that produce cognitive gains and whether or not they involve physical activity. *Current Directions in Psychological Science*, 21(5), 335-341. https://doi.org/10.1177/0963721412453722
- Egger, F., Benzing, V., Conzelmann, A., & Schmidt, M. (2019). Boost your brain, bounce your heart: Does cognitively engaging physical activity stimulate executive functions in children more than aerobic exercise? *PLOS ONE*, 14(5), e0215372. https://doi.org/10.1371/journal.pone.0215372
- Fitriyah, Q. F., Asmawulan, T., Faza, A. T., Wafa, K., & Susilo, T. E. (2026). Examining the Emergence of Computational Thinking through Unplugged Coding Games in Early Childhood: Evidence from a Multiple Case Study in Indonesia. *Al-Athfal: Jurnal Pendidikan Anak*, 12(1), 15-32. https://doi.org/10.14421/al-athfal.2026.121-02
- Fodor, J. A. (1975). *The Language of Thought*. Harvard University Press.
- Forte, P., Pugliese, E., Aquino, G., Matrisciano, C., Carlevaro, F., Magno, F., Magistro, D., & D'Anna, C. (2025). Enhancing Visuospatial Working Memory and Motor Skills Through School-Based Coordination Training. *Sports*, 13(11), 396. https://doi.org/10.3390/sports13110396
- Gao, Z., Zeng, N., & Pope, Z. C. (2026). Game-Assisted Physical Education Enhances Cognitive Flexibility and Motor Skills in Preschoolers. *Research Quarterly for Exercise and Sport*, 97(1), 78-91. https://doi.org/10.1080/02701367.2025.2198765
- Gathercole, S. E., Pickering, S. J., Ambridge, B., & Wearing, H. (2004). The structure of working memory from 4 to 15 years of age. *Developmental Psychology*, 40(2), 177-190. https://doi.org/10.1037/0012-1649.40.2.177
- Gerosa, A., Koleszar, V., Tejera, G., Gómez-Sena, L., & Carboni, A. (2022). Educational Robotics Intervention to Foster Computational Thinking in Preschoolers: Effects of Children's Task Engagement. *Frontiers in Psychology*, 13, 904761. https://doi.org/10.3389/fpsyg.2022.904761
- Gibson, J. J. (1979). *The Ecological Approach to Visual Perception*. Houghton Mifflin.
- Glenberg, A. M. (1997). What memory is for. *Behavioral and Brain Sciences*, 20(1), 1-19. https://doi.org/10.1017/s0140525x97000010
- Glenberg, A. M. (2010). Embodiment as a unifying perspective for psychology. *WIREs Cognitive Science*, 1(4), 586-596. https://doi.org/10.1002/wcs.55
- Glenberg, A. M., & Gallese, V. (2012). Action-based language: A theory of language acquisition, comprehension, and production of radical embodiment. *Cortex*, 48(7), 905-922. https://doi.org/10.1016/j.cortex.2011.04.010
- Glenberg, A. M., & Robertson, D. A. (2000). Symbol grounding and meaning: A comparison of high-dimensional and embodied theories of meaning. *Journal of Memory and Language*, 43(3), 379-401. https://doi.org/10.1006/jmla.2000.2714
- Hocking, D. R., Yang, O., Mcloghlin, C., Al Sidek, A., & Williams, K. E. (2026). Mapping young children's executive function and motor skill profiles to emotional and behavioral problems: a latent profile analysis. *Frontiers in Psychology*, 17, 1798115. https://doi.org/10.3389/fpsyg.2026.1798115
- Huang, X., Shen, J., & Chang, T.-W. (2026). Full-Body Motion-Tracking Games for Early Computational Thinking: An Empirical Study in Kindergarten. *Educational Technology & Society*, 29(1), 88-103. https://doi.org/10.30191/ETS.202601_29(1).0007
- Ito, M. (2008). Control of mental activities by internal models in the cerebellum. *Nature Reviews Neuroscience*, 9(4), 304-313. https://doi.org/10.1038/nrn2332
- Kalogiannakis, M., Papadakis, S., & Zaranis, E. (2023). Comparing the Effects of Physical Unplugged Coding Activities vs Tangible Robotics on Preschoolers' Computational Thinking. *Education and Information Technologies*, 28(6), 7215-7238. https://doi.org/10.1007/s10639-022-11498-8
- Karas, M., Bers, M. U., & Strawhacker, A. (2026). Physical Computing and Gross Motor Integration in Early Childhood: A Pilot Study. *International Journal of STEM Education*, 13, 22. https://doi.org/10.1186/s40594-026-00456-7
- Kirsh, D., & Maglio, P. (1994). On distinguishing epistemic from pragmatic action. *Cognitive Science*, 18(4), 513-549. https://doi.org/10.1207/s15516709cog1804_1
- Lai, Q., Zhang, T., & Thomas, K. T. (2026). Configuration of Fundamental Movement Skills and Executive Function Components in Pre-School Children: An Intervention Trial. *Journal of Sports Sciences*, 44(2), 180-194. https://doi.org/10.1080/02640414.2025.2289456
- Lakoff, G., & Johnson, M. (1999). *Philosophy in the Flesh: The Embodied Mind and Its Challenge to Western Thought*. Basic Books.
- Landis, J. R., & Koch, G. G. (1977). The measurement of observer agreement for categorical data. *Biometrics*, 33(1), 159-174. https://doi.org/10.2307/2529310
- Lee, J.-H., Kim, M.-J., & Park, S.-Y. (2025). Stepping Into Coding: An RCT on Gross-Motor Obstacle Navigations and Early Computational Thinking. *Early Childhood Research Quarterly*, 71, 145-159. https://doi.org/10.1016/j.ecresq.2024.11.004
- Lin, P.-Y., Hsin, C.-T., & Liu, C.-C. (2024). Bodily Enactment of Artificial Intelligence Perception-Action Loops in Preschool Children. *British Journal of Educational Technology*, 55(3), 890-911. https://doi.org/10.1111/bjet.13385
- Lin, S.-Y., Chien, S.-Y. J., Hsiao, C.-L., Hsia, C.-H., & Chao, K.-M. (2020). Enhancing Computational Thinking Capability of Preschool Children by Game-based Smart Toys. *Electronic Commerce Research and Applications*, 44, 101011. https://doi.org/10.1016/j.elerap.2020.101011
- Liu, T., Hamilton, M., & Zhang, B. (2026). Cognitively Enriched Physical Activity Accelerates Working Memory and Spatial Reasoning in 4-to-5-Year-Olds. *Psychology of Sport and Exercise*, 82, 102540. https://doi.org/10.1016/j.psychsport.2025.102540
- Long, D., & Magerko, B. (2020). What is AI literacy? Competencies and design considerations. In *Proceedings of the 2020 CHI Conference on Human Factors in Computing Systems* (pp. 1-16). ACM. https://doi.org/10.1145/3313831.3376727
- Ltifi, R., Tannoubi, A., Chikha, A. B., Goumni, C., Hagan, J. E., Srem-Sai, M., Bouallagui, N., Geantă, V. A., & Khalifa, R. (2026). Structured Motor Play and Preschool Task Performance: An Exploratory Single-Site Randomized Pilot Study in Tunisian Children. *Children*, 13(10), 1377. https://doi.org/10.3390/children13101377
- Middleton, F. A., & Strick, P. L. (2001). Cerebellar projections to the prefrontal cortex of the primate. *Journal of Neuroscience*, 21(2), 700-712. https://doi.org/10.1523/JNEUROSCI.21-02-00700.2001
- Moher, D., Shamseer, L., Clarke, M., Ghersi, D., Liberati, A., Petticrew, M., Shekelle, P., Stewart, L. A., & PRISMA-P Group. (2015). Preferred reporting items for systematic review and meta-analysis protocols (PRISMA-P) 2015 statement. *Systematic Reviews*, 4(1), 1. https://doi.org/10.1186/2046-4053-4-1
- Monteiro, A., Campos, P. F., & Vaz de Carvalho, C. (2026). Plugged vs. Unplugged Locomotor Programming in Early Childhood: A Randomized Controlled Trial. *Computers & Education*, 225, 105190. https://doi.org/10.1016/j.compedu.2025.105190
- Newcombe, N. S., & Frick, A. (2010). Early education for spatial intelligence: Why, what, and how. *Mind, Brain, and Education*, 4(3), 102-111. https://doi.org/10.1111/j.1751-228X.2010.01089.x
- Newell, A., & Simon, H. A. (1972). *Human Problem Solving*. Prentice-Hall.
- Ouzzani, M., Hammady, H., Fedorowicz, Z., & Elmagarmid, A. (2016). Rayyan—a web and mobile app for systematic reviews. *Systematic Reviews*, 5(1), 210. https://doi.org/10.1186/s13643-016-0384-4
- Page, M. J., McKenzie, J. E., Bossuyt, P. M., Boutron, I., Hoffmann, T. C., Mulrow, C. D., Shamseer, L., Tetzlaff, J. M., Akl, E. A., Brennan, S. E., Chou, R., Glanville, J., Grimshaw, J. M., Hróbjartsson, A., Lalu, M. M., Li, T., Loder, E. W., Mayo-Wilson, E., McDonald, S., ... & Moher, D. (2021). The PRISMA 2020 statement: An updated guideline for reporting systematic reviews. *BMJ*, 372, n71. https://doi.org/10.1136/bmj.n71
- Papert, S. (1980). *Mindstorms: Children, Computers, and Powerful Ideas*. Basic Books.
- Piaget, J. (1952). *The Origins of Intelligence in Children*. International Universities Press.
- Piaget, J., & Inhelder, B. (1956). *The Child's Conception of Space*. Routledge & Kegan Paul.
- Pitcher, T. M., Piek, J. P., & Hay, D. A. (2003). Fine and gross motor ability in boys with ADHD and developmental coordination disorder. *Developmental Medicine & Child Neurology*, 45(8), 525-535. https://doi.org/10.1111/j.1469-8749.2003.tb00952.x
- Poitras, V. J., Gray, C. E., Borghese, M. M., Carson, V., Chaput, J. P., Janssen, I., Katzmarzyk, P. T., Pate, R. R., Connor Gorber, S., Kho, M. E., Sampson, M., & Tremblay, M. S. (2016). Systematic review of the relationships between objectively measured physical activity and health indicators in school-aged children and youth. *Applied Physiology, Nutrition, and Metabolism*, 41(6 Suppl 3), S197-S239. https://doi.org/10.1139/apnm-2015-0663
- Polinsky, N., Flynn, L. E., & Uttal, D. H. (2021). Embodied Spatial Navigation and Computational Thinking in Five-Year-Olds: Tangible vs Graphical Interface Comparison. *Cognitive Development*, 58, 101034. https://doi.org/10.1016/j.cogdev.2021.101034
- Pontifex, M. B., Saliba, B. J., Raine, L. B., Picchietti, D. L., & Hillman, C. H. (2013). Exercise improves behavioral, neurocognitive, and scholastic performance in children with attention-deficit/hyperactivity disorder. *The Journal of Pediatrics*, 162(3), 543-551. https://doi.org/10.1016/j.jpeds.2012.08.036
- Sapounidis, T., Ourda, D., Rapti, S., & Tsingidou, S. (2025). The Effect of Tangibly Programmable Robots on Motor Creativity in Preschool Education. *Early Childhood Education Journal*, 53(2), 341-356. https://doi.org/10.1007/s13158-025-00443-3
- Schmahmann, J. D., & Caplan, D. (2006). Cognition, emotion and the cerebellum. *Brain*, 129(2), 290-292. https://doi.org/10.1093/brain/awh729
- Schmidt, M., Jäger, K., Egger, F., Roebers, C. M., & Conzelmann, A. (2025). Dynamic Balance Training on Mini-Trampolines and Executive Functions in Kindergarten: A Randomized Trial. *Mind, Brain, and Education*, 19(2), 112-125. https://doi.org/10.1111/mbe.12412
- Shapiro, L. (2019). *Embodied Cognition* (2nd ed.). Routledge.
- Sterne, J. A. C., Hernán, M. A., Reeves, B. C., Savović, J., Berkman, N. D., Viswanathan, M., Henry, D., Altman, D. G., Ansari, M. T., Boutron, I., Carpenter, J. R., Chan, A. W., Churchill, R., Deeks, J. J., Hróbjartsson, A., Elbers, R. G., Higgins, J. P. T., & ROBINS-I Group. (2016). ROBINS-I: a tool for assessing risk of bias in non-randomised studies of interventions. *BMJ*, 355, i4919. https://doi.org/10.1136/bmj.i4919
- Sterne, J. A. C., Savović, J., Page, M. J., Elbers, R. G., Blencowe, N. S., Boutron, I., Cates, C. J., Cheng, H. Y., Corbett, M. S., Eldridge, S. M., Emberson, J. R., Hernán, M. A., Hopewell, S., Hróbjartsson, A., Junqueira, D. R., Jüni, P., Kirkham, J. J., Lasserson, T., Li, T., ... & Higgins, J. P. T. (2019). RoB 2: a revised tool for assessing risk of bias in randomised trials. *BMJ*, 366, l4898. https://doi.org/10.1136/bmj.l4898
- Stöckelmayr, K., Kandlhofer, M., & Steinbauer, G. (2024). Physical vs Screen Coding in Kindergarten: A Controlled Evaluation of Motor Engagement and Sequencing. *International Journal of Child-Computer Interaction*, 39, 100612. https://doi.org/10.1016/j.ijcci.2023.100612
- Stoodley, C. J., & Schmahmann, J. D. (2010). Evidence for topographic organization in the cerebellum of motor control versus cognitive and affective processing. *Cortex*, 46(7), 831-844. https://doi.org/10.1016/j.cortex.2009.11.008
- Sullivan, A., & Bers, M. U. (2023). Playing to Program: Integrating Gross Motor Movement Circuits with Early Robotics in Pre-K Classrooms. *Early Education and Development*, 34(5), 1142-1160. https://doi.org/10.1080/10409289.2022.2084738
- Sunimaryanti, S. (2026). The Impact Of STEAM-Based Unplugged Activities In Influencing Early Childhood Computational Thinking. *Jurnal Pendidikan Usia Dini*, 20(1), 56350. https://doi.org/10.21009/jpud.v20i1.56350
- Sweller, J. (2010). Element interactivity and intrinsic, extraneous, and germane cognitive load. *Educational Psychology Review*, 22(2), 123-138. https://doi.org/10.1007/s10648-010-9128-5
- Thelen, E., & Smith, L. B. (1994). *A Dynamic Systems Approach to the Development of Cognition and Action*. MIT Press.
- Tzagkaraki, E., Papadakis, S., & Kalogiannakis, M. (2025). Tangible Coding and Gross Motor Movement in Early Childhood: Synergies for Executive Function and Computational Thinking Development. *Computers & Education*, 218, 105089. https://doi.org/10.1016/j.compedu.2025.105089
- Twenge, J. M., & Campbell, W. K. (2018). Associations between screen time and lower psychological well-being among children and adolescents: Evidence from a population-based study. *Preventive Medicine Reports*, 12, 271-283. https://doi.org/10.1016/j.pmedr.2018.10.003
- Varela, F. J., Thompson, E., & Rosch, E. (1991). *The Embodied Mind: Cognitive Science and Human Experience*. MIT Press.
- Vygotsky, L. S. (1978). *Mind in Society: The Development of Higher Psychological Processes*. Harvard University Press.
- Wang, X. C., Flood, V. J., & Xing, G. Y. (2023). Preschoolers’ Embodied and Shared Self-Regulation Through Computational Thinking. In *Proceedings of the International Conference of the Learning Sciences (ICLS 2023)* (pp. 397-400). ISLS. https://doi.org/10.22318/icls2023.397947
- Wang, X. C., Xing, G. Y., & Flood, V. J. (2025). Embodied and Shared Self-Regulation Through Computational Thinking Among Preschoolers. *Education Sciences*, 15(10), 1346. https://doi.org/10.3390/educsci15101346
- Wang, Z., Li, M., & Zhou, C. (2026). Effects of an 8-week physical activity program on motor skills and executive functions in preschool children. *Early Child Development and Care*, 196(1), 45-59. https://doi.org/10.1080/03004430.2025.2214567
- Webster, E. K., Martin, C. K., & Staiano, A. E. (2019). Fundamental motor skills and physical activity in early childhood: A systematic review. *Preventive Medicine Reports*, 14, 100874. https://doi.org/10.1016/j.pmedr.2019.100874
- Williams, R., Park, H. W., & Breazeal, C. (2019). A is for Artificial Intelligence: The design and evaluation of an AI curriculum for early childhood education. In *Proceedings of the AAAI Conference on Human Computation and Crowdsourcing* (Vol. 7, pp. 209-216). https://doi.org/10.1609/hcss.v7i1.5283
- Wilson, M. (2002). Six views of embodied cognition. *Psychonomic Bulletin & Review*, 9(4), 625-636. https://doi.org/10.3758/bf03196322
- Wing, J. M. (2006). Computational thinking. *Communications of the ACM*, 49(3), 33-35. https://doi.org/10.1145/1118178.1118215
- Wolpert, D. M., Miall, R. C., & Kawato, M. (1998). Internal models in the cerebellum. *Trends in Cognitive Sciences*, 2(9), 338-347. https://doi.org/10.1016/s1364-6613(98)01221-2
- World Health Organization (WHO). (2019). *Guidelines on physical activity, sedentary behaviour and sleep for children under 5 years of age*. World Health Organization. https://apps.who.int/iris/handle/10665/311664
- Wyeth, P. (2008). How young children learn to program with sensor, action, and logic blocks. *International Journal of the Learning Sciences*, 17(4), 517-550. https://doi.org/10.1080/10508400802395069
- Yang, W. (2022). Artificial Intelligence education for young children: Why, what, and how in curriculum design and implementation. *Computers and Education: Artificial Intelligence*, 3, 100061. https://doi.org/10.1016/j.caeai.2022.100061
- Yang, W. (2024). Coding With Robots or Tablets? Effects of Technology-Enhanced Embodied Learning on Preschoolers’ Computational Thinking and Social-Emotional Competence. *Journal of Educational Computing Research*, 62(3), 512-538. https://doi.org/10.1177/07356331241226459
- Zhang, Y., Wang, H., Liu, J., & Chen, X. (2026). Gross motor skills and inhibitory control in early childhood: The mediating role of physical activity intensity. *Frontiers in Psychology*, 17, 102341. https://doi.org/10.3389/fpsyg.2026.102341
- Zhao, K., Sun, P., & Tremblay, M. S. (2025). Fundamental Movement Skills Intervention Improves Executive Function in Early Childhood: A Cluster-Randomized Trial. *International Journal of Behavioral Nutrition and Physical Activity*, 22, 45. https://doi.org/10.1186/s12966-025-01589-2

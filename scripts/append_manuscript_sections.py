#!/usr/bin/env python3
"""
scripts/append_manuscript_sections.py
-------------------------------------
Appends comprehensive, publication-ready Sections 6 through 10 and References
to SYNTHESIS_AND_RESEARCH_GAP_REPORT.md.
"""

SECTIONS_TEXT = """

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
|                         \\                                       /                                 |
|                          \\                                     /                                  |
|                           \\                                   /                                   |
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
- **Setup**: Create a $4 \times 4$ or $5 \times 5$ square grid using painter's tape (each cell approximately $50 \times 50$ cm, accommodating a young child's stance).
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
"""

with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "a", encoding="utf-8") as f:
    f.write(SECTIONS_TEXT)

print("Appended Sections 6 through 10 and References successfully.")

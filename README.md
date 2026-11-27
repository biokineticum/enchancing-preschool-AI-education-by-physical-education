# Enhancing Preschool AI Education Through Physical Education

[![GitHub Pages](https://img.shields.io/badge/Website-Parents_Guide_(EN_%2F_PL)-2A7B6F?style=for-the-badge)](https://biokineticum.github.io/enchancing-preschool-AI-education-by-physical-education/)
[![PRISMA 2020](https://img.shields.io/badge/Standard-PRISMA_2020-18283B?style=for-the-badge)](./PRISMA_FLOW_DIAGRAM.md)
[![Screen-Free](https://img.shields.io/badge/Intervention-100%25_Screen--Free-D95D39?style=for-the-badge)](./INTERVENTION_CURRICULUM_AND_LESSON_PLANS.md)

An open-science project investigating how **real, embodied physical education (PE)** and gross-motor movement can cultivate foundational computational thinking, executive functions, and **AI readiness in preschool children (ages 3–6)**—without relying on sedentary screens or tablets.

> **For Parents (EN / PL):** Visit the interactive bilingual educational website on GitHub Pages:  
> 👉 **[https://biokineticum.github.io/enchancing-preschool-AI-education-by-physical-education/](https://biokineticum.github.io/enchancing-preschool-AI-education-by-physical-education/)**

---

## Key Findings from the PRISMA 2020 Systematic Review

- **Scope:** 4 academic databases queried (PubMed/MEDLINE, Europe PMC, OpenAlex, arXiv/bioRxiv) → 511 candidate records → 492 unique records screened by two independent reviewers ($\kappa = 0.8341$, $95\%\text{ CI: } [0.7664, 0.9019]$) → **35 empirical studies ($N = 2,071$ preschoolers across 17 countries/regions)**.
- **Quantitative Advantage of Movement over Sedentary Screens:**
  - Algorithmic sequencing: $d = 0.64\text{–}0.85$
  - Spatial problem solving: $d = 0.50\text{–}0.74$
  - Working memory: $d = 0.54\text{–}0.72$
  - Inhibitory control (self-regulation): $d = 0.59\text{–}1.49$
- **Core Mechanisms:**
  1. **Body Syntonicity (Papert):** Preschoolers map abstract algorithmic rules onto their own bodily locomotion and 90° turns.
  2. **Spatial Working Memory Offloading (Wilson):** Floor grids and physical markers bypass the $2 \pm 1$ chunk working memory limit.
  3. **Prefrontal–Cerebellar Coupling (Diamond):** Cognitively enriched gross-motor play co-activates motor and executive control networks.
- **Identified Research Gap:** Existing literature rarely bridges gross-motor PE directly with core AI concepts (perception–action loops, feature classification, decision boundaries, reinforcement feedback), motivating the **EMBODY-AI** curriculum and RCT protocols.

---

## Repository Contents

### 1. Systematic Literature Review (PRISMA 2020)
- [`SYSTEMATIC_REVIEW_PROTOCOL.md`](./SYSTEMATIC_REVIEW_PROTOCOL.md) — PICO framework, inclusion/exclusion codebook, and PRISMA-P alignment.
- [`DATABASE_SEARCH_LOG.md`](./DATABASE_SEARCH_LOG.md) — Exact search strings, API endpoints, and hit counts.
- [`RAYYAN_SCREENING_RECORDS.md`](./RAYYAN_SCREENING_RECORDS.md) — Dual-reviewer screening decisions, Cohen's $\kappa$, and conflict arbitration log.
- [`PRISMA_FLOW_DIAGRAM.md`](./PRISMA_FLOW_DIAGRAM.md) — Complete PRISMA 2020 flow diagram ($\Delta = 0$).
- [`STUDY_CHARACTERISTICS_MATRIX.md`](./STUDY_CHARACTERISTICS_MATRIX.md) — 10-domain, 30-variable extraction matrix across all 35 studies.
- [`SYNTHESIS_AND_RESEARCH_GAP_REPORT.md`](./SYNTHESIS_AND_RESEARCH_GAP_REPORT.md) — Full publication-ready synthesis manuscript and research gap analysis.

### 2. Screen-Free Curriculum & Empirical Trial Protocols
- [`INTERVENTION_CURRICULUM_AND_LESSON_PLANS.md`](./INTERVENTION_CURRICULUM_AND_LESSON_PLANS.md) — **EMBODY-AI** 12-week, 24-lesson, 100% screen-free preschool PE curriculum.
- [`RCT_STUDY_PROTOCOL_SPIRIT_CONSORT.md`](./RCT_STUDY_PROTOCOL_SPIRIT_CONSORT.md) — International 5-arm Cluster-RCT protocol (SPIRIT 2013 / CONSORT 2010).
- [`PROPOZYCJA_BADANIA_PL_EMBODY_AI.md`](./PROPOZYCJA_BADANIA_PL_EMBODY_AI.md) — Polish adaptation (`EMBODY-AI-PL`, 3-arm Cluster-RCT for Polish public preschools).

### 3. Open Data, Reproducibility Scripts & Parent Website
- [`data/`](./data/) — Deduplicated candidates, Rayyan decisions CSV, included cohort JSON, and 35-study matrix CSV.
- [`scripts/`](./scripts/) — Python scripts for database queries, dual-screening simulation, matrix generation, and 65-assertion integrity verification.
- [`docs/`](./docs/) — Bilingual (English & Polish) educational website for parents hosted via GitHub Pages.

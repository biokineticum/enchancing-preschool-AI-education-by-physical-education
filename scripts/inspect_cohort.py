import json

with open('data/included_studies_cohort.json', 'r', encoding='utf-8') as f:
    cohort = json.load(f)

print(f"Total studies: {len(cohort)}")
for i, s in enumerate(cohort):
    print(f"[{i+1}] {s['study_id']} ({s.get('year')}) - {s.get('inclusion_category')}")
    print(f"    Title: {s.get('title')}")
    print(f"    Authors: {s.get('authors')}")
    print(f"    DOI: {s.get('doi')} | PMID: {s.get('pmid')} | PMC: {s.get('pmcid')}")
    print(f"    Design: {s.get('study_design')} | Setting: {s.get('educational_setting')} | Total N: {s.get('sample_size_total')}")
    print(f"    Age: {s.get('age_range')} | Mov: {s.get('movement_modality')} | Emb: {s.get('embodiment_level')} | Tech: {s.get('technology_substrate')}")
    print(f"    Outcomes: {s.get('primary_outcomes_assessed')}")
    print(f"    Findings: {s.get('key_empirical_findings')}")
    print(f"    RoB: {s.get('risk_of_bias')}")
    print("-" * 60)

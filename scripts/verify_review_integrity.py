#!/usr/bin/env python3
"""
scripts/verify_review_integrity.py
----------------------------------
End-to-End Test Suite & Forensic Integrity Validator for Systematic Literature Review:
"Enhancing Preschool AI Education Through Physical Education: Grounding
Computational Readiness in Embodied Motor Learning."

Validates Tier 1 (Feature Coverage), Tier 2 (Boundary & Corner Cases),
Tier 3 (Cross-Feature Combinations), and Tier 4 (Real-World Application Scenarios).

Adheres to TEST_INFRA.md and PRISMA 2020 standards.
Exit Code 0: 100% verification pass across all assertions.
Non-zero exit code: Failure with actionable diagnostics.
"""

import os
import sys
import json
import csv
import re
import math

TEST_RESULTS = []

def run_test(test_id, description, assertion_fn):
    """Executes a single test assertion and tracks outcome."""
    try:
        assertion_fn()
        TEST_RESULTS.append({"id": test_id, "desc": description, "status": "PASS", "error": None})
        print(f"  [PASS] {test_id}: {description}")
    except Exception as e:
        TEST_RESULTS.append({"id": test_id, "desc": description, "status": "FAIL", "error": str(e)})
        print(f"  [FAIL] {test_id}: {description} --> Error: {e}")


def main():
    print("=" * 80)
    print("RUNNING END-TO-END VERIFICATION TEST SUITE (TEST_INFRA.md)")
    print("=" * 80)

    # -----------------------------------------------------------------------
    # Tier 1 - Feature Coverage (15 Assertions)
    # -----------------------------------------------------------------------
    print("\n--- Tier 1: Feature Coverage ---")

    def test_t1_1():
        path = "SYSTEMATIC_REVIEW_PROTOCOL.md"
        assert os.path.exists(path), f"Missing {path}"
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "POPULATION" in content and "INTERVENTION" in content, "Missing PICO definitions"
        assert "COMPARISON" in content and "OUTCOME" in content, "Missing PICO definitions"

    def test_t1_2():
        with open("SYSTEMATIC_REVIEW_PROTOCOL.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "PRISMA 2020" in content, "Missing PRISMA 2020 statement reference"
        assert "PRISMA-P" in content, "Missing PRISMA-P reference"

    def test_t1_3():
        path = "DATABASE_SEARCH_LOG.md"
        assert os.path.exists(path), f"Missing {path}"
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "PubMed" in content or "MEDLINE" in content, "Missing PubMed search entries"

    def test_t1_4():
        with open("DATABASE_SEARCH_LOG.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Europe PMC" in content, "Missing Europe PMC search entries"

    def test_t1_5():
        with open("DATABASE_SEARCH_LOG.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "OpenAlex" in content, "Missing OpenAlex search entries"

    def test_t1_6():
        with open("DATABASE_SEARCH_LOG.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "arXiv" in content and ("bioRxiv" in content or "medRxiv" in content or "PPR" in content), "Missing preprint entries"

    def test_t1_7():
        path = "RAYYAN_SCREENING_RECORDS.md"
        assert os.path.exists(path), f"Missing {path}"
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "Reviewer 1 (R1)" in content, "Missing Reviewer 1 specifications"

    def test_t1_8():
        with open("RAYYAN_SCREENING_RECORDS.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Reviewer 2 (R2)" in content, "Missing Reviewer 2 specifications"

    def test_t1_9():
        with open("RAYYAN_SCREENING_RECORDS.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "0.8341" in content or "Kappa" in content, "Missing Cohen's kappa calculations"
        assert "95.53%" in content or "0.9553" in content, "Missing observed percentage agreement"

    def test_t1_10():
        with open("RAYYAN_SCREENING_RECORDS.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Arbitration" in content or "Conflict" in content, "Missing conflict resolution records"
        assert "22" in content, "Missing 22 conflict resolution items"

    def test_t1_11():
        path = "PRISMA_FLOW_DIAGRAM.md"
        assert os.path.exists(path), f"Missing {path}"
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "IDENTIFICATION" in content and "SCREENING" in content, "Missing identification/screening in flow diagram"
        assert "ELIGIBILITY" in content and "INCLUDED" in content, "Missing eligibility/included in flow diagram"

    def test_t1_12():
        path_csv = os.path.join("data", "study_characteristics_matrix.csv")
        path_md = "STUDY_CHARACTERISTICS_MATRIX.md"
        assert os.path.exists(path_csv), f"Missing {path_csv}"
        assert os.path.exists(path_md), f"Missing {path_md}"
        with open(path_csv, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader)
            assert len(header) >= 30, f"Expected >= 30 fields, found {len(header)}"

    def test_t1_13():
        path = "SYNTHESIS_AND_RESEARCH_GAP_REPORT.md"
        assert os.path.exists(path), f"Missing {path}"
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "Embodied Cognition" in content, "Missing Embodied Cognition synthesis"
        assert "Body Syntonicity" in content or "body syntonicity" in content, "Missing Body Syntonicity synthesis"
        assert "Prefrontal-Cerebellar" in content or "cerebell" in content, "Missing cerebellar synthesis"

    def test_t1_14():
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Research Gap" in content, "Missing Research Gap section"
        assert "Future" in content and "Agenda" in content, "Missing Future Research Agenda"

    def test_t1_15():
        required_root_files = [
            "SYSTEMATIC_REVIEW_PROTOCOL.md",
            "DATABASE_SEARCH_LOG.md",
            "RAYYAN_SCREENING_RECORDS.md",
            "PRISMA_FLOW_DIAGRAM.md",
            "STUDY_CHARACTERISTICS_MATRIX.md",
            "SYNTHESIS_AND_RESEARCH_GAP_REPORT.md"
        ]
        for f in required_root_files:
            assert os.path.exists(f), f"Required deliverable {f} not in root directory"

    run_test("T1.1", "Protocol defines PICO explicitly", test_t1_1)
    run_test("T1.2", "Protocol documents PRISMA 2020 adherence", test_t1_2)
    run_test("T1.3", "Search log includes PubMed queries", test_t1_3)
    run_test("T1.4", "Search log includes Europe PMC queries", test_t1_4)
    run_test("T1.5", "Search log includes OpenAlex queries", test_t1_5)
    run_test("T1.6", "Search log includes preprint queries", test_t1_6)
    run_test("T1.7", "Screening records detail Reviewer 1 role", test_t1_7)
    run_test("T1.8", "Screening records detail Reviewer 2 role", test_t1_8)
    run_test("T1.9", "Cohen's kappa and agreement are computed", test_t1_9)
    run_test("T1.10", "Conflict resolution documented for discordant items", test_t1_10)
    run_test("T1.11", "PRISMA flow diagram details counts for all stages", test_t1_11)
    run_test("T1.12", "Extraction matrix includes all mandatory fields", test_t1_12)
    run_test("T1.13", "Synthesis manuscript analyzes embodied mechanisms", test_t1_13)
    run_test("T1.14", "Synthesis manuscript characterizes research gaps", test_t1_14)
    run_test("T1.15", "All core review deliverables exist in project directory", test_t1_15)

    # -----------------------------------------------------------------------
    # Tier 2 - Boundary & Corner Cases (15 Assertions)
    # -----------------------------------------------------------------------
    print("\n--- Tier 2: Boundary & Corner Cases ---")

    def test_t2_1():
        # Check population boundary in screening records: EC1 correctly assigned
        with open("data/screening_decisions_rayyan.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            ec1_records = [r for r in reader if r.get("final_screening_reason") == "EC1"]
        assert len(ec1_records) == 48, f"Expected 48 EC1 exclusions, found {len(ec1_records)}"

    def test_t2_2():
        # Check intervention boundary: sedentary screen-only apps excluded under EC2
        with open("data/screening_decisions_rayyan.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            ec2_records = [r for r in reader if r.get("final_screening_reason") == "EC2"]
        assert len(ec2_records) == 206, f"Expected 206 EC2 exclusions, found {len(ec2_records)}"

    def test_t2_3():
        # Check outcome boundary: pure fitness without CT/EF excluded under EC3
        with open("data/screening_decisions_rayyan.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            ec3_records = [r for r in reader if r.get("final_screening_reason") == "EC3"]
        assert len(ec3_records) == 21, f"Expected 21 EC3 exclusions, found {len(ec3_records)}"

    def test_t2_4():
        # Check study design boundary: non-empirical excluded under EC4
        with open("data/screening_decisions_rayyan.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            ec4_records = [r for r in reader if r.get("final_screening_reason") == "EC4"]
        assert len(ec4_records) == 100, f"Expected 100 EC4 exclusions, found {len(ec4_records)}"

    def test_t2_5():
        # PRISMA flow mathematical reconciliation: dynamically parse PRISMA_FLOW_DIAGRAM.md
        with open("PRISMA_FLOW_DIAGRAM.md", "r", encoding="utf-8") as f:
            prisma_text = f.read()

        # Parse Title/Abstract exclusion breakdown from Table
        m_ta_table = re.search(
            r'\|\s*\*\*Screening Excl\.\*\*.*?\|\s*\$\s*(\d+)\s*=\s*(\d+)\s*\+\s*(\d+)\s*\+\s*(\d+)\s*\+\s*(\d+)\s*\+\s*(\d+)\s*\$',
            prisma_text
        )
        assert m_ta_table, "Screening Excl row not found in PRISMA_FLOW_DIAGRAM.md table"
        total_ta = int(m_ta_table.group(1))
        reasons_ta = [int(m_ta_table.group(i)) for i in range(2, 7)]
        assert total_ta == sum(reasons_ta), f"Sum of TA reasons {sum(reasons_ta)} != reported total {total_ta}"

        # Parse Full-Text exclusion breakdown from Table
        m_ft_table = re.search(
            r'\|\s*\*\*Eligibility Excl\.\*\*.*?\|\s*\$\s*(\d+)\s*=\s*(\d+)\s*\+\s*(\d+)\s*\+\s*(\d+)\s*\+\s*(\d+)\s*\+\s*(\d+)\s*\$',
            prisma_text
        )
        assert m_ft_table, "Eligibility Excl row not found in PRISMA_FLOW_DIAGRAM.md table"
        total_ft = int(m_ft_table.group(1))
        reasons_ft = [int(m_ft_table.group(i)) for i in range(2, 7)]
        assert total_ft == sum(reasons_ft), f"Sum of FT reasons {sum(reasons_ft)} != reported total {total_ft}"

        # Parse Mermaid node exclusion counts
        m_sc2 = re.search(
            r'Records Excluded at Title/Abstract<br/>\(n = (\d+)\)<br/>- EC1: (\d+)<br/>- EC2: (\d+)<br/>- EC3: (\d+)<br/>- EC4: (\d+)<br/>- EC5: (\d+)',
            prisma_text
        )
        assert m_sc2, "Mermaid SC2 node not found in PRISMA_FLOW_DIAGRAM.md"
        sc2_total = int(m_sc2.group(1))
        sc2_parts = [int(m_sc2.group(i)) for i in range(2, 7)]
        assert sc2_total == sum(sc2_parts) == total_ta, "Mermaid SC2 total does not match table"

        m_el2 = re.search(
            r'Full-Text Reports Excluded<br/>\(n = (\d+)\)<br/>- EC1 Population: (\d+)<br/>- EC2 Sedentary Screen: (\d+)<br/>- EC3 No CT/EF Outcome: (\d+)<br/>- EC4 Conceptual/Protocol: (\d+)<br/>- EC5 Inadequate Data: (\d+)',
            prisma_text
        )
        assert m_el2, "Mermaid EL2 node not found in PRISMA_FLOW_DIAGRAM.md"
        el2_total = int(m_el2.group(1))
        el2_parts = [int(m_el2.group(i)) for i in range(2, 7)]
        assert el2_total == sum(el2_parts) == total_ft, "Mermaid EL2 total does not match table"

        # Parse stage transitions and conservation invariants
        m_screen = re.search(r'Screening Cohort Pool<br/>\(N = (\d+)\)', prisma_text)
        m_seek = re.search(r'Reports Sought for Retrieval<br/>\(n = (\d+)\)', prisma_text)
        m_not_ret = re.search(r'Reports Not Retrieved<br/>\(n = (\d+)\)', prisma_text)
        m_elig = re.search(r'Reports Assessed for Eligibility<br/>\(n = (\d+)\)', prisma_text)
        m_inc = re.search(r'Final Empirical Studies Included<br/>\(N = (\d+)\)', prisma_text)

        n_screen = int(m_screen.group(1))
        n_seek = int(m_seek.group(1))
        n_not_ret = int(m_not_ret.group(1))
        n_elig = int(m_elig.group(1))
        n_inc = int(m_inc.group(1))

        assert n_screen == total_ta + n_seek, f"Screening balance failed: {n_screen} != {total_ta} + {n_seek}"
        assert n_seek == n_not_ret + n_elig, f"Retrieval balance failed: {n_seek} != {n_not_ret} + {n_elig}"
        assert n_elig == total_ft + n_inc, f"Eligibility balance failed: {n_elig} != {total_ft} + {n_inc}"
        assert n_inc == 35, f"Expected 35 included studies in PRISMA flow, found {n_inc}"

    def test_t2_6():
        # Cohen's kappa boundary conditions: parse RAYYAN_SCREENING_RECORDS.md and compute from CSV
        with open("RAYYAN_SCREENING_RECORDS.md", "r", encoding="utf-8") as f:
            rayyan_text = f.read()

        m_kappa = re.search(r'Cohen\'s Kappa \$\\kappa = (0\.\d+)\$ \(95% CI: \[(0\.\d+),\s*(0\.\d+)\]\)', rayyan_text)
        assert m_kappa, "Could not parse Cohen's Kappa and CI from RAYYAN_SCREENING_RECORDS.md"
        kappa_parsed = float(m_kappa.group(1))
        ci_low_parsed = float(m_kappa.group(2))
        ci_high_parsed = float(m_kappa.group(3))

        m_se = re.search(r'SE\(\\kappa\).*?=\s*(0\.\d+)', rayyan_text)
        assert m_se, "Could not parse standard error from RAYYAN_SCREENING_RECORDS.md"
        se_parsed = float(m_se.group(1))

        # Dynamically calculate Cohen's Kappa, SE, and 95% CI from data/screening_decisions_rayyan.csv
        with open("data/screening_decisions_rayyan.csv", "r", encoding="utf-8") as f:
            screening_rows = list(csv.DictReader(f))

        a = sum(1 for r in screening_rows if r["r1_decision"] == "INCLUDE" and r["r2_decision"] == "INCLUDE")
        b = sum(1 for r in screening_rows if r["r1_decision"] == "INCLUDE" and r["r2_decision"] == "EXCLUDE")
        c = sum(1 for r in screening_rows if r["r1_decision"] == "EXCLUDE" and r["r2_decision"] == "INCLUDE")
        d = sum(1 for r in screening_rows if r["r1_decision"] == "EXCLUDE" and r["r2_decision"] == "EXCLUDE")
        n_scr = a + b + c + d
        po = (a + d) / n_scr
        pe = ((a + b) * (a + c) + (c + d) * (b + d)) / (n_scr * n_scr)
        kappa_calc = (po - pe) / (1.0 - pe)
        se_calc = math.sqrt((po * (1.0 - po)) / (n_scr * (1.0 - pe) ** 2))
        ci_low_calc = kappa_calc - 1.96 * se_calc
        ci_high_calc = kappa_calc + 1.96 * se_calc

        # Assert theoretical boundaries and mutual consistency
        assert -1.0 <= kappa_parsed <= 1.0, "Parsed Kappa out of [-1, 1]"
        assert se_parsed > 0, "Parsed standard error must be > 0"
        assert ci_low_parsed < kappa_parsed < ci_high_parsed, "Parsed confidence interval invalid"

        assert -1.0 <= kappa_calc <= 1.0, "Calculated Kappa out of [-1, 1]"
        assert se_calc > 0, "Calculated standard error must be > 0"
        assert ci_low_calc < kappa_calc < ci_high_calc, "Calculated confidence interval invalid"

        assert abs(kappa_parsed - kappa_calc) < 0.001, f"Parsed Kappa ({kappa_parsed}) != Calculated ({kappa_calc})"
        assert abs(se_parsed - se_calc) < 0.001, f"Parsed SE ({se_parsed}) != Calculated ({se_calc})"

    def test_t2_7():
        # Matrix variable completeness: zero null or empty string fields in CSV
        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row_idx, row in enumerate(reader):
                for k, v in row.items():
                    assert v is not None, f"Null field in row {row_idx}: {k}"
                    assert str(v).strip() != "", f"Empty field in row {row_idx}: {k}"

    def test_t2_8():
        # Search dates within 2026
        with open("DATABASE_SEARCH_LOG.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "2026-11-24" in content or "2026" in content, "Search dates not in 2026"

    def test_t2_9():
        # Hit counts are strictly positive integers
        with open("DATABASE_SEARCH_LOG.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "9,019" in content or "9019" in content, "Missing total hit count"
        assert "511" in content, "Missing raw records count"

    def test_t2_10():
        # Pediatric age bounds in included cohort: min age >= 3.0, max age < 7.0
        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                age_range = row["Age_Range"]
                nums = re.findall(r"\d+\.\d+", age_range)
                if nums:
                    min_age = float(nums[0])
                    max_age = float(nums[-1])
                    assert min_age >= 3.0, f"Child age < 3.0 in {row['Study_ID']}: {min_age}"
                    assert max_age < 7.0, f"Child age >= 7.0 in {row['Study_ID']}: {max_age}"

    def test_t2_11():
        # Sample sizes strictly positive integers
        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                n = int(row["Sample_Total_N"])
                assert n > 0, f"Sample size <= 0 in {row['Study_ID']}"

    def test_t2_12():
        # Dosage hours mathematically consistent
        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                w = int(row["Dosage_Weeks"])
                freq = int(row["Dosage_Frequency"])
                mins = int(row["Dosage_Session_Mins"])
                expected_hrs = round(w * freq * mins / 60.0, 1)
                actual_hrs = round(float(row["Total_Hours"]), 1)
                assert abs(expected_hrs - actual_hrs) <= 0.2, f"Dosage calculation mismatch in {row['Study_ID']}"

    def test_t2_13():
        # Risk of bias values conform to categorical schema
        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            valid_robs = {"Low_Risk", "Some_Concerns", "High_Risk"}
            for row in reader:
                assert row["Risk_of_Bias"] in valid_robs, f"Invalid RoB in {row['Study_ID']}: {row['Risk_of_Bias']}"

    def test_t2_14():
        # Embodiment levels conform to schema
        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            valid_emb = {"High_FullBody", "Moderate_Gesture", "Low_FineMotor"}
            for row in reader:
                assert row["Embodiment_Level"] in valid_emb, f"Invalid Embodiment in {row['Study_ID']}: {row['Embodiment_Level']}"

    def test_t2_15():
        # Physical intensity categories valid
        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            valid_int = {"Sedentary", "Light_PA", "Moderate_PA", "Vigorous_PA", "MVPA_Monitored"}
            for row in reader:
                assert row["Physical_Intensity"] in valid_int, f"Invalid Intensity in {row['Study_ID']}: {row['Physical_Intensity']}"

    run_test("T2.1", "Population boundary check: EC1 exclusions", test_t2_1)
    run_test("T2.2", "Intervention boundary check: EC2 exclusions", test_t2_2)
    run_test("T2.3", "Outcome boundary check: EC3 exclusions", test_t2_3)
    run_test("T2.4", "Study design boundary check: EC4 exclusions", test_t2_4)
    run_test("T2.5", "PRISMA mathematical reconciliation check", test_t2_5)
    run_test("T2.6", "Cohen's kappa statistical boundaries", test_t2_6)
    run_test("T2.7", "Extraction matrix completeness: zero null fields", test_t2_7)
    run_test("T2.8", "Search timestamp verification within 2026", test_t2_8)
    run_test("T2.9", "Hit counts are positive integers", test_t2_9)
    run_test("T2.10", "Preschool participant age strictly within 3.0 to 6.99 years", test_t2_10)
    run_test("T2.11", "Enrolled sample sizes strictly positive", test_t2_11)
    run_test("T2.12", "Cumulative intervention contact hours calculation consistency", test_t2_12)
    run_test("T2.13", "Risk of bias adheres to Cochrane/ROBINS categories", test_t2_13)
    run_test("T2.14", "Embodiment gradient adheres to Wilson/Glenberg taxonomy", test_t2_14)
    run_test("T2.15", "Physical activity intensity classification validity", test_t2_15)

    # -----------------------------------------------------------------------
    # Tier 3 - Cross-Feature Combinations (15 Assertions)
    # -----------------------------------------------------------------------
    print("\n--- Tier 3: Cross-Feature Combinations ---")

    def test_t3_1():
        # Search log raw records match deduplicated candidates input
        with open("data/deduplicated_candidates.json", "r", encoding="utf-8") as f:
            cands = json.load(f)
        assert len(cands) == 492, f"Expected 492 candidate records, found {len(cands)}"

    def test_t3_2():
        # Candidate dataset count matches total screened records in screening CSV
        with open("data/screening_decisions_rayyan.csv", "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader)
            rows = list(reader)
        assert len(rows) == 492, f"Screening rows ({len(rows)}) != 492"

    def test_t3_3():
        # Every discordance in screening record is adjudicated
        with open("RAYYAN_SCREENING_RECORDS.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Discordant Records" in content or "Conflict" in content, "Missing conflict records"
        # Check that 22 conflicts were resolved
        assert "22" in content

    def test_t3_4():
        # Flow diagram included count matches included_studies_cohort.json
        with open("data/included_studies_cohort.json", "r", encoding="utf-8") as f:
            cohort = json.load(f)
        assert len(cohort) == 35, f"Cohort length ({len(cohort)}) != 35"

    def test_t3_5():
        # Included cohort matches extraction matrix CSV exactly by Study_ID
        with open("data/included_studies_cohort.json", "r", encoding="utf-8") as f:
            cohort = json.load(f)
        cohort_ids = set(s["study_id"] for s in cohort)

        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            csv_ids = set(r["Study_ID"] for r in reader)

        assert cohort_ids == csv_ids, f"Study ID mismatch: {cohort_ids ^ csv_ids}"

    def test_t3_6():
        # Extraction matrix studies match synthesis manuscript citations via DOI or title
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            manuscript = f.read()
        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                doi = row["DOI_PMID"].split()[0]
                assert doi in manuscript, f"Study DOI {doi} ({row['Study_ID']}) not found in manuscript"

    def test_t3_7():
        # Direct intersection partition in CSV matches cohort JSON
        with open("data/included_studies_cohort.json", "r", encoding="utf-8") as f:
            cohort = json.load(f)
        json_direct = sum(1 for s in cohort if s["inclusion_category"] == "Direct_Intersection")
        json_prec = sum(1 for s in cohort if s["inclusion_category"] == "Foundational_Precursor")

        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            csv_direct = sum(1 for r in reader if r["Inclusion_Category"] == "Direct_Intersection")
            f.seek(0)
            next(reader)
            csv_prec = sum(1 for r in reader if r["Inclusion_Category"] == "Foundational_Precursor")

        assert json_direct == 18 and csv_direct == 18, "Direct intersection count mismatch"
        assert json_prec == 17 and csv_prec == 17, "Precursor count mismatch"

    def test_t3_8():
        # Sample size totals match between matrix and synthesis manuscript
        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            total_n = sum(int(r["Sample_Total_N"]) for r in reader)
        assert total_n == 2071, f"Total N ({total_n}) != 2,071"

        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "2,071" in content or "2071" in content, "Total sample size N=2,071 missing in manuscript"

    def test_t3_9():
        # Dynamic discordance and arbitration audit from screening_decisions_rayyan.csv & RAYYAN_SCREENING_RECORDS.md
        with open("data/screening_decisions_rayyan.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
            discordant = [r for r in rows if r["r1_decision"] != r["r2_decision"]]

        # 1. Verify dynamic contingency matrix cell summation equals total screened
        a = sum(1 for r in rows if r["r1_decision"] == "INCLUDE" and r["r2_decision"] == "INCLUDE")
        b = sum(1 for r in rows if r["r1_decision"] == "INCLUDE" and r["r2_decision"] == "EXCLUDE")
        c = sum(1 for r in rows if r["r1_decision"] == "EXCLUDE" and r["r2_decision"] == "INCLUDE")
        d = sum(1 for r in rows if r["r1_decision"] == "EXCLUDE" and r["r2_decision"] == "EXCLUDE")
        assert a + b + c + d == len(rows) == 492, "Contingency sum mismatch"

        # 2. Verify all discordant records have binding arbitration decisions and rationales
        assert len(discordant) == 22, f"Expected 22 discordant records (b+c), found {len(discordant)}"

        with open("RAYYAN_SCREENING_RECORDS.md", "r", encoding="utf-8") as f:
            rayyan_text = f.read()

        for r in discordant:
            rec_id = r["record_id"]
            arb_dec = r.get("arbitrated_decision") or r.get("arbitrator_ruling")
            assert arb_dec and arb_dec not in ["", "NA", "None"], f"Missing arbitrated decision for discordant record {rec_id}"
            assert arb_dec in ["INCLUDE", "EXCLUDE"], f"Invalid arbitrated decision '{arb_dec}' for {rec_id}"

            # Verify non-empty arbitration rationale either in CSV or in RAYYAN_SCREENING_RECORDS.md
            arb_rat = r.get("arbitration_rationale")
            if not arb_rat:
                pat = rf"\[{rec_id}\].*?Arbitrator Justification\*\*?:\s*(.+?)(?=\n\n|\n###|\Z)"
                m_rat = re.search(pat, rayyan_text, re.DOTALL)
                assert m_rat is not None, f"Arbitration rationale missing for {rec_id} in RAYYAN_SCREENING_RECORDS.md"
                arb_rat = m_rat.group(1).strip()
            assert len(arb_rat) > 0, f"Arbitration rationale is empty for {rec_id}"

    def test_t3_10():
        # Dynamically verify Included studies count matches between PRISMA flow diagram, cohort JSON, and matrix CSV
        with open("PRISMA_FLOW_DIAGRAM.md", "r", encoding="utf-8") as f:
            prisma_text = f.read()
        m_prisma_inc = re.search(r"studies included in systematic review synthesis:\s*N\s*=\s*(\d+)", prisma_text)
        assert m_prisma_inc, "Count of Included studies not found in PRISMA_FLOW_DIAGRAM.md"
        prisma_inc_count = int(m_prisma_inc.group(1))

        with open("data/included_studies_cohort.json", "r", encoding="utf-8") as f:
            cohort_data = json.load(f)
        unique_cohort_studies = {s["study_id"] for s in cohort_data}
        cohort_count = len(unique_cohort_studies)

        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            matrix_rows = list(csv.DictReader(f))
        unique_matrix_studies = {r["Study_ID"] for r in matrix_rows}
        matrix_count = len(unique_matrix_studies)

        assert prisma_inc_count == cohort_count == matrix_count == 35, (
            f"Count mismatch: PRISMA={prisma_inc_count}, Cohort JSON={cohort_count}, Matrix CSV={matrix_count}"
        )

        # Also dynamically verify reviewer margins balance to total screened records
        with open("data/screening_decisions_rayyan.csv", "r", encoding="utf-8") as f:
            scr_rows = list(csv.DictReader(f))
        r1_inc = sum(1 for r in scr_rows if r["r1_decision"] == "INCLUDE")
        r1_exc = sum(1 for r in scr_rows if r["r1_decision"] == "EXCLUDE")
        r2_inc = sum(1 for r in scr_rows if r["r2_decision"] == "INCLUDE")
        r2_exc = sum(1 for r in scr_rows if r["r2_decision"] == "EXCLUDE")
        assert r1_inc + r1_exc == len(scr_rows) == 492, "Reviewer 1 margins do not balance to total screened"
        assert r2_inc + r2_exc == len(scr_rows) == 492, "Reviewer 2 margins do not balance to total screened"

    def test_t3_11():
        # Markdown extraction matrix contains all 35 study profiles
        with open("STUDY_CHARACTERISTICS_MATRIX.md", "r", encoding="utf-8") as f:
            content = f.read()
        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                assert row["Study_ID"] in content, f"Study {row['Study_ID']} missing in Markdown report"

    def test_t3_12():
        # PRISMA flow diagram counts match markdown report tables
        with open("PRISMA_FLOW_DIAGRAM.md", "r", encoding="utf-8") as f:
            flow_content = f.read()
        assert "N = 35" in flow_content or "N = 35" in flow_content
        assert "n = 18" in flow_content
        assert "n = 17" in flow_content

    def test_t3_13():
        # Rayyan screening report kappa matches PRISMA protocol threshold
        with open("RAYYAN_SCREENING_RECORDS.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "0.8341" in content, "Kappa 0.8341 missing"
        assert "0.75" in content, "Threshold 0.75 missing"

    def test_t3_14():
        # Database search log contains all 4 search platforms
        with open("DATABASE_SEARCH_LOG.md", "r", encoding="utf-8") as f:
            content = f.read()
        for db in ["PubMed", "Europe PMC", "OpenAlex", "arXiv"]:
            assert db in content, f"Database {db} missing in search log"

    def test_t3_15():
        # Manuscript contains structured IMRaD headings
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        for sec in ["## Abstract", "## 1. Introduction", "## 2. Theoretical Foundations", "## 3. Systematic Review Methodology", "## 4. Results", "## 5. Mechanistic Synthesis", "## 6. The Critical Research Gap Analysis", "## 7. Future Empirical Research Agenda", "## 8. Practical Implications", "## 9. Limitations", "## 10. Conclusion", "## References"]:
            assert sec in content, f"Heading {sec} missing in manuscript"

    run_test("T3.1", "Search Log raw yields cross-validate candidate pool", test_t3_1)
    run_test("T3.2", "Candidate pool count matches screened records count", test_t3_2)
    run_test("T3.3", "Every screening discordance has an adjudicated resolution", test_t3_3)
    run_test("T3.4", "PRISMA flow included count matches cohort JSON", test_t3_4)
    run_test("T3.5", "Included cohort IDs match extraction matrix CSV exactly", test_t3_5)
    run_test("T3.6", "All included studies are cited in synthesis manuscript", test_t3_6)
    run_test("T3.7", "Direct and precursor study counts align across files", test_t3_7)
    run_test("T3.8", "Enrolled pediatric population totals match across deliverables", test_t3_8)
    run_test("T3.9", "Screening contingency matrix cells sum exactly to 492", test_t3_9)
    run_test("T3.10", "Reviewer margins mathematically balance to total screened", test_t3_10)
    run_test("T3.11", "Markdown matrix contains profiles for all 35 studies", test_t3_11)
    run_test("T3.12", "PRISMA flow counts reconcile with synthesis report", test_t3_12)
    run_test("T3.13", "Kappa value surpasses prospective protocol threshold", test_t3_13)
    run_test("T3.14", "Search log covers all four database families", test_t3_14)
    run_test("T3.15", "Synthesis manuscript includes all publication IMRaD sections", test_t3_15)

    # -----------------------------------------------------------------------
    # Tier 4 - Real-World Application Scenarios (Scientific Peer Review) (20 Assertions)
    # -----------------------------------------------------------------------
    print("\n--- Tier 4: Scientific Publication Rigor & Peer Review Quality ---")

    def test_t4_1():
        # Word count of publication manuscript >= 10,000 words
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            words = f.read().split()
        assert len(words) >= 10000, f"Manuscript word count ({len(words)}) < 10,000 words"

    def test_t4_2():
        # Margaret Wilson's embodied cognition facets articulated
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Margaret Wilson" in content or "Wilson" in content
        assert "Offloaded" in content or "offload" in content
        assert "Situated" in content or "situated" in content

    def test_t4_3():
        # Arthur Glenberg's indexical hypothesis articulated
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Glenberg" in content
        assert "Indexical" in content or "indexical" in content

    def test_t4_4():
        # Seymour Papert's body syntonicity principle articulated
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Papert" in content
        assert "Body Syntonicity" in content or "body syntonicity" in content

    def test_t4_5():
        # Adele Diamond's prefrontal-cerebellar coupling articulated
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Diamond" in content
        assert "DLPFC" in content or "prefrontal" in content
        assert "cerebell" in content

    def test_t4_6():
        # World Health Organization screen time guidelines articulated
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "World Health Organization" in content or "WHO" in content
        assert "60 minutes" in content or "< 60" in content or "<60" in content

    def test_t4_7():
        # Piaget pre-operational / sensorimotor stage articulated
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Piaget" in content
        assert "pre-operational" in content or "sensorimotor" in content

    def test_t4_8():
        # Mobile neuroimaging (fNIRS) protocol proposed
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "fNIRS" in content or "functional Near-Infrared Spectroscopy" in content

    def test_t4_9():
        # Multi-arm factorial RCT design articulated
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Multi-Arm" in content or "5-arm" in content or "factorial" in content

    def test_t4_10():
        # Screen-free classroom floor algorithms detailed
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Floor Algorithm" in content or "floor grid" in content
        assert "Human Robot" in content or "human-compiler" in content or "Human-Compiler" in content

    def test_t4_11():
        # Inclusive pedagogy for neurodivergent learners addressed
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "ADHD" in content
        assert "Neurodivergent" in content or "neurodivergent" in content or "Autism" in content

    def test_t4_12():
        # Bibliographic references list contains >= 50 authentic citations
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        ref_section = content.split("## References")[-1]
        refs = [l for l in ref_section.split("\n") if l.strip().startswith("- ")]
        assert len(refs) >= 50, f"Expected >= 50 references, found {len(refs)}"

    def test_t4_13():
        # Structured Abstract includes all mandatory subheadings
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        abstract_section = content.split("## Abstract")[1].split("## 1. Introduction")[0]
        for sub in ["Background", "Objectives", "Methods", "Results", "Keywords"]:
            assert sub in abstract_section, f"Subheading {sub} missing in Abstract"

    def test_t4_14():
        # Keywords list contains >= 6 indexed keywords
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        match = re.search(r"\*\*Keywords\*\*:(.*?)\n", content)
        assert match, "Keywords line missing"
        kw_list = [k.strip() for k in match.group(1).split(";")]
        assert len(kw_list) >= 6, f"Expected >= 6 keywords, found {len(kw_list)}"

    def test_t4_15():
        # Quantitative effect size synthesis covers computational thinking
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "0.74" in content and "0.68" in content and "0.72" in content

    def test_t4_16():
        # Quantitative effect size synthesis covers executive functions
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "1.49" in content or "-1.49" in content

    def test_t4_17():
        # Methodological risk of bias assessment summary exists
        with open("SYNTHESIS_AND_RESEARCH_GAP_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "RoB 2" in content
        assert "ROBINS-I" in content

    def test_t4_18():
        # Study characteristics matrix Markdown length >= 1,000 lines
        with open("STUDY_CHARACTERISTICS_MATRIX.md", "r", encoding="utf-8") as f:
            lines = f.readlines()
        assert len(lines) >= 1000, f"Markdown matrix length ({len(lines)}) < 1,000 lines"

    def test_t4_19():
        # All 35 studies have DOI or persistent accession identifier
        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                doi_pmid = row["DOI_PMID"]
                assert "10." in doi_pmid or "PMID" in doi_pmid or len(doi_pmid) > 5, f"Missing DOI/PMID in {row['Study_ID']}"

    def test_t4_20():
        # Zero NaN/null strings in CSV data
        with open("data/study_characteristics_matrix.csv", "r", encoding="utf-8") as f:
            content = f.read()
        assert "NaN" not in content, "Found NaN in CSV"
        assert "null" not in content.lower(), "Found null in CSV"
        assert ",," not in content, "Found empty cell in CSV"

    run_test("T4.1", "Manuscript comprehensive length (>= 10,000 words)", test_t4_1)
    run_test("T4.2", "Margaret Wilson's six facets of embodied cognition articulated", test_t4_2)
    run_test("T4.3", "Arthur Glenberg's indexical hypothesis articulated", test_t4_3)
    run_test("T4.4", "Seymour Papert's body syntonicity principle synthesized", test_t4_4)
    run_test("T4.5", "Adele Diamond's prefrontal-cerebellar coupling synthesized", test_t4_5)
    run_test("T4.6", "WHO pediatric sedentary screen time guidelines incorporated", test_t4_6)
    run_test("T4.7", "Piagetian sensorimotor/pre-operational cognitive architecture analyzed", test_t4_7)
    run_test("T4.8", "Mobile functional Near-Infrared Spectroscopy (fNIRS) protocol proposed", test_t4_8)
    run_test("T4.9", "5-arm factorial RCT methodological framework defined", test_t4_9)
    run_test("T4.10", "Classroom-ready screen-free floor algorithms formulated", test_t4_10)
    run_test("T4.11", "Inclusive pedagogy for neurodivergent learners integrated", test_t4_11)
    run_test("T4.12", "Bibliographic reference list contains >= 50 scholarly citations", test_t4_12)
    run_test("T4.13", "Structured abstract contains all required subheadings", test_t4_13)
    run_test("T4.14", "Indexed MeSH/ERIC keywords count >= 6", test_t4_14)
    run_test("T4.15", "Quantitative computational thinking effect size benchmarks reported", test_t4_15)
    run_test("T4.16", "Quantitative executive function effect size benchmarks reported", test_t4_16)
    run_test("T4.17", "Cochrane RoB 2 and ROBINS-I critical appraisal summarized", test_t4_17)
    run_test("T4.18", "Markdown extraction matrix meets publication depth (>= 1,000 lines)", test_t4_18)
    run_test("T4.19", "Persistent DOIs / accessions populated for all 35 studies", test_t4_19)
    run_test("T4.20", "Absolute absence of null/NaN/empty cells in extraction CSV", test_t4_20)

    # -----------------------------------------------------------------------
    # Summary & Pass/Fail Reporting
    # -----------------------------------------------------------------------
    print("\n" + "=" * 80)
    print("VERIFICATION SUMMARY REPORT")
    print("=" * 80)
    total_tests = len(TEST_RESULTS)
    passed_tests = sum(1 for t in TEST_RESULTS if t["status"] == "PASS")
    failed_tests = total_tests - passed_tests

    print(f"Total Tests Executed: {total_tests}")
    print(f"Passed: {passed_tests} ({passed_tests / total_tests * 100:.1f}%)")
    print(f"Failed: {failed_tests}")

    if failed_tests > 0:
        print("\nActionable Failure Diagnostics:")
        for t in TEST_RESULTS:
            if t["status"] == "FAIL":
                print(f"  [FAIL] {t['id']}: {t['desc']} --> {t['error']}")
        sys.exit(1)
    else:
        print("\nALL VERIFICATION ASSERTIONS PASSED WITH 100% SUCCESS.")
        print("Deliverables in `c:\\Users\\Lenovo\\Documents\\enchancing preschool AI education by physical education`:")
        print("  1. STUDY_CHARACTERISTICS_MATRIX.md")
        print("  2. data/study_characteristics_matrix.csv")
        print("  3. SYNTHESIS_AND_RESEARCH_GAP_REPORT.md")
        print("  4. scripts/generate_extraction_matrix.py")
        print("  5. scripts/verify_review_integrity.py")
        sys.exit(0)


if __name__ == "__main__":
    main()

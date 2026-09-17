"""Synthetic data generator for PatientFindingAgent.

Generates realistic de-identified/synthetic datasets mimicking rare disease
patient journeys, HCP profiles, CRM interactions, and territory assignments.
Zero external dependencies (uses standard library csv & random).
"""

import csv
import os
from pathlib import Path
import random
from datetime import datetime, timedelta

random.seed(42)

OUTPUT_DIR = Path(__file__).resolve().parent / "synthetic"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

NUM_HCPS = 25000
NUM_PATIENTS = 15000
NUM_TERRITORIES = 40

SPECIALTIES = [
    ("Cardiology", "Heart Failure & Transplantation", 0.35),
    ("Cardiology", "General Cardiology", 0.30),
    ("Neurology", "Neuromuscular Medicine", 0.15),
    ("Internal Medicine", "General Practice", 0.10),
    ("Hematology", "Amyloidosis / Myeloma", 0.05),
    ("Medical Genetics", "Clinical Genetics", 0.05),
]

REGIONS = ["Northeast", "Southeast", "Midwest", "Southwest", "West"]

INSTITUTIONS = [
    "Metro Health Medical Center",
    "University Cardiovascular Institute",
    "Memorial Regional Hospital",
    "St. Jude Heart & Vascular Center",
    "City General Clinic",
    "Northwestern Heart Specialists",
    "Valley Community Health",
    "Regional Amyloidosis Center of Excellence",
]

DIAGNOSTIC_CODES = [
    ("I42.0", "Dilated cardiomyopathy", "DIAGNOSIS"),
    ("I50.9", "Heart failure, unspecified", "DIAGNOSIS"),
    ("I43", "Cardiomyopathy in diseases classified elsewhere", "DIAGNOSIS"),
    ("G62.9", "Polyneuropathy, unspecified", "DIAGNOSIS"),
    ("G56.0", "Carpal tunnel syndrome", "DIAGNOSIS"),
    ("M72.0", "Palmar fascial fibromatosis [Dupuytren]", "DIAGNOSIS"),
    ("I35.0", "Nonrheumatic aortic (valve) stenosis", "DIAGNOSIS"),
    ("R53.83", "Other fatigue", "DIAGNOSIS"),
]

PROCEDURE_CODES = [
    ("93306", "Echocardiography, transthoracic", "PROCEDURE"),
    ("78803", "Radiopharmaceutical localization (PYP Scan)", "PROCEDURE"),
    ("64721", "Neuroplasty, median nerve (Carpal Tunnel Release)", "PROCEDURE"),
    ("93458", "Left heart catheterization", "PROCEDURE"),
]

THERAPY_CODES = [
    ("Rx-ACEI", "Lisinopril / ACE Inhibitor", "PRESCRIPTION"),
    ("Rx-BB", "Metoprolol / Beta Blocker", "PRESCRIPTION"),
    ("Rx-LOOP", "Furosemide / Loop Diuretic", "PRESCRIPTION"),
    ("Rx-ONLABEL-PROXY", "Tafamidis Proxy / Target Therapy", "PRESCRIPTION"),
]


def generate_territories(num_territories=NUM_TERRITORIES):
    territories = []
    for i in range(1, num_territories + 1):
        region = REGIONS[(i - 1) % len(REGIONS)]
        territories.append({
            "territory_id": f"TERR-{region[:2].upper()}-{i:02d}",
            "territory_name": f"{region} Territory {i}",
            "region": region,
            "assigned_rep_id": f"REP-{100 + i}",
            "assigned_rep_name": f"Rep {chr(65 + (i % 26))} {i}",
        })
    return territories


def generate_hcps(num_hcps=NUM_HCPS, territories=None):
    territory_ids = [t["territory_id"] for t in territories] if territories else ["TERR-NE-01"]
    
    first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda", "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica", "Thomas", "Sarah", "Charles", "Karen"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Vance", "Chen", "Patel", "Kim"]
    states = ["MA", "NY", "NJ", "PA", "OH", "IL", "TX", "FL", "CA", "NC", "GA", "MI", "WA", "AZ", "CO"]
    
    spec_weights = [s[2] for s in SPECIALTIES]
    
    hcps = []
    for i in range(1, num_hcps + 1):
        spec_choice = random.choices(SPECIALTIES, weights=spec_weights)[0]
        hcp_id = f"HCP-{i:05d}"
        first = random.choice(first_names)
        last = random.choice(last_names)
        state = random.choice(states)
        zip3 = f"{random.randint(10, 999):03d}"
        
        has_high_candidate_potential = (random.random() < 0.045)
        
        hcps.append({
            "hcp_id": hcp_id,
            "full_name": f"Dr. {first} {last}, MD",
            "specialty": spec_choice[0],
            "sub_specialty": spec_choice[1],
            "affiliated_institution": random.choice(INSTITUTIONS),
            "territory_id": random.choice(territory_ids),
            "historical_rx_decile": random.randint(1, 10),
            "address_state": state,
            "address_zip3": zip3,
            "is_active_target": "True",
            "_latent_high_candidate_potential": has_high_candidate_potential,
        })
    return hcps


def generate_patients_and_events(hcps, num_patients=NUM_PATIENTS):
    patient_profiles = []
    patient_events = []
    
    hcp_high_pool = [h for h in hcps if h["_latent_high_candidate_potential"]]
    hcp_normal_pool = [h for h in hcps if not h["_latent_high_candidate_potential"]]
    
    event_counter = 1
    base_date = datetime(2023, 1, 1)
    
    for pt_idx in range(1, num_patients + 1):
        pt_id = f"SYN-PT-{pt_idx:06d}"
        is_candidate = (random.random() < 0.12)
        is_on_therapy = is_candidate and (random.random() < 0.40)
        
        age_bracket = random.choice(["45-54", "55-64", "65-74", "75-84"])
        gender = random.choice(["M", "M", "F"])
        state = random.choice(["MA", "NY", "PA", "IL", "TX", "FL", "CA"])
        
        patient_profiles.append({
            "patient_synthetic_id": pt_id,
            "age_bracket": age_bracket,
            "gender_proxy": gender,
            "state_proxy": state,
            "is_on_therapy_proxy": str(is_on_therapy),
            "first_symptom_date": (base_date + timedelta(days=random.randint(0, 180))).strftime("%Y-%m-%d"),
        })
        
        if is_candidate:
            primary_hcp = random.choice(hcp_high_pool)["hcp_id"] if (random.random() < 0.70 and hcp_high_pool) else random.choice(hcp_normal_pool)["hcp_id"]
        else:
            primary_hcp = random.choice(hcp_normal_pool)["hcp_id"]
            
        num_events = random.randint(4, 12) if is_candidate else random.randint(2, 6)
        current_date = base_date + timedelta(days=random.randint(0, 100))
        
        for step in range(num_events):
            current_date += timedelta(days=random.randint(15, 90))
            days_from_idx = (current_date - base_date).days
            
            if is_candidate:
                if step == 0:
                    code_info = ("G56.0", "Carpal tunnel syndrome", "DIAGNOSIS")
                elif step == 1:
                    code_info = ("I50.9", "Heart failure, unspecified", "DIAGNOSIS")
                elif step == 2:
                    code_info = ("G62.9", "Polyneuropathy, unspecified", "DIAGNOSIS")
                elif step == 3:
                    code_info = ("78803", "Radiopharmaceutical localization (PYP Scan)", "PROCEDURE")
                elif step == 4 and is_on_therapy:
                    code_info = ("Rx-ONLABEL-PROXY", "Target Therapy Proxy", "PRESCRIPTION")
                else:
                    code_info = random.choice(DIAGNOSTIC_CODES + PROCEDURE_CODES)
            else:
                code_info = random.choice(DIAGNOSTIC_CODES + PROCEDURE_CODES + THERAPY_CODES[:3])
                
            patient_events.append({
                "event_id": f"EVT-{event_counter:07d}",
                "patient_synthetic_id": pt_id,
                "hcp_id": primary_hcp,
                "event_type": code_info[2],
                "code_system": "ICD10" if code_info[2] == "DIAGNOSIS" else ("CPT" if code_info[2] == "PROCEDURE" else "NDC"),
                "code_value": code_info[0],
                "code_description": code_info[1],
                "event_date": current_date.strftime("%Y-%m-%d"),
                "days_from_index": days_from_idx,
            })
            event_counter += 1
            
    return patient_profiles, patient_events


def generate_crm_activity(hcps, territories):
    crm_activities = []
    activity_counter = 1
    base_date = datetime(2026, 1, 1)
    
    for hcp in hcps:
        num_touches = random.randint(0, 4)
        for _ in range(num_touches):
            act_date = base_date + timedelta(days=random.randint(0, 240))
            crm_activities.append({
                "activity_id": f"ACT-{activity_counter:06d}",
                "hcp_id": hcp["hcp_id"],
                "rep_id": f"REP-{random.randint(101, 140)}",
                "territory_id": hcp["territory_id"],
                "interaction_type": random.choice(["IN_PERSON_DETAIL", "VIRTUAL_CALL", "EMAIL_BLAST", "LUNCH_AND_LEARN"]),
                "detail_topic": random.choice(["Disease Awareness", "Diagnostic Testing", "Dosing & Admin", "General Followup"]),
                "interaction_date": act_date.strftime("%Y-%m-%d"),
                "rep_sentiment": random.choice(["POSITIVE", "NEUTRAL", "UNRECEPTIVE"]),
            })
            activity_counter += 1
            
    return crm_activities


def write_csv(filepath, rows, fieldnames=None):
    if not rows:
        return
    if not fieldnames:
        fieldnames = list(rows[0].keys())
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    print("=" * 70)
    print("Generating Synthetic Rare Disease Commercial Dataset (Zero-Dep CSV)...")
    print("=" * 70)
    
    territories = generate_territories()
    territories_path = OUTPUT_DIR / "territories.csv"
    write_csv(territories_path, territories)
    print(f"✅ Generated {len(territories)} territories -> {territories_path}")
    
    hcps = generate_hcps(num_hcps=NUM_HCPS, territories=territories)
    # Strip latent internal flags for public HCP profile CSV
    hcps_clean = [{k: v for k, v in h.items() if k != "_latent_high_candidate_potential"} for h in hcps]
    hcps_path = OUTPUT_DIR / "hcp_profiles.csv"
    write_csv(hcps_path, hcps_clean)
    print(f"✅ Generated {len(hcps_clean)} HCP profiles -> {hcps_path}")
    
    pt_profiles, pt_events = generate_patients_and_events(hcps, num_patients=NUM_PATIENTS)
    pt_profiles_path = OUTPUT_DIR / "patient_profiles.csv"
    write_csv(pt_profiles_path, pt_profiles)
    print(f"✅ Generated {len(pt_profiles)} patient profiles -> {pt_profiles_path}")
    
    pt_events_path = OUTPUT_DIR / "patient_events.csv"
    write_csv(pt_events_path, pt_events)
    print(f"✅ Generated {len(pt_events)} longitudinal events -> {pt_events_path}")
    
    crm_activities = generate_crm_activity(hcps, territories)
    crm_path = OUTPUT_DIR / "crm_activity.csv"
    write_csv(crm_path, crm_activities)
    print(f"✅ Generated {len(crm_activities)} CRM activity records -> {crm_path}")
    
    print("\n🎉 Synthetic data generation complete!")


if __name__ == "__main__":
    main()

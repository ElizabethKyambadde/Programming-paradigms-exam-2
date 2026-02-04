

from functools import reduce

# Simulate patient health data
patients = [
    {"patient_id": 101, "heart_rate": 72, "blood_pressure": "120/80", "oxygen_level": 98},
    {"patient_id": 102, "heart_rate": 45, "blood_pressure": "110/75", "oxygen_level": 88},
    {"patient_id": 103, "heart_rate": 110, "blood_pressure": "140/90", "oxygen_level": 92},
    {"patient_id": 104, "heart_rate": 85, "blood_pressure": "130/85", "oxygen_level": 95}
]

print("=" * 70)
print("SMART HEALTHCARE SYSTEM - PATIENT VITAL SIGNS MONITORING")
print("=" * 70)
print("\nPatient Data:")
for patient in patients:
    print(f"  Patient {patient['patient_id']}: HR={patient['heart_rate']} bpm, "
          f"BP={patient['blood_pressure']}, O2={patient['oxygen_level']}%")

# Define normal ranges for vital signs
NORMAL_HEART_RATE_MIN = 50
NORMAL_HEART_RATE_MAX = 100
NORMAL_OXYGEN_LEVEL = 90

print("\n" + "-" * 70)
print("Normal Vital Sign Ranges:")
print("-" * 70)
print(f"  Heart Rate: {NORMAL_HEART_RATE_MIN}-{NORMAL_HEART_RATE_MAX} bpm")
print(f"  Oxygen Level: >= {NORMAL_OXYGEN_LEVEL}%")

# Step 1: Identify patients with abnormal health readings using filter()
print("\n" + "-" * 70)
print("Step 1: Identifying Patients with Abnormal Readings")
print("-" * 70)

def has_abnormal_readings(patient):
    """Check if patient has abnormal vital signs"""
    abnormal_heart_rate = patient['heart_rate'] < NORMAL_HEART_RATE_MIN or patient['heart_rate'] > NORMAL_HEART_RATE_MAX
    abnormal_oxygen = patient['oxygen_level'] < NORMAL_OXYGEN_LEVEL
    return abnormal_heart_rate or abnormal_oxygen

# Filter critical patients
critical_patients_full = list(filter(has_abnormal_readings, patients))

print("\nCritical Patients Detected:")
for patient in critical_patients_full:
    issues = []
    if patient['heart_rate'] < NORMAL_HEART_RATE_MIN:
        issues.append(f"Low heart rate ({patient['heart_rate']} bpm)")
    elif patient['heart_rate'] > NORMAL_HEART_RATE_MAX:
        issues.append(f"High heart rate ({patient['heart_rate']} bpm)")
    
    if patient['oxygen_level'] < NORMAL_OXYGEN_LEVEL:
        issues.append(f"Low oxygen ({patient['oxygen_level']}%)")
    
    print(f"  Patient {patient['patient_id']}: {', '.join(issues)}")

# Extract critical patient IDs using map()
critical_patient_ids = list(map(lambda x: x['patient_id'], critical_patients_full))

# Step 2: Calculate average heart rate using reduce()
print("\n" + "-" * 70)
print("Step 2: Computing Average Heart Rate")
print("-" * 70)

# Calculate total heart rate using reduce()
total_heart_rate = reduce(
    lambda acc, patient: acc + patient['heart_rate'],
    patients,
    0
)

average_heart_rate = total_heart_rate / len(patients)

print(f"Total Heart Rate Sum: {total_heart_rate} bpm")
print(f"Number of Patients: {len(patients)}")
print(f"Average Heart Rate: {int(average_heart_rate)} bpm")

# Step 3: Additional insights using functional programming
print("\n" + "-" * 70)
print("Step 3: Additional Health Insights")
print("-" * 70)

# Count patients by oxygen level status using map and filter
normal_oxygen_patients = list(filter(lambda x: x['oxygen_level'] >= NORMAL_OXYGEN_LEVEL, patients))
low_oxygen_patients = list(filter(lambda x: x['oxygen_level'] < NORMAL_OXYGEN_LEVEL, patients))

print(f"Patients with normal oxygen levels: {len(normal_oxygen_patients)}")
print(f"Patients with low oxygen levels: {len(low_oxygen_patients)}")

# Calculate average oxygen level
total_oxygen = reduce(lambda acc, p: acc + p['oxygen_level'], patients, 0)
avg_oxygen = total_oxygen / len(patients)
print(f"Average Oxygen Level: {avg_oxygen:.1f}%")

# Final Output Summary
print("\n" + "=" * 70)
print("FINAL HEALTH MONITORING INSIGHTS")
print("=" * 70)
print(f"• Critical patients: {critical_patient_ids}")
print(f"• Average heart rate: {int(average_heart_rate)} bpm")
print("\nRECOMMENDATION: Critical patients require immediate medical attention!")
print("=" * 70)
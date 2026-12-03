import os
import pandas as pd
import numpy as np

def generate_synthetic_data(num_samples=1500):
    np.random.seed(42)
    
    wards = ['Cardiology', 'Neurology', 'General Surgery', 'Orthopedics', 'ICU']
    admission_types = ['Emergency', 'Elective', 'Urgent']
    
    data = {
        'encounter_id': [f"ENC_{i:05d}" for i in range(1, num_samples + 1)],
        'patient_id': [f"PAT_{np.random.randint(10000, 99999)}" for _ in range(num_samples)],
        'ward': np.random.choice(wards, num_samples, p=[0.25, 0.20, 0.25, 0.15, 0.15]),
        'admission_type': np.random.choice(admission_types, num_samples, p=[0.50, 0.35, 0.15]),
        'length_of_stay_days': np.random.randint(1, 45, num_samples),
        'prior_inpatient_visits': np.random.choice([0, 1, 2, 3, 4, 5], num_samples, p=[0.4, 0.3, 0.15, 0.1, 0.03, 0.02]),
        'daily_medication_count': np.random.poisson(lam=4, size=num_samples),
        'lab_intensity_score': np.random.uniform(1.0, 15.0, num_samples).round(2),
        'readmitted_30_days': np.random.choice([0, 1], num_samples, p=[0.75, 0.25])
    }
    
    df = pd.DataFrame(data)
    
    # Ensure directories exist
    os.makedirs('data/raw', exist_ok=True)
    
    output_path = 'data/raw/hospital_encounters_raw.csv'
    df.to_csv(output_path, index=False)
    print(f"Synthetic dataset generated successfully at {output_path} with {num_samples} records!")

if __name__ == "__main__":
    generate_synthetic_data()

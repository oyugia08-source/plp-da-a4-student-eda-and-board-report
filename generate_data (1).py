import numpy as np
import pandas as pd

# ===== Engagement 1: student performance (seed 55) =====
np.random.seed(55)
n = 1200
counties = ['Nairobi', 'Kiambu', 'Nakuru', 'Kisumu', 'Mombasa', 'Machakos']
school_type = np.random.choice(['Public', 'Private'], n, p=[0.7, 0.3])
gender = np.random.choice(['Female', 'Male'], n)
county = np.random.choice(counties, n)
attendance = np.clip(np.random.normal(85, 8, n), 50, 100).round(1)
study_hours = np.clip(np.random.normal(12, 4, n), 0, None).round(1)
out_idx = np.random.choice(n, 8, replace=False)
study_hours[out_idx] = np.random.uniform(30, 40, 8).round(1)  # a few extreme values

county_eff = dict(zip(counties, [4, 2, 0, -2, 1, -3]))
base = (30 + 0.25 * attendance + 1.2 * np.minimum(study_hours, 25)
        + np.where(school_type == 'Private', 6, 0)
        + np.array([county_eff[c] for c in county]))

def subject(shift):
    return np.clip(base + shift + np.random.normal(0, 7, n), 0, 100).round(1)

student = pd.DataFrame({
    'student_id': range(1, n + 1), 'gender': gender, 'school_type': school_type,
    'county': county, 'attendance_rate': attendance, 'study_hours': study_hours,
    'math_score': subject(-2), 'english_score': subject(1), 'science_score': subject(0)})
student.to_csv('student_performance.csv', index=False)

# ===== Engagement 2: Duka Electronics (seed 2026) =====
np.random.seed(2026)
m = 2400
dates = pd.to_datetime('2026-01-01') + pd.to_timedelta(np.random.randint(0, 181, m), unit='D')
cat = np.random.choice(['Laptops', 'Phones', 'TVs', 'Audio', 'Accessories'], m, p=[.25, .35, .15, .1, .15])
price_map = {'Laptops': 65000, 'Phones': 28000, 'TVs': 45000, 'Audio': 9000, 'Accessories': 2500}
units = np.random.randint(1, 5, m)
duka = pd.DataFrame({
    'date': dates, 'category': cat,
    'region': np.random.choice(['Nairobi', 'Mombasa', 'Kisumu', 'Nakuru', 'Eldoret'], m, p=[.4, .2, .15, .15, .1]),
    'channel': np.random.choice(['Online', 'Store', 'Wholesale'], m, p=[.35, .45, .2]),
    'units': units})
duka['unit_price'] = duka['category'].map(price_map)
duka['revenue'] = duka['units'] * duka['unit_price']
duka.sort_values('date').to_csv('duka_sales.csv', index=False)

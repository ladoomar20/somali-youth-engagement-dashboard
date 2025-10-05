import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/raw/somali_youth_events_2024_2025.csv', parse_dates=['date'])

monthly = df.groupby(pd.Grouper(key='date', freq='M'))['attendees_total'].sum().reset_index()
monthly['month'] = monthly['date'].dt.to_period('M').astype(str)
monthly[['date','attendees_total','month']].to_csv('data/processed/monthly_attendance.csv', index=False)

ptype_sat = df.groupby('program_type')['survey_satisfaction'].mean().reset_index().sort_values('survey_satisfaction', ascending=False)
ptype_sat.to_csv('data/processed/program_type_avg_satisfaction.csv', index=False)

plt.figure(figsize=(8,4.5))
plt.plot(monthly['month'], monthly['attendees_total'], marker='o')
plt.xticks(rotation=45, ha='right')
plt.title('Monthly Attendance (2024–2025)')
plt.xlabel('Month')
plt.ylabel('Total Attendees')
plt.tight_layout()
plt.savefig('images/monthly_attendance.png', dpi=200)
plt.close()

plt.figure(figsize=(8,4.5))
plt.bar(ptype_sat['program_type'], ptype_sat['survey_satisfaction'])
plt.xticks(rotation=30, ha='right')
plt.title('Average Satisfaction by Program Type')
plt.xlabel('Program Type')
plt.ylabel('Avg Satisfaction (1–5)')
plt.tight_layout()
plt.savefig('images/avg_satisfaction_by_program_type.png', dpi=200)
plt.close()

print('Analysis complete. Outputs saved in data/processed and images/.')

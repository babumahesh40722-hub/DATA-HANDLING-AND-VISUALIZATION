
import pandas as pd
import matplotlib.pyplot as plt

# Create dataset
data = {
    'Role': ['Data Analyst', 'ML Engineer', 'Data Engineer',
             'GenAI Engineer', 'BI Developer', 'Data Scientist'],
    'Salary_LPA': [8, 22, 20, 30, 11, 26]
}

# Create DataFrame
df = pd.DataFrame(data)

# Assign colours
colors = ['grey', 'grey', 'grey', 'red', 'grey', 'grey']

# Draw horizontal bar chart
plt.figure(figsize=(9, 5))

plt.barh(df['Role'], df['Salary_LPA'], color=colors)

plt.xlabel('Salary (LPA)')
plt.ylabel('Job Role')
plt.title('Salary by Tech Job Role')

plt.show()

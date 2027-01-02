import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# 1. Load dataset (EV_Charging_Sessions.csv from Set 1)
data = {
    'Session_ID': ['E01', 'E02', 'E03', 'E04', 'E05', 'E06'],
    'Station_City': ['Chennai', 'Bengaluru', 'Chennai', 'Hyderabad', 'Bengaluru', 'Hyderabad'],
    'Charger_Type': ['Fast', 'Slow', 'Fast', 'Slow', 'Fast', 'Fast'],
    'Start_Hour': [8, 14, 19, 22, 18, 7],
    'Energy_kWh': [32.5, 18.2, 40.1, 15.6, 36.8, 28.4],
    'Duration_min': [45, 120, 55, 150, 50, 40],
    'Cost_Rs': [520, 260, 640, 230, 590, 455],
    'Session_Date': ['2025-01-06', '2025-01-06', '2025-02-10', '2025-02-10', '2025-03-14', '2025-03-14']
}
df = pd.DataFrame(data)
# df = pd.read_csv('EV_Charging_Sessions.csv')  # Uncomment if loading from CSV

# Convert Session_Date to datetime and compute custom column Cost_per_kWh
df['Session_Date'] = pd.to_datetime(df['Session_Date'])
df['Cost_per_kWh'] = (df['Cost_Rs'] / df['Energy_kWh']).round(2)

print("Transformed Data:")
print(df)

# 2. Build report with Clustered Column Chart (by City) & Line Chart (by Date) + Charger_Type slicer
fig = make_subplots(
    rows=1, cols=2,
    subplot_titles=('Total Energy (kWh) by Station City', 'Total Energy (kWh) by Session Date')
)

charger_options = ['All', 'Fast', 'Slow']

for opt in charger_options:
    sub = df if opt == 'All' else df[df['Charger_Type'] == opt]
    city_agg = sub.groupby('Station_City', as_index=False)['Energy_kWh'].sum()
    date_agg = sub.groupby('Session_Date', as_index=False)['Energy_kWh'].sum().sort_values('Session_Date')
    visible = (opt == 'All')

    # Clustered Column Chart
    fig.add_trace(
        go.Bar(x=city_agg['Station_City'], y=city_agg['Energy_kWh'], name=f'{opt} - City', visible=visible, marker_color='#2E86C1'),
        row=1, col=1
    )
    # Line Chart
    fig.add_trace(
        go.Scatter(x=date_agg['Session_Date'], y=date_agg['Energy_kWh'], mode='lines+markers', name=f'{opt} - Date', visible=visible, line=dict(color='#E67E22', width=3)),
        row=1, col=2
    )

# Create interactive slicer buttons for Charger_Type
buttons = []
for i, opt in enumerate(charger_options):
    vis = [False] * (len(charger_options) * 2)
    vis[2*i] = True
    vis[2*i + 1] = True
    buttons.append(dict(
        label=opt,
        method='update',
        args=[{'visible': vis}, {'title': f'EV Charging Report — Charger Type: {opt}'}]
    ))

fig.update_layout(
    title='EV Charging Report — Charger Type: All',
    showlegend=False,
    height=450,
    updatemenus=[dict(active=0, buttons=buttons, x=1.0, y=1.18, xanchor='right', direction='down')]
)
fig.update_yaxes(title_text='Energy (kWh)', row=1, col=1)
fig.update_yaxes(title_text='Energy (kWh)', row=1, col=2)
fig.show()

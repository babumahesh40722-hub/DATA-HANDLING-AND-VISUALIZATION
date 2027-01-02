import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# 1. Sample dataset (Air_Quality_Index.csv)
data = {
    'City': ['Delhi', 'Delhi', 'Mumbai', 'Mumbai', 'Kolkata', 'Kolkata'],
    'Station': ['Anand Vihar', 'RK Puram', 'Bandra', 'Colaba', 'Ballygunge', 'Jadavpur'],
    'Month': ['Nov', 'Jul', 'Dec', 'Aug', 'Jan', 'Jun'],
    'PM2_5': [245, 42, 98, 28, 160, 35],
    'PM10': [410, 95, 180, 60, 260, 80],
    'NO2': [68, 30, 45, 22, 55, 25],
    'AQI_Category': ['Severe', 'Satisfactory', 'Poor', 'Good', 'Very Poor', 'Satisfactory'],
    'Lat': [28.6469, 28.5660, 19.0596, 18.9067, 22.5280, 22.4986],
    'Lon': [77.3160, 77.1767, 72.8295, 72.8147, 88.3659, 88.3714]
}
df = pd.DataFrame(data)
# df = pd.read_csv('Air_Quality_Index.csv')  # Uncomment if loading from CSV

# Color map ordered by severity
aqi_colors = {
    'Good': '#2ECC71',
    'Satisfactory': '#F1C40F',
    'Poor': '#E67E22',
    'Very Poor': '#E74C3C',
    'Severe': '#8E44AD'
}

# 2. Symbol Map (City average PM2.5 as size, AQI_Category as color)
fig_map = px.scatter_geo(
    df,
    lat='Lat',
    lon='Lon',
    color='AQI_Category',
    size='PM2_5',
    hover_name='City',
    hover_data={'Station': True, 'Month': True, 'PM2_5': True, 'PM10': True, 'Lat': False, 'Lon': False},
    color_discrete_map=aqi_colors,
    category_orders={'AQI_Category': ['Good', 'Satisfactory', 'Poor', 'Very Poor', 'Severe']},
    size_max=35,
    scope='asia',
    title='Urban Air Quality: Symbol Map (Size = Avg PM2.5, Color = AQI Category)'
)
fig_map.update_geos(
    center=dict(lat=22.5, lon=80.0),
    lataxis_range=[6, 36],
    lonaxis_range=[67, 98],
    showcountries=True,
    landcolor='#F4F6F7'
)
fig_map.show()

# 3. Grouped Bar Chart (PM2.5 and PM10 by City) with interactive Month dropdown filter
months = ['All'] + list(df['Month'].unique())

fig_bar = go.Figure()

for m in months:
    sub = df if m == 'All' else df[df['Month'] == m]
    city_avg = sub.groupby('City', as_index=False)[['PM2_5', 'PM10']].mean()
    visible = (m == 'All')
    fig_bar.add_trace(go.Bar(name='PM2.5', x=city_avg['City'], y=city_avg['PM2_5'], visible=visible, marker_color='#E74C3C'))
    fig_bar.add_trace(go.Bar(name='PM10', x=city_avg['City'], y=city_avg['PM10'], visible=visible, marker_color='#3498DB'))

buttons = []
for i, m in enumerate(months):
    vis = [False] * (len(months) * 2)
    vis[2*i] = True
    vis[2*i + 1] = True
    buttons.append(dict(
        label=m,
        method='update',
        args=[{'visible': vis}, {'title': f'Average PM2.5 and PM10 by City — Month: {m}'}]
    ))

fig_bar.update_layout(
    barmode='group',
    title='Average PM2.5 and PM10 by City — Month: All',
    xaxis_title='City',
    yaxis_title='Concentration (µg/m³)',
    updatemenus=[dict(active=0, buttons=buttons, x=1.0, y=1.15, xanchor='right')]
)
fig_bar.show()

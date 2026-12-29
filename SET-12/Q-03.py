
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Dataset
data = {
    'Track_ID': ['S01', 'S02', 'S03', 'S04', 'S05', 'S06'],
    'Genre': ['Pop', 'Hip-Hop', 'Rock', 'Classical', 'EDM', 'Indie'],
    'Streams_Mn': [320, 410, 150, 25, 280, 90]
}

df = pd.DataFrame(data)

# Sort streams in descending order
df = df.sort_values(by='Streams_Mn', ascending=False)

# Create lollipop chart
plt.figure(figsize=(9, 5))

colors = sns.color_palette('Set2', n_colors=len(df))

for i, (index, row) in enumerate(df.iterrows()):
    plt.hlines(y=row['Track_ID'], xmin=0,
               xmax=row['Streams_Mn'], color=colors[i])
    plt.plot(row['Streams_Mn'], row['Track_ID'],
             'o', color=colors[i], markersize=9,
             label=row['Genre'])

plt.xlabel('Streams (Millions)')
plt.ylabel('Track ID')
plt.title('Music Streaming Tracks - Lollipop Chart')
plt.legend(title='Genre')
plt.grid(axis='x', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

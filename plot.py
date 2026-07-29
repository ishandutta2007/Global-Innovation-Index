import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('GII_2011_2025_long_format.tsv', sep='\t')

# Filter for China (CHN), India (IND), and USA (USA)
df_filtered = df[df['Country'].isin(['CHN', 'IND', 'USA'])].copy()

# Replace missing values (-1 and -1.0) with NaN
df_filtered['Rank'] = df_filtered['Rank'].replace(-1, pd.NA)
df_filtered['Score'] = df_filtered['Score'].replace(-1.0, pd.NA)

# Plotting
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 12))

colors = {'CHN': '#ff4c4c', 'IND': '#4caf50', 'USA': '#2196f3'}

# Plot Score
for country in ['CHN', 'IND', 'USA']:
    country_data = df_filtered[df_filtered['Country'] == country].dropna(subset=['Score'])
    ax1.plot(country_data['Year'], country_data['Score'], marker='o', label=country, color=colors[country])
    
    # Annotate points
    for x, y in zip(country_data['Year'], country_data['Score']):
        ax1.annotate(f'{y}', (x, y), textcoords="offset points", xytext=(0,10), ha='center', fontsize=8)

ax1.set_title('Global Innovation Index Score: China vs India vs USA (2011-2025)')
ax1.set_xlabel('Year')
ax1.set_ylabel('Score')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Plot Rank
for country in ['CHN', 'IND', 'USA']:
    country_data = df_filtered[df_filtered['Country'] == country].dropna(subset=['Rank'])
    ax2.plot(country_data['Year'], country_data['Rank'], marker='o', label=country, color=colors[country])
    
    # Annotate points
    for x, y in zip(country_data['Year'], country_data['Rank']):
        ax2.annotate(f'{y}', (x, y), textcoords="offset points", xytext=(0,-15), ha='center', fontsize=8)

ax2.set_title('Global Innovation Index Rank: China vs India vs USA (2011-2025)')
ax2.set_xlabel('Year')
ax2.set_ylabel('Rank (Lower is better)')
ax2.invert_yaxis() # Lower rank is better
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout(h_pad=3.0)
plt.savefig('assets/us_china_india_gii.png', dpi=300)
plt.show()
print("Plot saved to us_china_india_gii.png")

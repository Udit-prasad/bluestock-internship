import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

cat_inflows = pd.read_csv('data/raw/05_category_inflows.csv')
cat_inflows['month'] = pd.to_datetime(cat_inflows['month'])
cat_inflows['month_str'] = cat_inflows['month'].dt.strftime('%Y-%m')

heatmap_data = cat_inflows.pivot_table(
    index='category',
    columns='month_str',
    values='net_inflow_crore',
    aggfunc='sum'
)

# Test 'coolwarm' colormap
plt.figure(figsize=(18, 6))
sns.heatmap(
    heatmap_data,
    cmap='coolwarm',
    linewidths=0.5,
    annot=False,
    fmt='.0f',
    cbar_kws={'label': 'Net Inflow (Crore INR)'}
)
plt.title('Category-wise Net Inflows Heatmap (Month vs Category) - coolwarm', fontsize=16, fontweight='bold')
plt.xlabel('Month', fontsize=12)
plt.ylabel('Fund Category', fontsize=12)
plt.xticks(rotation=45, ha='right', fontsize=8)
plt.tight_layout()
os.makedirs('reports/charts', exist_ok=True)
plt.savefig('reports/charts/04_category_heatmap_coolwarm.png', dpi=150)
plt.close()

# Test 'RdBu_r' colormap
plt.figure(figsize=(18, 6))
sns.heatmap(
    heatmap_data,
    cmap='RdBu_r',
    linewidths=0.5,
    annot=False,
    fmt='.0f',
    cbar_kws={'label': 'Net Inflow (Crore INR)'}
)
plt.title('Category-wise Net Inflows Heatmap (Month vs Category) - RdBu_r', fontsize=16, fontweight='bold')
plt.xlabel('Month', fontsize=12)
plt.ylabel('Fund Category', fontsize=12)
plt.xticks(rotation=45, ha='right', fontsize=8)
plt.tight_layout()
plt.savefig('reports/charts/04_category_heatmap_rdbu.png', dpi=150)
plt.close()

print("Both charts saved successfully.")

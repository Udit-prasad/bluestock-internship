import json

notebook_path = 'notebooks/03_EDA_Analysis.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

updated = False
for idx, cell in enumerate(notebook['cells']):
    if cell['cell_type'] == 'code':
        source = cell.get('source', [])
        new_source = []
        for line in source:
            if "cmap='YlOrRd'" in line:
                new_line = line.replace("cmap='YlOrRd'", "cmap='coolwarm'")
                new_source.append(new_line)
                updated = True
                print(f"Updated cell {idx}: {line.strip()} -> {new_line.strip()}")
            else:
                new_source.append(line)
        cell['source'] = new_source

if updated:
    with open(notebook_path, 'w', encoding='utf-8') as f:
        json.dump(notebook, f, indent=1)
    print("Notebook updated successfully with 'coolwarm' colormap.")
else:
    print("No matching heatmap configuration found.")

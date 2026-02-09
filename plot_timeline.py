import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
import pandas as pd

# Define the project timeline data
data = [
    {"Task": "Inception & Setup", "Start": 0, "Duration": 15, "Phase": "Phase 1: Setup", "Detail": "Python 3.11 Upgrade"},
    {"Task": "Design & Visuals", "Start": 15, "Duration": 15, "Phase": "Phase 2: Design", "Detail": "Nano Banana Aesthetic"},
    {"Task": "Implementation (Proxy)", "Start": 30, "Duration": 15, "Phase": "Phase 3: Proxy", "Detail": "NeuralProphet Fix"},
    {"Task": "The Pivot (Real TimesFM)", "Start": 45, "Duration": 15, "Phase": "Phase 4: Pivot", "Detail": "API & Checkpoint Hunt"},
    {"Task": "Final Showdown", "Start": 60, "Duration": 10, "Phase": "Phase 5: Finish", "Detail": "3-Way Scoring"},
]

df = pd.DataFrame(data)

fig, ax = plt.subplots(figsize=(12, 6))

# Create horizontal bars for each task
for i, task in df.iterrows():
    ax.barh(task["Task"], task["Duration"], left=task["Start"], color='skyblue', edgecolor='black', height=0.6)
    # Add phase label inside the bar
    ax.text(task["Start"] + task["Duration"]/2, i, task["Phase"], ha='center', va='center', color='black', fontweight='bold')
    # Add detail label slightly above/below or to the right
    ax.text(task["Start"] + task["Duration"], i, f"  {task['Detail']}", ha='left', va='center', fontsize=9, style='italic')

# Customize the plot
ax.set_xlabel('Project Duration (Minutes)')
ax.set_title('Smart Market Pulse: Project Evolution Timeline', fontsize=14, fontweight='bold')
ax.set_xlim(0, 75)
ax.set_xticks(range(0, 80, 5))
ax.grid(axis='x', linestyle='--', alpha=0.7)

# Add key milestone annotations
milestones = [
    (5, "Python 3.11 Env"),
    (40, "Proxy Working"),
    (55, "User: 'Add Real AI'"),
    (65, "Found PyTorch Repo"),
]

for time, label in milestones:
    ax.axvline(x=time, color='red', linestyle=':', alpha=0.6)
    ax.text(time, -0.8, label, rotation=90, verticalalignment='top', fontsize=8, color='red')

plt.tight_layout()
plt.savefig('project_timeline.png')
print("Timeline plot saved to project_timeline.png")

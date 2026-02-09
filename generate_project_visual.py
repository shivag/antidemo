import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
import matplotlib.patches as patches

def draw_project_evolution():
    # Setup the figure for a "Nano/Technical" Aesthetic (Dark Mode)
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(16, 10))
    ax.set_facecolor('#0d1117') # Github Dark Dimmed-ish
    fig.patch.set_facecolor('#0d1117')
    
    # Hide axes
    ax.axis('off')
    
    # Data Structure: Phases
    phases = [
        {
            "Phase": "PHASE 1: SCOPE",
            "User": "Build a basic stock manipulation system.\nFocus on 'Magnificent 7' & DuckDB.",
            "Agent": "• Setup Environment (Python 3.11)\n• Installed Beads & yfinance\n• Created 'stock_history' table",
            "Result": "ingest_data.py\n(8778 rows loaded)"
        },
        {
            "Phase": "PHASE 2: RESEARCH & DESIGN",
            "User": "Research Time Series Models.\nDraw the Math.\nUse Minimal 'Nano' Aesthetic.",
            "Agent": "• Compared Prophet vs TimesFM\n• Documented Math (Additive vs Attention)\n• Created B&W Architecture Schematics",
            "Result": "market_pulse_architecture.png\nmodel_theory.md"
        },
        {
            "Phase": "PHASE 3: IMPLEMENTATION (PROXY)",
            "User": "Start Implementation.\nSummarize Beads tasks.",
            "Agent": "• Implemented Prophet (Baseline)\n• Attempted TimesFM (Dependency Hell)\n• PIVOT: Used 'NeuralProphet' as Proxy",
            "Result": "run_prophet.py\nrun_timesfm.py (Proxy)"
        },
        {
            "Phase": "PHASE 4: THE PIVOT (REAL AI)",
            "User": "Why didn't Real TimesFM work?\nAdd it to the mix.",
            "Agent": "• Fixed API (v1.0 break)\n• HUNTED Missing Checkpoint (Google Repo)\n• Found 'torch_model.ckpt' (800MB)",
            "Result": "run_real_timesfm.py\n(True Foundation Model)"
        },
        {
            "Phase": "PHASE 5: LANDING THE PLANE",
            "User": "Land the plane.\nShow me the comparison.",
            "Agent": "• Implemented Backtesting (Truncated Input)\n• 3-Way Scoring Logic\n• Generated Final Visuals",
            "Result": "Comparison Plot (3-Way)\nNeural Wins (7-0)"
        }
    ]
    
    # Parameters
    y_start = 0.9
    y_gap = 0.18
    col_x = [0.05, 0.35, 0.75] # X positions for User, Agent, Result
    
    # Draw Headers
    headers = ["USER INTENT (Prompt)", "SYSTEM EXECUTION (Agent)", "DELIVERABLE (End State)"]
    for i, h in enumerate(headers):
        ax.text(col_x[i], 0.96, h, fontsize=14, fontweight='bold', color='#58a6ff', ha='left')
        
    # Draw Vertical Separators
    ax.plot([0.33, 0.33], [0.05, 0.94], color='#30363d', linewidth=1, linestyle='--')
    ax.plot([0.73, 0.73], [0.05, 0.94], color='#30363d', linewidth=1, linestyle='--')

    # Loop through phases
    for i, p in enumerate(phases):
        y = y_start - (i * y_gap)
        
        # Phase Label (Left Sidebar or Top of section)
        # Let's put it above the row
        ax.text(0.02, y + 0.06, p["Phase"], fontsize=10, color='#8b949e', fontweight='bold', style='italic')
        
        # Draw Horizontal Line for Phase
        ax.plot([0.02, 0.98], [y + 0.04, y + 0.04], color='#30363d', linewidth=0.5)
        
        # 1. User Prompt (Bubbleish)
        ax.text(col_x[0], y, p["User"], fontsize=11, color='#c9d1d9', va='top', ha='left', family='monospace')
        
        # 2. Agent Action (Technical)
        ax.text(col_x[1], y, p["Agent"], fontsize=11, color='#7ee787', va='top', ha='left', family='monospace')
        
        # 3. Result (Artifact)
        ax.text(col_x[2], y, p["Result"], fontsize=11, color='#d2a8ff', va='top', ha='left', fontweight='bold', family='monospace')
        
        # Connectors (Flow)
        # Visual connector arrow from User -> Agent -> Result
        # (Simple lines or arrows)
        
        # User -> Agent
        # ax.arrow(0.30, y-0.03, 0.04, 0, color='#30363d', head_width=0.01)
        
    # Footer
    ax.text(0.5, 0.02, "SMART MARKET PULSE // PROJECT EVOLUTION", fontsize=10, color='#8b949e', ha='center')

    plt.tight_layout()
    plt.savefig('project_evolution_v2.png', dpi=300, bbox_inches='tight')
    print("Visual saved to project_evolution_v2.png")

if __name__ == "__main__":
    draw_project_evolution()

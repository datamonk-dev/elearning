# Player Performance Dashboard

## Objective:
Build a **Player Performance Dashboard** using Python, Matplotlib, and Pandas that allows you to visualize and compare the performance of football players based on real-world data.

## What You'll Build:
An analytical dashboard using Matplotlib that contains:
1. **Radar Chart**
   - Show key player attributes like pace, shooting, passing, dribbling, defending, and physical.
2. **Bar Chart**
   - Visualize goals scored per season or player comparison.
3. **Heatmap**
   - Show correlation between various performance metrics like short passing, vision, reactions, etc.

## Dataset:
You can download the dataset from:
- [[FIFA 21 Complete Player Dataset on Kaggle](https://www.kaggle.com/datasets/stefanoleone992/fifa-21-complete-player-dataset)]
  - File: `players_21.csv` or equivalent

## Tools You'll Use:
- `matplotlib`
- `pandas`
- `numpy`
- `mpl_toolkits.axisartist` (for radar charts)
- Optional: `seaborn` (for heatmaps)

## Project Folder Structure:

```
player-dashboard/
├── data/
│   └── players_21.csv
├── src/
│   ├── load_data.py       # Load and preprocess the dataset
│   ├── radar_chart.py     # Function to draw radar charts
│   ├── bar_chart.py       # Plot goals/season
│   ├── heatmap.py         # Show correlation heatmap
│   └── main.py           # Orchestrate the dashboard
├── reports/
│   ├── radar_plot.png
│   ├── goals_bar_chart.png
│   └── metrics_heatmap.png
├── README.md
└── requirements.txt
```

#### Submission Guidelines
1. **GitHub Repository**

   Your repository should include:
- Complete source code

- requirements.txt or pyproject.toml

- screenshots of each chart

2. **Screenshot Submission:**
- If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.
<p align="center">
  <img src="assets/banner.svg" alt="Global Innovation Index Banner">
</p>

🚀 # Global-Innovation-Index 🌍

This repository contains comprehensive data, insights, and visualizations related to the **Global Innovation Index (GII)**. Explore how different countries perform in various innovation metrics, with a detailed comparative analysis focusing on the economic and innovative growth of China and India.

📈 ## China and India GII Comparison (2011-2024)

The plot below visualizes the GII Scores and Ranks for China and India over the years, generated from the dataset `GII_2011_2024_long_format.tsv`. The plot also annotates the specific score and rank values at each point.

As shown, both nations have demonstrated steady improvements in their innovation index, characterized by increasing scores and steadily improving (lower) ranks over the past decade.

![China and India GII Score and Rank Comparison](china_india_gii.png)

🛠️ ### How to reproduce the plot
You can regenerate this plot by running the provided Python script:
```bash
python plot.py
```
This requires `pandas` and `matplotlib` to be installed in your Python environment.

# Matplotlib & Seaborn Essentials

A comprehensive practice repository documenting core data visualization concepts, styling, and plot customizations in Python using **Matplotlib** and **Seaborn**. This repository contains a collection of Jupyter Notebooks and Python scripts developed as part of a Data Science curriculum.

---

## 📊 Visualizations Covered

### 1. Line Plots & Basic Styling
* **[Intro to Matplotlib.ipynb](Intro%20to%20Matplotlib.ipynb)**: Introduction to basic line plots. Highlights how to customize markers, line styles (e.g., `ro--`, `g^:`), colors, labels, grid lines, and implement stylized themes like `plt.xkcd()`.
* **[Jacqueruns.py](Jacqueruns.py)** & **[demo_matplot.py](demo_matplot.py)**: Standalone Python scripts plotting cricketer Jacques Kallis's international runs over the years.

### 2. Bar Charts
* **[barplot.ipynb](barplot.ipynb)**: Implementation of:
  * Simple vertical bar charts (`plt.bar`).
  * Grouped/multi-series bar charts comparing multiple players' runs side-by-side by adjusting coordinates (`x - width`, `x`, `x + width`).
  * Horizontal bar charts (`plt.barh`).
  * Value annotations on bars using `plt.text`.

### 3. Pie Charts & Stack Plots
* **[piecharts.ipynb](piecharts.ipynb)**: Creation of pie charts showcasing player career contributions. Highlights slice explosions (`explode`), labels, custom color palettes, and styles like `"ggplot"`.
* **[stackplots.ipynb](stackplots.ipynb)**: Contrast between pie charts and stack plots (`plt.stackplot`) to analyze and visualize a student's daily time distribution across a week.

### 4. Histograms
* **[histogram.ipynb](histogram.ipynb)**: Practice building frequency distributions of student marks, adjusting bin boundaries (`bins`), and drawing threshold markers like pass/fail lines using `plt.axvline`.

### 5. Scatter Plots
* **[scatterplots.ipynb](scatterplots.ipynb)**: Plotting correlation between study hours and exam scores. Highlights usage of continuous color mapping (`cmap='viridis'`) and colorbars (`plt.colorbar`).

### 6. Subplots & Figure Control
* **[Subplots.ipynb](Subplots.ipynb)**: Visualizing multiple plots side-by-side or stacked in a single figure window using `plt.subplot(1, 2, 1)` and `plt.subplot(1, 2, 2)`.

### 7. Seaborn Enhancements
* **[Seaborn Intro.ipynb](Seaborn%20Intro.ipynb)**: Introduction to Seaborn styles, grids, and themes (`sns.set_theme(style="darkgrid")`).
* **[Seaborn Plots.ipynb](Seaborn%20Plots.ipynb)**: Working with built-in datasets like `"tips"` to construct:
  * `sns.lineplot` & `sns.scatterplot`
  * `sns.barplot` & `sns.boxplot`
  * Correlation Heatmaps

---

## 🛠️ Tech Stack & Requirements

* **Language**: Python 3.x
* **Libraries**: `matplotlib`, `seaborn`, `pandas`, `numpy`, `jupyter`

To run these notebooks locally, install the dependencies:
```bash
pip install matplotlib seaborn pandas numpy notebook
```

Start the Jupyter environment:
```bash
jupyter notebook
```

---

## 💾 Saved Results
* Plots are exported dynamically and saved locally (e.g., **[my_plots.png](my_plots.png)**).

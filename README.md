# Data Science Project: Rio 2016 Olympics Medal Analysis

LI JIAMAN (mc64362)

## 1. The problem or research question

How does the size of a country's athletic delegation relate to its medal count at the Rio 2016 Olympic Games?

## 2. Dataset source and usage permissions

The course notebook reads `olympia2016_athletes.csv`, the Rio 2016 athlete file used in CISC7204. Each row is one athlete and includes name, sex, date of birth, height, and weight.

That athlete-level file is **not** in this repository, because it contains personal data. The published analysis uses the country summary already calculated by the notebook:

`data/rio2016_country_medals.csv`

For each country code, the notebook counts athletes and sums the gold, silver, and bronze flags. `total_medals` is that sum. It is a count of athlete medal flags, not the official Olympic medal table. A team medal is counted once for every athlete on the team.

The summary file contains only country codes and counts. It is published for this coursework portfolio.

## 3. Methods and tools used

- **Pandas grouping** in `mc64362_Activity9.02.ipynb`: group athletes by `nationality`, count athletes, and sum medal flags.
- **Bokeh and ipywidgets**: one interactive scatter plot, `Rio Olympics 2016 - Medal comparison`. The x-axis is the number of medal flags and the y-axis is the number of athletes.
- **`analysis.py`**: reads the country summary and saves the same comparison as a scatter plot, plus a second bar chart of the ten countries with the highest summed medal flags.

## 4. Key findings and one limitation

Across 207 countries, larger delegations tend to have a higher sum of athlete medal flags. The Pearson correlation between the number of athletes and this medal-flag sum is 0.869.

The United States has both the largest delegation and the highest sum: 567 athletes and 264 medal flags. The next highest sums are Germany (160), Great Britain (145), Russia (115), and China (113). 120 of the 207 countries have a sum of zero.

**Limitation:** the medal sum is not adjusted for population or GDP, and it is not the official medal table. Team medals are repeated for each athlete, so countries with large team sports rise higher than they do on the official table.

## 5. Instructions for obtaining the data and running the analysis

From this repository, with no extra download:

```bash
git clone https://github.com/LIJIAMAN57/data-science-project.git
cd data-science-project
python3 analysis.py
```

`analysis.py` uses only the Python standard library. It prints the counts above and writes:

- `figures/athletes_vs_medal_flags.svg`
- `figures/top10_medal_flags.svg`

To run the original notebook, install the libraries and keep the athlete file on your own computer. Do not commit that file.

```bash
pip install -r requirements.txt
# Put olympia2016_athletes.csv in the same folder as the notebook.
jupyter notebook "cisc7204-sugex09-mc64362/P2_folder/Jupyter Notebooks/mc64362_Activity9.02.ipynb"
```

## Classmate feedback

Record the classmate's comment here before submitting the portfolio, and add the commit hash of the change you made after that comment.

- Feedback:
- What I changed:
- Commit:

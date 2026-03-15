# Pokémon Analyzer — Interactive Pokédex Dashboard

**Interactive Pokédex dashboard** for exploratory analysis of Pokémon statistics: search individual Pokémon, see an animated Pokéball reveal with official artwork, run type-filtered analysis (sorted plots), and compute statistics (mean / median / mode / std / min / max).

---

## Demo
![demo](assets/demo.gif)

---

## Key features
- Search Pokémon by exact name and display stats alongside official artwork (dynamic artwork fetched by Pokédex number).  
- Animated Pokéball reveal using embedded HTML/CSS/JS for micro-interaction polish.  
- **Type-based analysis**: select a primary type and stat → shows a bar chart of all Pokémon of that type sorted in increasing order (x = Pokémon, y = stat).  
- Post-plot statistical primitives: Mean, Median, Mode, Std, Max, Min (Max/Min results include the Pokémon name(s) with that value).  
- Clean, modular backend functions in `analysis.py` and UI in `app.py`.

---

## Tech Stack

- **Python** – Core programming language
- **Streamlit** – Interactive dashboard interface
- **Pandas** – Data manipulation and statistical analysis
- **NumPy** – Numerical computations
- **Matplotlib** – Data visualization
- **HTML / CSS / JavaScript** – UI animations and styling
- **PokeAPI** – Fetching Pokémon artwork
- **GitHub** – Version control and project hosting

---

## Project structure
pokemon-analyzer/
├── app.py
├── analysis.py 
├── README.md
└── pokemon.csv

---

## Skills Demonstrated

- **Data Analysis** – Filtering and aggregating Pokémon statistics using Pandas
- **Statistical Computation** – Implemented mean, median, mode, standard deviation, min, and max calculations
- **Data Visualization** – Generated sorted statistical plots using Matplotlib
- **Interactive UI Development** – Built a dynamic dashboard using Streamlit with conditional dropdown menus
- **API Integration** – Dynamically retrieved Pokémon artwork using PokeAPI
- **Software Structuring** – Separated logic into modular files (`app.py`, `analysis.py`)

---

## Data Sources

- Pokémon statistics dataset: https://gist.github.com/armgilles/194bcff35001e7eb53a2a8b441e8b2c6
- Pokémon artwork obtained via the PokeAPI official artwork endpoint  
  https://raw.githubusercontent.com/Purukitto/pokemon-data.json/refs/heads/master/images/pokedex/hires/{pokedex_number:03}.png
  (where `{pokedex_number}` corresponds to the Pokédex number of the Pokémon.)

All Pokémon names, images, and related data are property of Nintendo, Game Freak, and The Pokémon Company. This project is for educational and analytical purposes only.

---

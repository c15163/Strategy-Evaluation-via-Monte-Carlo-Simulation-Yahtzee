# Monte Carlo Simulation and Strategy Analysis in Yahtzee

This project performs a Monte Carlo simulation to evaluate and compare three different Yahtzee strategies.  
Each strategy is simulated over 10,000 full games, and their performance is analyzed using total score distributions, frequency of Yahtzees, and rolling-average learning curves.

The purpose of this project is to examine how simple rule-based strategies perform statistically when subjected to repeated random play.

---

## Overview

Yahtzee is a dice game involving five dice and 13 scoring categories.  
This project does not attempt to compute an optimal policy.  
Instead, it focuses on Monte Carlo evaluation of three fixed strategies:

1. Random Strategy  
2. Upper-Bonus Strategy  
3. Yahtzee-Focused Strategy  

For each strategy:

- The game is simulated 10,000 times  
- Total scores are recorded  
- Yahtzee occurrences are counted  
- Score distribution histograms are generated  
- Rolling averages are plotted  
- Mean and standard deviation are computed  

---

## Strategies

### 1. Random Strategy
Chooses a scoring category randomly on each turn, ignoring dice configuration.

### 2. Upper-Bonus Strategy
Prioritizes filling the upper section (Aces–Sixes) to increase the chance of achieving the 35-point upper bonus (requires ≥63 points in the upper section).

### 3. Yahtzee-Focused Strategy
Gives priority to choices that increase the probability of scoring a Yahtzee or maximizing matching combinations such as three-/four-of-a-kind or full house.

---

## Monte Carlo Simulation Process

Each game consists of:

1. Thirteen turns  
2. Rolling five dice  
3. Selecting a scoring box based on the current strategy  
4. Accumulating the total score  
5. Applying bonuses:  
   - Upper Bonus: +35 if Aces–Sixes total ≥63  
   - Yahtzee Bonus: +100 for every Yahtzee after the first  

This full game process is repeated 10,000 times per strategy to obtain stable statistical estimates.

---

## Resulting Figures

The simulation automatically generates the following figures:

- **Figure 1** – Total points of the three strategies  
- **Figure 2** – Score distribution histogram for the random strategy  
- **Figure 3** – Score distribution histogram for the upper-bonus strategy  
- **Figure 4** – Score distribution histogram for the Yahtzee-focused strategy  
- **Figure 5** – Rolling average comparison (moving average) among all strategies  

These figures are saved automatically by the Python script.

---

## Project Structure

```
project_root/
│
├── yahtzee_monte_carlo_simulation.py     # Main simulation and experiment code
├── yahtzee_strategy_simulation.pdf        # Full report and analysis
└── README.md
```

---

## How to Run

Install dependencies:

```bash
pip install numpy matplotlib
```

Execute the simulation:

```bash
python yahtzee_monte_carlo_simulation.py
```

The output figures will be saved in the working directory.

---

## Summary of Findings

- The upper-bonus strategy generally achieves higher average scores due to the consistent +35 bonus.  
- The Yahtzee-focused strategy can sometimes outperform others but exhibits the highest variance.  
- The random strategy consistently performs the worst.  
- Score distribution shapes differ significantly across strategies.  
- Yahtzee frequency directly affects the long-tail behavior in score distributions.

More detailed analysis is available in the accompanying PDF report.

---

## Notes

This project is not a machine learning or reinforcement learning problem.  
It is a demonstration of:

- Monte Carlo simulation  
- Strategy evaluation  
- Statistical analysis  
- Data generation and visualization  
- Reproducible experiment methodology  

These skills are fundamental for simulation-based analysis in many fields.


# Math 448 Project 2 C — Option Pricing

## How to Run
To reproduce all results for the project, run:

python `main.py`

Make sure all Python files are in the same directory.

The project is organized into four files:
- `main.py`
- `BlackScholes.py`
- `MonteCarlo.py`
- `HestonMC.py`

---

## Black–Scholes Formula

To use the Black–Scholes pricing function, ensure `BlackScholes.py` is in the same directory.

Example:

```python

import BlackScholes

BlackScholesResult = BlackScholes.blackscholes(S, K, r, sigma, T)
```

Parameters:
- `S` — Current stock price
- `K` — Strike price
- `r` — Risk-free interest rate
- `sigma` — Volatility
- `T` — Time to maturity

---

## Monte Carlo Simulation

To use the Monte Carlo implementation, ensure `MonteCarlo.py` is in the same directory.

Example:

```python

import MonteCarlo

MonteCarloResult = MonteCarlo.monteCarlo(S, K, r, sigma, T, t, N)
```

Parameters:
- `K` — Strike price
- `r` — Risk-free interest rate
- `sigma` — Volatility
- `T` — Time to maturity
- `S` — Current stock price
- `N` — Number of time steps

---

## Heston Monte Carlo Simulation

To use the Heston Monte Carlo implementation, ensure `HestonMC.py` is in the same directory.

Example:

```python

import HestonMC

MonteCarloResult = HestonMC.hestonMC(S, K, r, sigma, T, t, N)
```

Parameters:
- `K` — Strike price
- `r` — Risk-free interest rate
- `sigma` — Volatility
- `T` — Time to maturity
- `S` — Current stock price
- `N` — Number of time steps

---

## Requirements

Install required libraries using:

```
pip install -r requirements.txt
```

`requirements.txt` contains:

```
numpy
pandas
matplotlib
ipython
```

---

## Output

Running `main.py` will:
- compute Monte Carlo prices
- compute Black–Scholes benchmark price
- calculate absolute errors and log–log regression for convergence
- simulate the Heston model
- generate plots using matplotlib

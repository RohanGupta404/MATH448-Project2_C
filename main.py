import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from IPython.display import display

from BlackScholes import blackScholes as blackScholes
from MonteCarlo import monteCarlo as monteCarlo
from HestonMC import hestonMC as hestonMC

# Pre Defining variables for ease of use
S = 10
K = 10
r = 0.02
sigma = 0.25
T = 0.25
t = 0.025

N = [
    10,
    100,
    1000,
    10000,
    100000,
    1000000
]


# Question 1.a: Difference between Black Scholes Merton and Monte Carlo Solutions --------------------------------------

bs_price = blackScholes(S, K, r, sigma, T)
ms_prices = []

for n in range(len(N)):
    ms_prices.append(monteCarlo(S, K, r, sigma, T, t, N[n]))

E = [
    [n for n in N],
    [ms for ms in ms_prices],
    [abs(ms - bs_price) for ms in ms_prices]
]

print(f"Black Scholes solution: {bs_price}")

error_df = pd.DataFrame()
error_df["Number of Timesteps"] = E[0]
error_df["Monte Carlo Simulation Solution"] = E[1]
error_df["Error (|E|)"] = E[2]

print("\n\nQuestion 1.A")
display(error_df)


# Question 1.B plotting ln|E| vs ln N ----------------------------------------------------------------------------------

lnE = np.log(np.array(E[2], dtype=float))
lnN = np.log(np.array(N, dtype=float))

A, B = np.polyfit(lnN, lnE, 1)


print("\n\nQuestion 1.B")
print(f"ln|E| = {A} * ln N + {B}")
print(f"where,")
print(f"    A = {A}")
print(f"    B = {B}")

plt.plot(lnE, lnN)
plt.xlabel("ln|E|")
plt.ylabel("ln N")
plt.title("Question 1.D:  ln|E| vs ln N")
plt.show()


# Question 1.C Finding the Convergence rate ----------------------------------------------------------------------------

print("\n\nQuestion 1.C")
print("Regression (ln|E| vs ln N):")
print(f"ln|E| ≈ {A} * ln N + {B}")
print(f"Convergence rate ≈ {-A} (that is, |E| ~ N^({A}))")


# Question 2: Heston Monte Carlo Solutions -----------------------------------------------------------------------------

hms_prices = []

for n in range(len(N)):
    hms_prices.append(hestonMC(S, K, r, sigma, T, t, N[n]))

E = [
    [n for n in N],
    [hms for hms in hms_prices]
]

error_df = pd.DataFrame()
error_df["Number of Timesteps"] = E[0]
error_df["Heston Monte Carlo Solution"] = E[1]

print("\n\nQuestion 2")
display(error_df)
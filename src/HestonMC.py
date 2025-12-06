import numpy as np


# Heston parameters
omega = 0.0625
theta = 3.0
xi = 0.1
nu0 = 0.0625


def hestonMC(S, K, r, sigma, T, t, N):


    S_arr = np.full(N, S, dtype=float)
    nu = np.full(N, nu0, dtype=float)

    steps = int(T / t)

    for _ in range(steps):

        Z1 = np.random.normal(0.0, 1.0, N)
        Z2 = np.random.normal(0.0, 1.0, N)

        nu = nu + theta * (omega - nu) * t + xi * np.sqrt(np.maximum(nu, 0.0)) * np.sqrt(t) * Z2
        nu = np.maximum(nu, 0.0)

        S_arr = S_arr * np.exp((r - 0.5 * nu) * t + np.sqrt(nu * t) * Z1)

    payoff = np.maximum(S_arr - K, 0.0)
    discounted_payoff = np.exp(-r * T) * payoff

    return discounted_payoff.mean()
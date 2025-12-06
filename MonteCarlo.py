import numpy as np


def monteCarlo(S, K, r, sigma, T, t, N):

    S_arr = np.full(N, S)

    steps = int(T / t)

    for _ in range(steps):
        Z = np.random.normal(0, 1, N)
        S_arr = S_arr * np.exp((r - 0.5*sigma**2) * t + sigma * np.sqrt(t) * Z)

    payoffs = np.maximum(S_arr - K, 0)
    discounted = np.exp(-r * T) * payoffs

    return discounted.mean()
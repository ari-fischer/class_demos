import numpy as np
from scipy.optimize import fsolve
from matplotlib import pyplot as plt
from ipywidgets import interact, FloatLogSlider

def site_balance(v, K, P, gamma):
    return v + gamma*v**gamma * K * P - 1

def compute_vs(K_ads, gam):
    Ps = np.logspace(-2, 2, 30)
    vs = []

    for P in Ps:
        v = fsolve(site_balance, 0.1, args=(K_ads, P, gam))[0]
        vs.append(v)
    return Ps, np.array(vs)

def plot_rates(gamma):
    K_ads = 1.0
    k = 1
    Ps, vs = compute_vs(K_ads, gamma)

    plt.figure()
    plt.plot(Ps, gamma*k*Ps*K_ads*vs**gamma)
    plt.xlabel("P")
    plt.ylabel("rate")
    plt.title(f"Site balance solution, gamma = {gamma:.3f}")
    plt.ylim([0,k*K_ads])
    plt.grid(True)
    plt.show()

# Slider for gamma
interact(
    plot_rates,
    gamma=FloatLogSlider(
        value=1.0,
        base=10,
        min=0,   # 10^-1 = 0.1
        max=.7,    # 10^1 = 10
        step=0.05,
        description='gamma'
    )
)


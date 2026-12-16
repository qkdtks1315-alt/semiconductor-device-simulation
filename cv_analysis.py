import numpy as np

from parameters import eps_ox
from mos_model import surface_potential, semiconductor_charge

def calculate_cv(V_g_values, N_A, t_ox):
    # Oxide capacitance per unit area
    C_ox = eps_ox / t_ox

    # Surface potential
    psi_values = np.array([
        surface_potential(V_g, N_A, t_ox) for V_g in V_g_values
    ])

    # Semiconductor charge
    Q_values = np.array([
        semiconductor_charge(psi, N_A) for psi in psi_values
    ])
    # Gate charge per unit area
    Q_g_values = -Q_values

    # Differential capacitance per unit area
    C_g_values = np.gradient(Q_g_values, V_g_values)

    # Normalize by oxide capacitance
    C_normalized = C_g_values / C_ox

    return psi_values, Q_values, C_g_values, C_normalized
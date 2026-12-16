import numpy as np
from scipy.optimize import brentq

from parameters import q, V_T, eps_si, eps_ox, n_i, V_fb

# Surface charge from integrated Poisson eq
def semiconductor_charge(psi_s, N_A):

    p0 = N_A
    n0 = n_i ** 2 / p0

    u = psi_s / V_T

    F = (p0 * np.expm1(-u) + n0 *np.expm1(u) + (p0 - n0) * u)
    F = max(F, 0.0)

    if abs(psi_s) < 1e-14:
        return 0.0

    return -np.sign(psi_s) * np.sqrt(2 * eps_si * q * V_T * F)

# Gate - voltage relation
def gate_voltage(psi_s, N_A, t_ox):

    C_ox = eps_ox / t_ox

    Q_s = semiconductor_charge(psi_s, N_A)
    return V_fb + psi_s - Q_s / C_ox

def surface_potential(V_g, N_A, t_ox):
    return brentq(
        lambda psi: gate_voltage(psi, N_A, t_ox) - V_g, -2.0, 2.0)

def fermi_potential(N_A):
    return V_T * np.log(N_A / n_i)

def inversion_voltage(N_A, t_ox):
    phi_F = fermi_potential(N_A)
    return gate_voltage(2 * phi_F, N_A, t_ox)
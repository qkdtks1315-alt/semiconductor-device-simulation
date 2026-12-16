import numpy as np

from mos_model import surface_potential, inversion_voltage

def doping_dependence(V_g_values, doping_values, t_ox):
    results = {}
    for NA_cm3 in doping_values:
        N_A = NA_cm3 * 1e6
        psi_values = np.array([
            surface_potential(V_g, N_A, t_ox)
            for V_g in V_g_values
        ])

        V_inv = inversion_voltage(N_A, t_ox)

        results[NA_cm3] = {
            'psi_values': psi_values,
            'V_inv': V_inv
        }
    return results

def oxide_thickness_dependence(tox_values_nm, N_A):
    V_inv_values = np.array([
        inversion_voltage(N_A, tox_nm * 1e-9)
        for tox_nm in tox_values_nm
    ])

    return V_inv_values
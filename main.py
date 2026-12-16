from parameters import N_A, t_ox, V_g_target
from mos_model import (surface_potential, inversion_voltage, semiconductor_charge)
from parameters import L
from poisson_solver import solve_poisson


import numpy as np

from parameters import V_g_min, V_g_max, V_g_points, eps_ox
from cv_analysis import calculate_cv

from sensitivity import doping_dependence, oxide_thickness_dependence

from validation import validate_charge

from visualization import (
    plot_surface_potential,
    plot_charge_voltage,
    plot_carrier_profiles,
    plot_cv,
    plot_doping_dependence,
    plot_oxide_thickness
)

def main():
    # 1. MOS electrostatics
    psi_s = surface_potential(V_g_target, N_A, t_ox)
    Q_s = semiconductor_charge(psi_s, N_A)
    V_inv = inversion_voltage(N_A, t_ox)

    print(f'Surface potential: {psi_s:.6f} V')
    print(f'Surface charge: {Q_s:.8e} C/m^2')
    print(f'Inversion voltage: {V_inv:.4f} V')

    # 2. Numerical Poisson solver
    x, psi_x, n_x, p_x, solution = solve_poisson(
        V_g_target, N_A, t_ox, L
    )

    print(f'Solver converged: {solution.success}')
    print(f'Surface potential: {psi_x[0]:.6f} V')
    print(f'Bulk potential: {psi_x[-1]:.3e} V')
    print(f'Surface electron density: {n_x[0]/1e6:.3e} cm^-3')
    print(f'Surface hole density: {p_x[0]/1e6:.3e} cm^-3')
    print(f'Bulk hole density: {p_x[-1]/1e6:.3e} cm^-3')

    # 3. Quasi-static C-V analysis
    V_g_values = np.linspace(V_g_min, V_g_max, V_g_points)
    psi_values, Q_values, C_g_values, C_normalized = calculate_cv(
        V_g_values, N_A, t_ox
    )

    C_ox = eps_ox / t_ox

    print('\n=== C-V Analysis ===')
    print(f'Cox: {C_ox:.6e} F/m^2')
    print(f'Minimum C/Cox: {np.min(C_normalized):.6f}')
    print(f'Maximum C/Cox: {np.max(C_normalized):.6f}')

    # 4. Doping dependence
    doping_values = [1e16, 1e17, 1e18]
    doping_results = doping_dependence(V_g_values, doping_values, t_ox)
    print('\n=== Doping Dependence ===')

    for NA_cm3, result in doping_results.items():
        print(
            f'NA = {NA_cm3:.0e} cm^-3, '
            f'Vinv = {result['V_inv']:.4f} V'
        )
    
    # 5. Oxide thickness dependence
    tox_values_nm = np.array([2, 5, 10])

    V_inv_values = oxide_thickness_dependence(tox_values_nm, N_A)

    print('\n=== Oxide Thickness Dependence ===')

    for tox_nm, V_inv in zip(tox_values_nm, V_inv_values):
        print(
                f'tox = {tox_nm:2d} nm, '
                f'Vinv = {V_inv:.4f} V'
            )
    # Oxide thickness sensitivity
    slope, intercept = np.polyfit(tox_values_nm, V_inv_values, 1)
    print(f'Sensitivty: {slope * 1e3:.4f} mV/nm')

    # 6. Numerical charge validation
    Q_integrated, Q_bvp, absolute_error, relative_error = validate_charge(
        psi_s, N_A, L, solution
    )

    print('\n=== Charge Validation ===')

    print(f'Integrated charge: {Q_integrated:.8e} C/m^2')
    print(f'BVP charge: {Q_bvp:.8e} C/m^2')
    print(f'Absolute error: {absolute_error:.6e} C/m^2')
    print(f'Relative error: {relative_error:.6e}')

    # 7. Visualization Generate figures
    plot_surface_potential(V_g_values, psi_values)
    plot_charge_voltage(V_g_values, psi_values, Q_values, t_ox)
    plot_carrier_profiles(x, psi_x, n_x, p_x, N_A)
    plot_cv(V_g_values, C_normalized)
    plot_doping_dependence(V_g_values, doping_results)
    plot_oxide_thickness(tox_values_nm, V_inv_values)

    print('\n=== Visualization ===')
    print('All figures saved successfully.')

if __name__ == '__main__':
    main()
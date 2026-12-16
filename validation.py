from parameters import eps_si
from mos_model import semiconductor_charge

def validate_charge(psi_s, N_A, L, solution):
    # Surface charge from integrated Poisson eq
    Q_integrated = semiconductor_charge(psi_s, N_A)

    # Surface potential derivative from the BVP solution
    dpsi_dx_surface = solution.sol(0.0)[1] / L
    
    # Surface charge from numerical BVP sol
    Q_bvp = eps_si * dpsi_dx_surface

    # Absolute error
    absolute_error = abs(Q_bvp - Q_integrated)

    # Relative error
    if abs(Q_integrated) > 1e-14:
        relative_error = absolute_error / abs(Q_integrated)
    else:
        relative_error = float('nan')

    return Q_integrated, Q_bvp, absolute_error, relative_error
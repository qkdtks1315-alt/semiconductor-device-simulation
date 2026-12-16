import numpy as np
from scipy.integrate import solve_bvp

from parameters import q, V_T, eps_si, n_i
from mos_model import surface_potential

def solve_poisson(V_g, N_A, t_ox, L):
    # Equilibrium carrier concentrations
    p0 = N_A
    n0 = n_i ** 2 / p0

    # Surface potential
    psi_s = surface_potential(V_g, N_A, t_ox)

    # Spatial grid
    x = np.linspace(0, L, 300)
    # Use dimensionless coordinate z=x/L
    z = x / L

    # Nonlinear Poisson eq
    def ode(z, y):
        psi = y[0]
        dpsi_dz = y[1]

        u = np.clip(psi / V_T, -100, 100)

        n = n0 * np.exp(u)
        p = p0 * np.exp(-u)

        rho = q * (p - n - (p0 - n0))

        return np.vstack((
            dpsi_dz, -L ** 2 * rho / eps_si
        ))

    def bc(ya, yb):
        return np.array([
            ya[0] - psi_s,
            yb[0]
        ])

    # Initial guess: decaying surface potential
    y_guess = np.zeros((2, len(z)))
    y_guess[0] = psi_s * np.exp(-10 * z)
    y_guess[1] = -10 * psi_s * np.exp(-10 * z)

    # Solve the boundary value problem
    solution = solve_bvp(ode, bc, z, y_guess, tol=1e-5, max_nodes=20000)

    if not solution.success:
        raise RuntimeError(solution.message)

    # Potential profile
    psi_x = solution.sol(z)[0]

    # Carrier concentration profiles
    n_x = n0 * np.exp(np.clip(psi_x / V_T, -100, 100))
    p_x = p0 * np.exp(np.clip(-psi_x / V_T, -100, 100))

    return x, psi_x, n_x, p_x, solution

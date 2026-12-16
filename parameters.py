# (SI)

q = 1.602e-19
k_B = 1.380e-23
eps_0 = 8.854e-12

T = 300.0
V_T = k_B * T /q

# Si and Oxide
eps_si = 11.7 * eps_0
eps_ox = 3.9 * eps_0

# p-type si
N_A = 1e23 # m^-3 = 1e17 cm^-3
n_i = 1e16 # m^-3 = 1e10 cm^-3
t_ox = 5e-9
V_fb = 0.0 # ideal flat-band voltage

# Si depth: 0 to 1 um
L = 1e-6

# Solve for surface potential
V_g_min = -2.0
V_g_max = 3.0
V_g_points = 201
# Choose a gate voltage
V_g_target = 1.0
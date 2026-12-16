import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from parameters import eps_ox

FIG_DIR = Path(__file__).resolve().parent / 'figures'
FIG_DIR.mkdir(exist_ok=True)

def save_figure(fig, filename):
    
    fig.tight_layout()

    fig.savefig(FIG_DIR / filename, dpi=300, bbox_inches='tight')

    plt.close(fig)

# 1. Surface potential
def plot_surface_potential(V_g_values, psi_values):
    fig, ax = plt.subplots(figsize=(8, 5))
    
    ax.plot(V_g_values, psi_values)
    ax.set_xlabel('Gate voltage (V)')
    ax.set_ylabel('Surface potential (V)')
    ax.set_title('MOS Capacitor: Surface Potential')
    ax.grid(True)

    save_figure(fig, 'surface_potential.png')

# 2. Semiconductor charge and oxide voltage
def plot_charge_voltage(V_g_values, psi_values, Q_values, t_ox):
    C_ox = eps_ox / t_ox
    V_ox_values = -Q_values / C_ox

    fig, axes = plt.subplots(3, 1, figsize=(7, 10))

    axes[0].plot(V_g_values, psi_values)
    axes[0].set_ylabel('Surface potential (V)')
    axes[0].set_title('Surface Potential')

    axes[1].plot(V_g_values, Q_values * 1e3)
    axes[1].set_ylabel(r'Semiconductor charge (mC/m$^2$)')
    axes[1].set_title('Semiconductor Charge')

    axes[2].plot(V_g_values, V_ox_values)
    axes[2].set_xlabel('Gate voltage (V)')
    axes[2].set_ylabel('Oxide voltage (V)')
    axes[2].set_title('Oxide Voltage')

    for ax in axes:
        ax.grid(True)

    save_figure(fig, 'charge_voltage.png')

# 3. Potential and carrier profiles
def plot_carrier_profiles(x, psi_x, n_x, p_x, N_A):
    fig, axes = plt.subplots(2, 1, figsize=(7, 8))

    axes[0].plot(x * 1e9, psi_x)
    axes[0].set_ylabel('Potential (V)')
    axes[0].set_title('Potential inside Si')
    axes[0].grid(True)

    axes[1].semilogy(x * 1e9, n_x / 1e6, label = 'Electrons')
    axes[1].semilogy(x * 1e9, p_x / 1e6, label = 'Holes')
    axes[1].axhline(N_A / 1e6, linestyle='--', color='gray', label='Acceptor concentration')
    axes[1].set_xlabel('Depth (nm)')
    axes[1].set_ylabel(r'Concentration (cm$^{-3}$)')
    axes[1].legend()
    axes[1].grid(True)

    save_figure(fig, 'carrier_profiles.png')

# 4. Quasi-static C-V
def plot_cv(V_g_values, C_normalized):
    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(V_g_values, C_normalized, linewidth=2)
    ax.axhline(1.0, linestyle='--', color='gray', label='Cox')

    ax.set_xlabel('Gate Voltage (V)')
    ax.set_ylabel('C / Cox')
    ax.set_title('MOS Capacitor: Quasi-static C-V')
    ax.legend()
    ax.grid(True)

    save_figure(fig, 'cv_characteristics.png')

# 5. Doping dependence
def plot_doping_dependence(V_g_values, doping_results):
    fig, ax = plt.subplots(figsize=(8, 5))

    for NA_cm3, result in doping_results.items():
        ax.plot(V_g_values, result['psi_values'], label=f'NA = {NA_cm3:.0e} cm$^{{-3}}$')

    ax.set_xlabel('Gate Voltage (V)')
    ax.set_ylabel('Surface potential (V)')
    ax.set_title('Doping Dependence')
    ax.legend()
    ax.grid(True)

    save_figure(fig, 'doping_dependence.png')

# 6. Oxide thickness dependence
def plot_oxide_thickness(tox_values_nm, V_inv_values):
    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(tox_values_nm, V_inv_values, marker='o')
    ax.set_xlabel('Oxide thickness (nm)')
    ax.set_ylabel('Strong inversion voltage (V)')
    ax.set_title('Oxide Thickness Dependence')
    ax.grid(True)

    save_figure(fig, 'oxide_thickness.png')
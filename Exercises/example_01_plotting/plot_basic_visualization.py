"""
Creating Publication-Quality Plots
===================================

This example demonstrates how to create publication-quality plots using the
LaTeX-compatible matplotlib style. The style automatically applies appropriate
fonts, DPI, grid settings, and spacing for scientific papers.

Key features demonstrated:
- Applying the custom plot style
- Creating subplots with LaTeX labels
- Using LaTeX math in titles and labels
- Saving high-resolution figures
- Using the formatting utilities for parameter strings

"""

# %%
# Setup and Imports
# -----------------
# First, we import the necessary modules and apply our custom plot style.

import matplotlib.pyplot as plt
import numpy as np

from utils import plotting, formatting

# Apply the LaTeX-compatible plot style
plotting.setup_plot_style()

# %%
# Generate Sample Data
# --------------------
# Create some synthetic data to visualize.

# Time array
t = np.linspace(0, 10, 1000)

# Generate multiple signals with different frequencies
signals = {
    r"$\sin(t)$": np.sin(t),
    r"$\sin(2t)$": np.sin(2 * t),
    r"$\sin(3t)$": np.sin(3 * t),
}

# Generate data for a phase portrait
x = np.linspace(-3, 3, 100)
y = np.linspace(-3, 3, 100)
X, Y = np.meshgrid(x, y)
# Simple harmonic oscillator: dx/dt = y, dy/dt = -x
U = Y
V = -X

# %%
# Create a Multi-Panel Figure
# ----------------------------
# Demonstrate creating a figure with multiple subplots showing different
# visualization techniques.

fig, axes = plt.subplots(2, 2, figsize=(10, 8))

# Panel 1: Line plot with multiple curves
ax = axes[0, 0]
for label, signal in signals.items():
    ax.plot(t, signal, label=label, linewidth=1.5, alpha=0.8)
ax.set_xlabel(r"Time $t$")
ax.set_ylabel(r"Amplitude")
ax.set_title(r"Sinusoidal Signals")
ax.legend()
ax.set_xlim(0, 10)

# Panel 2: Scatter plot with error bars
ax = axes[0, 1]
x_data = np.linspace(0, 10, 20)
y_data = 2 * x_data + 1 + np.random.normal(0, 1, len(x_data))
errors = np.abs(np.random.normal(0, 0.5, len(x_data)))
ax.errorbar(x_data, y_data, yerr=errors, fmt='o', capsize=3, alpha=0.7, label='Data')
ax.plot(x_data, 2 * x_data + 1, 'r--', label=r'$y = 2x + 1$', linewidth=1.5)
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
ax.set_title(r"Linear Fit with Uncertainties")
ax.legend()

# Panel 3: Phase portrait with streamlines
ax = axes[1, 0]
# Plot streamlines
strm = ax.streamplot(X, Y, U, V, density=1.2, color='C0', linewidth=0.8, arrowsize=1.2)
# Add some trajectories
theta = np.linspace(0, 2*np.pi, 100)
for r in [0.5, 1.0, 1.5, 2.0]:
    ax.plot(r * np.cos(theta), r * np.sin(theta), 'C1-', alpha=0.6, linewidth=1.0)
ax.set_xlabel(r"Position $x$")
ax.set_ylabel(r"Velocity $\dot{x}$")
ax.set_title(r"Phase Portrait: Simple Harmonic Oscillator")
ax.set_aspect('equal')
ax.set_xlim(-3, 3)
ax.set_ylim(-3, 3)

# Panel 4: Heatmap/Contour plot
ax = axes[1, 1]
# Create 2D Gaussian
gaussian = np.exp(-(X**2 + Y**2) / 2)
contour = ax.contourf(X, Y, gaussian, levels=15, cmap='viridis')
cbar = plt.colorbar(contour, ax=ax)
cbar.set_label(r"$f(x, y) = e^{-(x^2 + y^2)/2}$")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
ax.set_title(r"2D Gaussian Distribution")
ax.set_aspect('equal')

# Add overall figure title with parameters using formatting utility
params = {'N': 1000, 'dt': 0.01}
param_str = formatting.build_parameter_string(params)
fig.suptitle(f"Example Visualizations ({param_str})", fontsize=14, y=0.995)

plt.tight_layout()

# %%
# Save the Figure
# ---------------
# Save the figure to the figures directory with high DPI for publication.

# Get repository root and create output directory
repo_root = plotting.get_repo_root()
figure_dir = repo_root / "figures"
figure_dir.mkdir(exist_ok=True)

# Save figure
output_path = figure_dir / "example_01_visualization.pdf"
plt.savefig(output_path, dpi=300, bbox_inches='tight')
print(f"Saved figure to: {output_path}")

plt.show()

# %%
# Create a Simple Single-Panel Plot
# ----------------------------------
# Sometimes you just need a simple, clean plot.

fig, ax = plt.subplots(figsize=(6, 4))

# Plot exponential decay
t = np.linspace(0, 5, 200)
tau_values = [0.5, 1.0, 2.0]

for tau in tau_values:
    y = np.exp(-t / tau)
    ax.plot(t, y, label=rf"$\tau = {tau}$", linewidth=2)

ax.set_xlabel(r"Time $t$")
ax.set_ylabel(r"$e^{-t/\tau}$")
ax.set_title(r"Exponential Decay for Different Time Constants")
ax.legend(title=r"Time constant")
ax.set_xlim(0, 5)
ax.set_ylim(0, 1)

plt.tight_layout()

# Save this figure too
output_path_simple = figure_dir / "example_01_exponential_decay.pdf"
plt.savefig(output_path_simple, dpi=300, bbox_inches='tight')
print(f"Saved figure to: {output_path_simple}")

plt.show()

# %%
# Key Takeaways
# -------------
#
# - Use ``plotting.setup_plot_style()`` at the beginning of your script
# - LaTeX math is enabled: wrap math expressions in ``r"$...$"``
# - Figures are automatically styled for publication (300 DPI, appropriate fonts)
# - Use ``plotting.get_repo_root()`` to find paths relative to the repository
# - Use ``formatting.build_parameter_string()`` to create consistent parameter labels
# - Save figures as PDF for best quality in LaTeX documents

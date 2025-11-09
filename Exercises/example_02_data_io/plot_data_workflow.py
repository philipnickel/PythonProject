"""
Complete Data Analysis Workflow
================================

This example demonstrates a complete workflow for a scientific computing project:
1. Generate/simulate data
2. Save data to disk in an efficient format
3. Load and process the data
4. Perform analysis
5. Create publication-quality visualizations

This pattern is typical for computational projects where:
- Data generation is expensive (e.g., simulations)
- You want to separate computation from visualization
- Multiple analyses need to use the same data

"""

# %%
# Setup and Imports
# -----------------

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from project.analysis import compare_results, compute_statistics
from project.core import process_data
from utils import formatting, io, plotting

# Apply plot style
plotting.setup_plot_style()

# Get repository paths
repo_root = plotting.get_repo_root()
data_dir = io.ensure_output_dir(repo_root / "data" / "processed")
figure_dir = io.ensure_output_dir(repo_root / "figures")

# %%
# Step 1: Generate Simulation Data
# ---------------------------------
# In a real project, this would be your expensive simulation or experiment.
# Here we simulate a simple damped oscillator with noise.

print("Generating simulation data...")

# Parameters
t_max = 10.0
dt = 0.01
omega = 2.0  # Angular frequency
gamma = 0.3  # Damping coefficient
noise_level = 0.05

# Time array
time = np.arange(0, t_max, dt)
n_points = len(time)

# Generate "ground truth" solution (no noise)
amplitude = np.exp(-gamma * time)
x_true = amplitude * np.cos(omega * time)

# Generate "measured" data with noise
noise = np.random.normal(0, noise_level, n_points)
x_measured = x_true + noise

# Create DataFrame with all data and metadata
data = {
    "time": time,
    "x_true": x_true,
    "x_measured": x_measured,
    "amplitude": amplitude,
    # Store parameters as constant columns (useful for later analysis)
    "omega": omega,
    "gamma": gamma,
    "dt": dt,
    "noise_level": noise_level,
}

df = pd.DataFrame(data)
print(f"Generated {len(df)} data points")

# %%
# Step 2: Save Data to Disk
# --------------------------
# Save using Parquet format for efficient storage and fast loading.

output_file = data_dir / "damped_oscillator.parquet"
io.save_simulation_data(df, output_file, format="parquet")

# %%
# Step 3: Load and Process Data
# ------------------------------
# In a real workflow, this might be in a separate script.
# Demonstrate loading the data we just saved.

print("\nLoading data from disk...")
df_loaded = io.load_simulation_data(data_dir, "damped_oscillator", prefer="parquet")

# Extract metadata (constant parameters)
metadata = formatting.extract_metadata(
    df_loaded, cols=["omega", "gamma", "dt", "noise_level"]
)
print(f"Loaded data with parameters: {metadata}")

# %%
# Step 4: Perform Analysis
# -------------------------
# Use the project's analysis functions to compute statistics and metrics.

print("\nPerforming analysis...")

# Compute statistics on the measured signal
stats_measured = compute_statistics(df_loaded["x_measured"].values)
stats_true = compute_statistics(df_loaded["x_true"].values)

print(f"Measured signal - Mean: {stats_measured['mean']:.4f}, "
      f"Std: {stats_measured['std']:.4f}")
print(f"True signal - Mean: {stats_true['mean']:.4f}, "
      f"Std: {stats_true['std']:.4f}")

# Compare measured vs true signal
comparison = compare_results(
    df_loaded["x_measured"].values,
    df_loaded["x_true"].values,
)
print(f"Measurement error - Max: {comparison['max_diff']:.4f}, "
      f"Mean: {comparison['mean_diff']:.4f}")

# %%
# Step 5: Apply Processing
# -------------------------
# Use project functions to process the data (here just a simple example).

# Apply a simple moving average filter
window_size = 10
x_filtered = np.convolve(
    df_loaded["x_measured"].values,
    np.ones(window_size) / window_size,
    mode='same'
)

# %%
# Step 6: Visualize Results
# --------------------------
# Create publication-quality figures showing the complete analysis.

fig, axes = plt.subplots(3, 1, figsize=(8, 9))

# Panel 1: Raw signals
ax = axes[0]
ax.plot(df_loaded["time"], df_loaded["x_true"], 'k-',
        label=r"True signal", linewidth=1.5, alpha=0.8)
ax.plot(df_loaded["time"], df_loaded["x_measured"], 'C0.',
        label=r"Measured (noisy)", markersize=2, alpha=0.5)
ax.set_xlabel(r"Time $t$")
ax.set_ylabel(r"Displacement $x(t)$")
ax.set_title(r"Damped Harmonic Oscillator: Raw Data")
ax.legend()
ax.set_xlim(0, t_max)

# Panel 2: Filtered vs True
ax = axes[1]
ax.plot(df_loaded["time"], df_loaded["x_true"], 'k-',
        label=r"True signal", linewidth=1.5)
ax.plot(df_loaded["time"], x_filtered, 'C1-',
        label=r"Filtered signal", linewidth=1.5, alpha=0.8)
ax.set_xlabel(r"Time $t$")
ax.set_ylabel(r"Displacement $x(t)$")
ax.set_title(r"Filtered Signal vs True Signal")
ax.legend()
ax.set_xlim(0, t_max)

# Panel 3: Error over time
ax = axes[2]
error_measured = np.abs(df_loaded["x_measured"] - df_loaded["x_true"])
error_filtered = np.abs(x_filtered - df_loaded["x_true"])
ax.semilogy(df_loaded["time"], error_measured, 'C0.',
            label=r"Measurement error", markersize=2, alpha=0.3)
ax.semilogy(df_loaded["time"], error_filtered, 'C1-',
            label=r"Filter error", linewidth=1.5)
ax.set_xlabel(r"Time $t$")
ax.set_ylabel(r"Absolute error")
ax.set_title(r"Error Analysis")
ax.legend()
ax.set_xlim(0, t_max)
ax.grid(True, which="both", alpha=0.3)

# Add overall title with parameters
param_str = formatting.build_parameter_string({
    r'\omega': metadata['omega'],
    r'\gamma': metadata['gamma'],
})
fig.suptitle(f"Damped Oscillator Analysis ({param_str})", fontsize=13, y=0.995)

plt.tight_layout()

# Save figure
output_path = figure_dir / "example_02_data_workflow.pdf"
plt.savefig(output_path, dpi=300, bbox_inches='tight')
print(f"\nSaved figure to: {output_path}")

plt.show()

# %%
# Create a Summary Statistics Figure
# -----------------------------------

fig, ax = plt.subplots(figsize=(7, 5))

# Create bar plot comparing statistics
metrics = ['Mean', 'Std Dev', 'Max Error']
measured_vals = [
    abs(stats_measured['mean']),
    stats_measured['std'],
    comparison['max_diff']
]
true_vals = [
    abs(stats_true['mean']),
    stats_true['std'],
    0.0  # True signal has no error
]

x_pos = np.arange(len(metrics))
width = 0.35

bars1 = ax.bar(x_pos - width/2, measured_vals, width,
               label='Measured', alpha=0.8)
bars2 = ax.bar(x_pos + width/2, true_vals, width,
               label='True', alpha=0.8)

ax.set_ylabel(r'Value')
ax.set_title(r'Comparison of Signal Statistics')
ax.set_xticks(x_pos)
ax.set_xticklabels(metrics)
ax.legend()
ax.grid(True, axis='y', alpha=0.3)

plt.tight_layout()

# Save
output_path_stats = figure_dir / "example_02_statistics.pdf"
plt.savefig(output_path_stats, dpi=300, bbox_inches='tight')
print(f"Saved figure to: {output_path_stats}")

plt.show()

# %%
# Key Takeaways
# -------------
#
# **Data Workflow Pattern:**
#
# 1. **Generate/Simulate**: Create your data with proper parameters
# 2. **Save**: Use Parquet format for efficient storage
# 3. **Load**: Load data in separate analysis scripts
# 4. **Analyze**: Use your project's analysis functions
# 5. **Visualize**: Create publication-quality plots
#
# **Best Practices:**
#
# - Store parameters as DataFrame columns for reproducibility
# - Use ``io.ensure_output_dir()`` to create directories as needed
# - Separate expensive computations from visualization
# - Save figures as PDF for LaTeX documents
# - Use ``formatting`` utilities for consistent parameter labels
# - Keep metadata with your data for later reference
#
# **Why Parquet?**
#
# - Fast I/O (much faster than CSV)
# - Efficient storage (smaller than pickle/CSV)
# - Cross-platform compatible
# - Preserves data types
# - Works well with pandas

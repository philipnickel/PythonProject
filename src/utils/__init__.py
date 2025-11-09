"""Utilities for plotting, data I/O, and formatting.

This module provides helper functions for common tasks in scientific Python projects:
- Styled plotting with LaTeX-compatible matplotlib settings
- Data loading/saving with Parquet format
- LaTeX formatting for scientific text

Examples
--------
>>> from utils import plotting
>>> plotting.setup_plot_style()  # Apply LaTeX-compatible style
>>>
>>> from utils.io import save_simulation_data, load_simulation_data
>>> # Save and load data efficiently with Parquet

"""

from __future__ import annotations

__version__ = "0.1.0"

# Main exports
from . import formatting, io, plotting

__all__ = [
    "plotting",
    "io",
    "formatting",
]

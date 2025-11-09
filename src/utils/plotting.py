"""Plotting utilities and style configuration.

This module provides utilities for creating publication-quality plots with
consistent styling. The LaTeX-compatible matplotlib style is automatically
applied when calling :func:`setup_plot_style`.

Examples
--------
>>> from utils import plotting
>>> plotting.setup_plot_style()
>>> import matplotlib.pyplot as plt
>>> # Your plots will now use the LaTeX-compatible style

"""

from __future__ import annotations

from pathlib import Path


def get_repo_root() -> Path:
    """Get repository root directory by detecting pyproject.toml.

    Works in both local execution and sphinx-gallery contexts by walking up
    the directory tree until finding the repository root marker (pyproject.toml).

    Returns
    -------
    Path
        Absolute path to the repository root

    Examples
    --------
    >>> from utils.plotting import get_repo_root
    >>> root = get_repo_root()
    >>> data_dir = root / "data" / "processed"

    """
    try:
        # Try to get caller's __file__ if available (local execution)
        import inspect

        frame = inspect.currentframe().f_back
        caller_file = frame.f_globals.get("__file__")
        if caller_file:
            current = Path(caller_file).resolve().parent
        else:
            # __file__ not available (sphinx-gallery)
            current = Path.cwd()
    except (AttributeError, KeyError):
        # Fallback to cwd
        current = Path.cwd()

    # Walk up until we find pyproject.toml (marks repo root)
    for parent in [current] + list(current.parents):
        if (parent / "pyproject.toml").exists():
            return parent

    # Fallback: assume we're in a subdirectory of the repo
    # Works for Exercises/example_XX/script.py structure
    return current.parent.parent if caller_file else current.parent.parent


def setup_plot_style() -> None:
    """Apply the LaTeX-compatible matplotlib style from styles/ana.mplstyle.

    This sets up publication-quality plots with:
    - LaTeX fonts and math rendering
    - Appropriate DPI for papers (300)
    - Grid lines for readability
    - Consistent sizing and spacing

    The style file is located at ``src/utils/styles/ana.mplstyle``.

    Examples
    --------
    >>> from utils.plotting import setup_plot_style
    >>> setup_plot_style()
    >>> import matplotlib.pyplot as plt
    >>> plt.plot([1, 2, 3], [1, 4, 9])
    >>> plt.xlabel(r'$x$')
    >>> plt.ylabel(r'$y = x^2$')

    Notes
    -----
    This function must be called before creating any plots to ensure the
    style is applied. If the style file is not found, a warning is printed
    and default matplotlib styling is used.

    """
    import matplotlib.pyplot as plt

    # Get path to the style file
    style_path = Path(__file__).parent / "styles" / "ana.mplstyle"

    if not style_path.exists():
        print(f"Warning: Style file not found at {style_path}")
        print("Using default matplotlib style")
        return

    # Apply the style
    plt.style.use(str(style_path))
    print(f"Applied plot style: {style_path.name}")

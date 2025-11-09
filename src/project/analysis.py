"""Analysis functions and utilities.

This module contains functions for analyzing results, computing metrics,
and generating insights from your data. Replace these placeholders with
your actual analysis implementation.

Examples
--------
>>> import numpy as np
>>> from project.analysis import compute_statistics
>>> data = np.array([1, 2, 3, 4, 5])
>>> stats = compute_statistics(data)

"""

from __future__ import annotations

from typing import Any

import numpy as np


def compute_statistics(data: np.ndarray) -> dict[str, float]:
    """Compute basic statistics from data.

    This is a placeholder function. Replace it with your actual analysis.

    Parameters
    ----------
    data : np.ndarray
        Input data array

    Returns
    -------
    dict
        Dictionary containing computed statistics

    Examples
    --------
    >>> import numpy as np
    >>> from project.analysis import compute_statistics
    >>> data = np.array([1, 2, 3, 4, 5])
    >>> stats = compute_statistics(data)
    >>> print(f"Mean: {stats['mean']:.2f}")
    Mean: 3.00

    """
    return {
        "mean": float(np.mean(data)),
        "std": float(np.std(data)),
        "min": float(np.min(data)),
        "max": float(np.max(data)),
    }


def compare_results(
    result1: np.ndarray,
    result2: np.ndarray,
) -> dict[str, Any]:
    """Compare two result arrays.

    This is a placeholder function. Replace it with your actual comparison logic.

    Parameters
    ----------
    result1 : np.ndarray
        First result array
    result2 : np.ndarray
        Second result array

    Returns
    -------
    dict
        Dictionary containing comparison metrics

    Examples
    --------
    >>> import numpy as np
    >>> from project.analysis import compare_results
    >>> r1 = np.array([1.0, 2.0, 3.0])
    >>> r2 = np.array([1.1, 2.1, 2.9])
    >>> metrics = compare_results(r1, r2)
    >>> print(f"Max difference: {metrics['max_diff']:.3f}")
    Max difference: 0.100

    """
    diff = np.abs(result1 - result2)
    return {
        "max_diff": float(np.max(diff)),
        "mean_diff": float(np.mean(diff)),
        "relative_error": float(np.max(diff / np.maximum(np.abs(result1), 1e-10))),
    }

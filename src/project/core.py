"""Core functionality and algorithms.

This module contains the main implementation of your project's core algorithms
and functions. Replace these placeholders with your actual implementation.

Examples
--------
>>> from project.core import example_function
>>> result = example_function([1, 2, 3, 4, 5])
>>> print(result)
15

"""

from __future__ import annotations

import numpy as np


def example_function(data: list | np.ndarray) -> float:
    """Compute a simple statistic from data.

    This is a placeholder function. Replace it with your actual implementation.

    Parameters
    ----------
    data : list or np.ndarray
        Input data to process

    Returns
    -------
    float
        Computed result

    Examples
    --------
    >>> from project.core import example_function
    >>> example_function([1, 2, 3, 4, 5])
    15.0

    """
    data = np.asarray(data)
    return float(np.sum(data))


def process_data(
    input_data: np.ndarray,
    parameter: float = 1.0,
) -> np.ndarray:
    """Process input data with a given parameter.

    This is a placeholder function. Replace it with your actual implementation.

    Parameters
    ----------
    input_data : np.ndarray
        Input data array
    parameter : float, default 1.0
        Processing parameter

    Returns
    -------
    np.ndarray
        Processed data

    Examples
    --------
    >>> import numpy as np
    >>> from project.core import process_data
    >>> data = np.array([1.0, 2.0, 3.0])
    >>> result = process_data(data, parameter=2.0)
    >>> print(result)
    [2. 4. 6.]

    """
    return input_data * parameter

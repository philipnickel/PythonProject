"""I/O utilities for loading and saving data.

This module provides convenient functions for saving and loading data using
the Parquet format (efficient columnar storage) with automatic fallback to
pickle format for compatibility.

Examples
--------
>>> from utils.io import save_simulation_data, load_simulation_data
>>> import pandas as pd
>>>
>>> # Save data
>>> df = pd.DataFrame({'x': [1, 2, 3], 'y': [4, 5, 6]})
>>> save_simulation_data(df, 'data/processed/results.parquet')
>>>
>>> # Load data (automatically detects format)
>>> df_loaded = load_simulation_data('data/processed', 'results')

"""

from __future__ import annotations

from pathlib import Path
from typing import Literal

import pandas as pd


def load_simulation_data(
    data_dir: Path | str,
    filename_base: str,
    prefer: Literal["parquet", "pickle"] = "parquet",
) -> pd.DataFrame:
    """Load data with automatic fallback between parquet and pickle formats.

    Attempts to load data in the preferred format first, then falls back to
    the alternative format if the preferred file doesn't exist.

    Parameters
    ----------
    data_dir : Path or str
        Directory containing the data files
    filename_base : str
        Base filename without extension (e.g., 'experiment_results')
    prefer : {'parquet', 'pickle'}, default 'parquet'
        Preferred format to try first. Parquet is recommended for larger
        datasets as it's more efficient and portable.

    Returns
    -------
    pd.DataFrame
        Loaded dataframe

    Raises
    ------
    FileNotFoundError
        If neither parquet nor pickle file exists

    Examples
    --------
    >>> from utils.io import load_simulation_data
    >>> df = load_simulation_data('data/processed', 'results')
    Loading parquet data: data/processed/results.parquet

    Notes
    -----
    Parquet format is generally preferred because:
    - More efficient storage (smaller file size)
    - Faster I/O for large datasets
    - Better cross-platform compatibility
    - Column-based storage works well with pandas

    """
    data_dir = Path(data_dir)
    parquet_path = data_dir / f"{filename_base}.parquet"
    pickle_path = data_dir / f"{filename_base}.pkl"

    if prefer == "parquet":
        primary, secondary = parquet_path, pickle_path
        primary_loader, secondary_loader = pd.read_parquet, pd.read_pickle
        primary_fmt, secondary_fmt = "parquet", "pickle"
    else:
        primary, secondary = pickle_path, parquet_path
        primary_loader, secondary_loader = pd.read_pickle, pd.read_parquet
        primary_fmt, secondary_fmt = "pickle", "parquet"

    if primary.exists():
        print(f"Loading {primary_fmt} data: {primary}")
        return primary_loader(primary)
    elif secondary.exists():
        print(
            f"{primary_fmt.capitalize()} not found; loading {secondary_fmt} data: {secondary}"
        )
        return secondary_loader(secondary)
    else:
        raise FileNotFoundError(
            f"No dataset found at {data_dir / filename_base}.{{parquet,pkl}}. "
            f"Make sure to generate/save the data first."
        )


def save_simulation_data(
    df: pd.DataFrame,
    output_path: Path | str,
    format: Literal["parquet", "pickle"] = "parquet",
) -> None:
    """Save data to disk in parquet or pickle format.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame to save
    output_path : Path or str
        Output file path (should include extension)
    format : {'parquet', 'pickle'}, default 'parquet'
        Output format. Parquet is recommended for most use cases.

    Examples
    --------
    >>> import pandas as pd
    >>> from utils.io import save_simulation_data
    >>> df = pd.DataFrame({'time': [0, 1, 2], 'value': [0.1, 0.2, 0.3]})
    >>> save_simulation_data(df, 'data/processed/results.parquet')
    Saved parquet data → data/processed/results.parquet (3, 2)

    """
    output_path = Path(output_path)

    if format == "parquet":
        df.to_parquet(output_path, index=False)
    elif format == "pickle":
        df.to_pickle(output_path)
    else:
        raise ValueError(f"Unsupported format: {format}")

    print(f"Saved {format} data → {output_path} ({df.shape})")


def ensure_output_dir(path: Path | str) -> Path:
    """Ensure output directory exists, creating it if necessary.

    Parameters
    ----------
    path : Path or str
        Directory path to create

    Returns
    -------
    Path
        The created/existing directory path

    Examples
    --------
    >>> from utils.io import ensure_output_dir
    >>> output_dir = ensure_output_dir('data/processed/experiment_1')
    >>> # Directory now exists and is ready for writing files

    """
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)
    return path

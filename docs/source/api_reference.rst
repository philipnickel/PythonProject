.. _api_reference:

=============
API Reference
=============

This page provides documentation for the template packages: ``utils`` and ``project``.

Utils Package
=============

The ``utils`` package provides reusable utilities for plotting, I/O, and formatting.
These functions are designed to work out-of-the-box and shouldn't need modification.

.. currentmodule:: utils

Plotting Utilities
------------------

Functions for setting up publication-quality plots with LaTeX styling.

.. autosummary::
   :toctree: generated
   :nosignatures:

   plotting.setup_plot_style
   plotting.get_repo_root

I/O Utilities
-------------

Functions for efficient data loading and saving using Parquet format.

.. autosummary::
   :toctree: generated
   :nosignatures:

   io.ensure_output_dir
   io.load_simulation_data
   io.save_simulation_data

Formatting Utilities
--------------------

Functions for LaTeX formatting of parameters and scientific notation.

.. autosummary::
   :toctree: generated
   :nosignatures:

   formatting.extract_metadata
   formatting.format_dt_latex
   formatting.format_parameter_range
   formatting.build_parameter_string

Project Package
===============

The ``project`` package contains your main implementation. The functions below
are placeholders - replace them with your actual implementation.

.. currentmodule:: project

Core Functions
--------------

Main algorithms and functionality.

.. autosummary::
   :toctree: generated
   :nosignatures:

   core.example_function
   core.process_data

Analysis Functions
------------------

Functions for analyzing results and computing metrics.

.. autosummary::
   :toctree: generated
   :nosignatures:

   analysis.compute_statistics
   analysis.compare_results

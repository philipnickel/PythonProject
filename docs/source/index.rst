Course Project Template
=======================

**Author:** Your Name

This is a template for scientific computing projects in Python. It provides a structured
approach to organizing code, data, documentation, and examples.

The template includes:

- **utils** package: Reusable plotting, I/O, and formatting utilities
- **project** package: Main implementation module (replace with your code)
- **Exercises**: Example workflows showing best practices
- **Documentation**: Auto-generated API docs and example galleries

Contents
--------

:doc:`exercise_gallery/index`
   Gallery of example workflows demonstrating plotting, data I/O, and analysis patterns.
:doc:`api_reference`
   Complete API reference for the ``utils`` and ``project`` packages.

.. toctree::
   :maxdepth: 1
   :hidden:
   :caption: Exercises

   exercise_gallery/index

.. toctree::
   :maxdepth: 1
   :hidden:
   :caption: Reference

   api_reference

Installation
------------

The package requires Python 3.12+ and uses ``uv`` for dependency management::

    curl -LsSf https://astral.sh/uv/install.sh | sh
    uv sync


# Data Directory

This directory stores data generated and used by your project.

## Structure

- **raw/**: Original, unprocessed data (input files, measurements, etc.)
- **processed/**: Cleaned, transformed, or analyzed data ready for visualization

## Git Tracking

By default (see `.gitignore`):
- `raw/` is **ignored** (large input files shouldn't be tracked)
- `processed/` is **tracked** (allows ReadTheDocs to build documentation with data)

Adjust the `.gitignore` settings based on your project's needs.

## File Formats

The template's I/O utilities (`utils.io`) support:
- **Parquet** (`.parquet`): Recommended for most use cases (fast, efficient, portable)
- **Pickle** (`.pkl`): Python-specific serialization (less portable)

Use Parquet unless you have Python-specific objects that can't be stored otherwise.

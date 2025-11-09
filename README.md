# Python Project Template for Scientific Computing

A structured template for scientific computing projects in Python with built-in utilities, documentation generation, and example workflows.

## Features

- **🏗️ Modern Python Packaging**: Uses `src` layout with `pyproject.toml` and `uv` for dependency management
- **📊 Publication-Quality Plots**: LaTeX-compatible matplotlib styling out of the box
- **💾 Efficient Data I/O**: Parquet-based storage for fast, portable data handling
- **📚 Auto-Generated Documentation**: Sphinx setup with API docs and example galleries
- **✅ Quality Tools**: Pre-configured ruff (linting), pytest (testing), and more
- **🎓 Educational Examples**: Complete workflow demonstrations for common tasks

## Quick Start

### 1. Install Dependencies

The project uses [uv](https://github.com/astral-sh/uv) for fast, reliable dependency management:

```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install project dependencies
uv sync
```

### 2. Explore the Examples

Run the example scripts to see the template in action:

```bash
# Activate the virtual environment
source .venv/bin/activate  # Linux/Mac
# or: .venv\Scripts\activate  # Windows

# Run example workflows
python Exercises/example_01_plotting/plot_basic_visualization.py
python Exercises/example_02_data_io/plot_data_workflow.py
```

### 3. Build Documentation

Generate beautiful documentation with Sphinx:

```bash
cd docs
make html
open build/html/index.html  # Mac
# or: xdg-open build/html/index.html  # Linux
```

## Project Structure

```
PythonProject/
├── src/
│   ├── utils/                    # Reusable utilities (plotting, I/O, formatting)
│   │   ├── plotting.py          # LaTeX-compatible plot styling
│   │   ├── io.py                # Parquet data loading/saving
│   │   ├── formatting.py        # LaTeX formatting helpers
│   │   └── styles/              # Matplotlib style files
│   │
│   └── project/                  # Your main implementation goes here
│       ├── core.py              # Core algorithms and functions
│       └── analysis.py          # Analysis and metrics
│
├── Exercises/                    # Example workflows and exercises
│   ├── example_01_plotting/     # Plotting examples
│   └── example_02_data_io/      # Data I/O workflow example
│
├── data/
│   ├── raw/                     # Raw input data (gitignored)
│   └── processed/               # Processed data (tracked for docs)
│
├── figures/                      # Generated figures (gitignored)
├── docs/                        # Sphinx documentation
└── pyproject.toml               # Project configuration
```

## Using the Template

### For Your Course Project

1. **Keep the `utils/` package as-is** - It provides helpful utilities
2. **Replace `project/` with your implementation** - This is your main codebase
3. **Add your exercises** - Put them in `Exercises/` following the example pattern
4. **Customize metadata** - Update `pyproject.toml` with your name and project details

### Key Workflows

#### Creating Publication-Quality Plots

```python
from utils import plotting
import matplotlib.pyplot as plt

# Apply the LaTeX-compatible style
plotting.setup_plot_style()

# Your plots now have publication-quality styling
plt.plot([1, 2, 3], [1, 4, 9])
plt.xlabel(r'$x$')
plt.ylabel(r'$y = x^2$')
plt.savefig('figure.pdf', dpi=300)
```

#### Saving and Loading Data

```python
from utils.io import save_simulation_data, load_simulation_data
import pandas as pd

# Save data
df = pd.DataFrame({'time': [0, 1, 2], 'value': [0.1, 0.2, 0.3]})
save_simulation_data(df, 'data/processed/results.parquet')

# Load data
df = load_simulation_data('data/processed', 'results')
```

#### Formatting Parameters for Plots

```python
from utils import formatting

# Format scientific notation for LaTeX
dt_str = formatting.format_dt_latex(0.001)  # → "1.00 \times 10^{-3}"

# Build parameter strings for titles
params = {'N': 128, 'dt': 0.001}
title = formatting.build_parameter_string(params)
# → "$N = 128$, $dt = 1.00 \times 10^{-3}$"
```

## Development

### Running Tests

```bash
uv run pytest
```

### Linting and Formatting

```bash
uv run ruff check .       # Check for issues
uv run ruff format .      # Format code
```

### Building Documentation Locally

```bash
cd docs
make clean && make html
```

## Documentation Deployment

The template is configured for [ReadTheDocs](https://readthedocs.org/):

1. Push your repository to GitHub
2. Import the project on ReadTheDocs
3. Documentation builds automatically from `.readthedocs.yaml`

## Dependencies

**Core Runtime:**
- numpy, scipy - Scientific computing
- matplotlib, seaborn - Visualization
- pandas, pyarrow - Data handling

**Documentation:**
- sphinx, pydata-sphinx-theme - Doc generation
- sphinx-gallery - Example gallery from Python scripts

**Development:**
- ruff - Fast linting and formatting
- pytest - Testing framework

See `pyproject.toml` for complete list and version constraints.

## Customization

### Change Project Name

Update these files:
- `pyproject.toml`: Change `name` field
- `docs/source/conf.py`: Update `project`, `author`, `copyright`
- `docs/source/index.rst`: Update title and description

### Adjust Dependencies

Edit `pyproject.toml` dependencies section, then:

```bash
uv sync
```

### Modify Plot Style

Edit `src/utils/styles/ana.mplstyle` to customize:
- Figure sizes and DPI
- Font sizes and families
- Grid and axis styling
- Colors and line widths

## Tips for Course Use

1. **Start with the examples** - Run and understand them before writing your own code
2. **Use the utilities** - They handle common tasks (plotting, I/O) so you can focus on algorithms
3. **Document as you go** - Add docstrings to your functions (examples in `project/`)
4. **Save intermediate results** - Use Parquet to save expensive computations
5. **Version control** - Commit regularly with meaningful messages

## License

MIT License - Feel free to use this template for any purpose.

## Support

If you encounter issues:
1. Check the example scripts in `Exercises/`
2. Review the API documentation in `docs/`
3. Verify your environment with `uv sync`

---

**Template created for scientific computing courses. Adapt it to your needs!**

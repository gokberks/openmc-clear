# openmc-clear

A small CLI utility that deletes **OpenMC-generated output files** from a run directory, so you can quickly clean up after test runs without removing your input files.

## Installation

```bash
pip install -e .
```

> Requires Python ≥ 3.8. No extra dependencies.

## Usage

```
openmc-clear [options]
```

| Flag | Short | Description |
|------|-------|-------------|
| *(none)* | | **Dry run** — list matching files without deleting |
| `--delete` | `-d` | Actually delete the files |
| `--force` | `-f` | Skip the confirmation prompt |
| `--dir DIR` | | Target a specific directory (default: current directory) |
| `--depletion` | | Also include `depletion_results.h5` |
| `--xml` | | Also include OpenMC XML input files |
| `--all` | | Include everything above |

### Examples

```bash
# Preview what would be deleted in the current directory
openmc-clear

# Delete output files with a confirmation prompt
openmc-clear -d

# Delete without prompting (useful in scripts)
openmc-clear -d -f

# Also clean up the depletion results
openmc-clear -d --depletion

# Clean everything (outputs + depletion + XML inputs)
openmc-clear -d --all

# Target a specific run directory
openmc-clear -d --dir /path/to/run
```

## Files deleted by default

| Pattern | Description |
|---------|-------------|
| `statepoint.*.h5` | Statepoint files |
| `summary.h5` | Geometry/material summary |
| `tallies.out` | ASCII tally output |
| `particle_restart.*.h5` | Particle restart files |
| `source.*.h5` | Source files |
| `track_*.h5` | Particle track files |
| `openmc_simulation_n*.h5` | Depletion transport files |

With `--depletion`: also `depletion_results.h5`

With `--xml`: also `geometry.xml`, `materials.xml`, `settings.xml`, `tallies.xml`, `plots.xml`

## License

MIT

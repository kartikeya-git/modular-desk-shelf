# Setup: runtimes, libraries and tools

There are two separate sets of files, and they need different things.

## The current design (`design/`)

Nothing to install. These are text files in the Partdown CAD language, made in the **3D Builds** artifact on claude.ai. Open the design there to view it, change a size, run the strength tests, or download print files (**Build it**, then **Download: Filament print**, as 3MF, STL or STEP).

- The [live design](https://claude.ai/artifact/V7AaEAKfXrHrZLTSQmBT8z) is private to its owner unless they share it.
- `design/` is a copy of version `1798132617-972f`, saved on 24 December 2026. It doesn't update itself.
- `main.asm.txt` is the whole design. Each part's adjustable sizes are the `param` lines near the top of its file.
- To print, you also need a slicer that opens 3MF files, such as Bambu Studio, OrcaSlicer or PrusaSlicer.

## The first version (`src/`, `sim/`, `exports/`)

Kept for reference; its parts are out of date.

| Needs | Version used | For |
|---|---|---|
| [Python](https://www.python.org/) | 3.12 | `src/` |
| [uv](https://docs.astral.sh/uv/) | 0.13.9 | Installing the Python packages |
| [Node.js](https://nodejs.org/) | 26.13.1, with npm 12.2.2 | `sim/` |
| [Blender](https://www.blender.org/) | 5.3 | Optional: only the `src/render_*.py` pictures |

| Library | Version | For |
|---|---|---|
| build123d | 0.14.0 | Exact CAD models |
| numpy | 2.5.5 | Calculations |
| trimesh | 5.2.3 | Checking the exported meshes |
| jolt-physics | 1.1.2 | Fit and drop simulations |

[`requirements.txt`](../requirements.txt) lists the three Python libraries used directly. [`requirements-lock.txt`](../requirements-lock.txt) pins every package they bring in. [`package-lock.json`](../package-lock.json) does the same for Node.js. The installed packages themselves aren't in the repo, because the commands below download the same versions.

### Install

From the repo's top folder, in PowerShell:

```powershell
uv venv --python 3.12
uv pip install -r requirements-lock.txt
npm ci
```

The lock file was made on Windows. If it fails on another system, use `requirements.txt` instead.

### Run

```powershell
.venv\Scripts\python.exe src\build_all.py    # rebuild the old legs and cover into exports/
.venv\Scripts\python.exe src\check.py        # wall thickness and overhangs
.venv\Scripts\python.exe src\check_fit.py    # cover-to-dowel gaps
node sim\sim_cover.mjs 24 my_test            # drop the cover onto the dowels 24 times
node sim\sim_tray.mjs 30 nominal             # slide the tray in 30 times
node sim\sim_dowel_socket.mjs                # push dowels into a socket; takes over a minute
```

`build_all.py` overwrites files in `exports/`, and the simulations write to `sim/results/`. Their results are about the old parts only.

Checked on 24 December 2026 in a fresh copy on Windows 11: both installs, `check.py`, `check_fit.py`, `build_cover.py`, `sim_cover.mjs` and `sim_tray.mjs` ran to the end. `sim_dowel_socket.mjs` started and gave results, but was stopped after a minute. `build_all.py` and the Blender pictures weren't rerun.

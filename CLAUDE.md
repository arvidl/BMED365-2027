# BMED365-2027 – rules for AI coding agents

Course material (Jupyter notebooks, slides, READMEs) for BMED365 at the University of Bergen, Spring 2027. This is not a Python package.

The repo is developed on two machines (a MacBook Pro M4 Max and a Dell Precision with an NVIDIA RTX A5000 running Ubuntu) and by more than one AI coding agent (Claude Code, Google Antigravity, Cursor, and OpenAI Codex). Git is the only thing that keeps them in sync, so the rules below matter.

## The repo is public

- https://github.com/arvidl/BMED365-2027 is public. Everything pushed is visible to students immediately and should be treated as permanently public.
- Never commit secrets, API keys, exam questions, unreleased solutions, or data that cannot be shared (e.g. patient images).
- API keys live in `.env` (git-ignored), never in notebooks or code.

## Branches and syncing

- Work directly on `main` for routine edits and verified updates (`main` is what students and the "Open in Colab" badges see).
- Use a short-lived branch (e.g. `wip/<topic>`) only for multi-step work-in-progress that should not be live for students yet, and merge it into `main` when ready.
- Run `git pull` before starting work. The other machine or another agent may have pushed.
- Commit and push only when the user asks. Show the diff summary before pushing.
- Include the appropriate `Co-authored-by:` trailer on commits authored with an AI agent (only for the agent that actually participated in that commit):
  - Claude Code (Anthropic): `Co-authored-by: Claude <noreply@anthropic.com>`
  - Google Antigravity (Google): `Co-authored-by: Google Antigravity <noreply@antigravity.google>`
  - Cursor (Anysphere): `Co-authored-by: Cursor <cursoragent@cursor.com>`
  - Codex (OpenAI): `Co-authored-by: Codex <noreply@openai.com>`
- Never force-push or rewrite history unless the user explicitly asks.
- Assume another agent may be editing this working tree. If files change unexpectedly, stop and tell the user rather than overwriting.

## Notebooks

- Running a notebook rewrites its outputs, execution counts and metadata. Do not commit a notebook that was only run as a test; discard the changes with `git restore <notebook>`.
- To test a notebook without touching it, execute it into a directory outside the repo:
  `uv run jupyter nbconvert --to notebook --execute <nb>.ipynb --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.kernel_manager_class=jupyter_client.manager.KernelManager --output-dir <scratch dir>`
  Use the synchronous `KernelManager` to avoid a macOS `AsyncKernelManager` / `pyzmq` 27.3 missed-wakeup bug in `nbclient` 0.11.0 where a completed cell can stall for the full cell `timeout` before reading an already-delivered `execute_reply`. Do not use `--ExecutePreprocessor.store_widget_state=False` with `nbclient` 0.11.0 (it raises `KeyError` on `ipywidgets.Output()`).
- Commit changed outputs only when updating them is the purpose of the change.
- Keep each notebook's `kernelspec` as `"name": "python3"` and a `display_name` that matches the local uv kernel: `bmed365-2027` for the root environment, `Python (BMED365 - PyCaret)`, `BMED365IMC`, or `Python (BMED365 - MLX Bio)` for the three separate environments. Colab only knows `python3`. Selecting a kernel in Cursor rewrites `name` to that kernel (for example `bmed365-2027` or `.venv`); do not commit that rewrite. Restore `name` to `python3` before committing.
- Many notebooks contain large embedded images. Do not print or read whole notebooks into context; search for the specific cell.
- When editing notebook text, change only the lines involved. Do not reformat or re-serialize the JSON.

## Large files

- GitHub rejects files over 100 MB. Avoid committing saved `nilearn` `view_img_on_surf` HTML outputs (each embeds a ~75 MB 3D surface iframe) and check notebook sizes before committing.
- Do not add new files over 50 MB. Datasets and model weights should be downloaded at runtime and listed in `.gitignore`.
- The repo is already over 1 GB. Do not add bulk data.

## Python environment (uv)

- The environment is defined by `pyproject.toml` and `uv.lock`, with Python 3.12. Set it up with `uv sync`.
- Run things with `uv run ...` (e.g. `uv run jupyter lab`, `uv run python script.py`).
- Never `pip install` or `conda install` into `.venv`. Add packages with `uv add <package>` and commit `pyproject.toml` and `uv.lock` together.
- The lockfile must keep resolving for macOS Apple Silicon, Linux (CUDA) and Intel Macs. Intel Macs are pinned to older torch/TensorFlow through platform markers in `pyproject.toml`; do not remove those markers.
- `.venv/` and the Jupyter kernel are per machine and not in git. Register the kernel once per machine:
  `uv run python -m ipykernel install --user --name bmed365-2027`
- Three sub-projects keep their own separate `uv` environments (`pyproject.toml` + `uv.lock`) and are not part of the root `uv` environment. Register each kernel once per machine, from that folder:
  - PyCaret (`Lab0-ML/pycaret-env`): `uv run python -m ipykernel install --user --name pycaret-bmed365 --display-name "Python (BMED365 - PyCaret)"`
  - IMC (`Lab4-Comp-Imag/IMC-example`): `uv run python -m ipykernel install --user --name bmed365imc --display-name "BMED365IMC"`
  - MLX (`Lab5-Comp-Mod/MLX-Bio-Qwen`): `uv run python -m ipykernel install --user --name mlx-bio --display-name "Python (BMED365 - MLX Bio)"`

## Platforms

- Students run the notebooks either locally (macOS Apple Silicon or Linux, see `README.md`) or in Google Colab. Code must work in both.
- Pick the device at runtime (CUDA, then MPS, then CPU). Do not hard-code one.
- Do not hard-code absolute or machine-specific paths.
- The development machines have 128 GB RAM. A free Colab session has about 12 GB RAM and a 16 GB T4 GPU, so a notebook that runs locally can still fail in Colab. Keep memory use modest and say when something has not been tested in Colab.
- Links and Colab badges use `https://github.com/arvidl/BMED365-2027/blob/main/...`.

## Writing

- Course material is in English and written for biomedicine students, many with little programming experience. Explain steps plainly.
- Update the relevant lab `README.md` when notebooks are added, renamed or removed.

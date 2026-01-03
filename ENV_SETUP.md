Conda environment and OpenUSD setup

1. Create and activate the environment:

```bash
conda create -n openusd python=3.10 -y
conda activate openusd
```

2. Install OpenUSD/PXR bindings (conda-forge if available) and project requirements:

```bash
conda install -c conda-forge usd-core -y || true
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

3. Verify installation:

```bash
python -c "import pxr; print('pxr OK', getattr(pxr,'__version__', 'unknown'))"
python -c "from helpers.usd_helpers import get_stage_or_create, delete_local_assets; print('helpers OK')"
```

Notes:
- `usd-core` may not be available on all platforms via `conda-forge`; pip wheels may be used instead (see `requirements.txt`).
- If conda prompts for Terms of Service, run `conda tos accept --override-channels --channel https://repo.anaconda.com/pkgs/main`.

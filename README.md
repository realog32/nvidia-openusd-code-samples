# OpenUSD Snippets — Curated Learn OpenUSD Examples

This repository collects short OpenUSD (USD) Python code snippets and example stages curated from NVIDIA's "Learn OpenUSD" learning path for personal learning and experimentation.

## Contents
- Notebooks demonstrating OpenUSD-based concepts and 3D workflows.
- `__assets__/` folders containing files used by the notebooks.

## Requirements
- Python 3.8+ and OpenUSD/Pixar USD Python bindings (the `pxr` module).

Note: Installing the USD Python bindings depends on your platform; consult the OpenUSD or Pixar USD installation docs for the recommended method for your OS.

## Usage
1. Create a Python environment and install any dependencies. See `ENV_SETUP.md` for a recommended conda-based setup and verification commands.
2. Open the notebooks with Jupyter, VS Code, or another compatible editor.
3. Run cells that use the `pxr`/`Usd` APIs after you have the USD Python bindings installed.

Note: This repository currently contains working examples only in the `foundations/` folder. Future additions will introduce more top-level folders (for example `pipeline/`, `examples/`, `tools/`) each containing their own `__assets__/` subfolder for related USD files and staged content.

## Project structure
- `foundations/*.ipynb` — Foundational context notebooks
- `*/__assets__/` — Tempory asset files/staged content

## License & Credits
This repository is licensed under the Apache License 2.0 (see LICENSE). The notebooks contain curated snippets adapted from NVIDIA's Learn OpenUSD learning path — please consult NVIDIA's originals and licenses for the definitive source and license terms.

## Contributing
Contributions and fixes are welcome. See `CONTRIBUTING.md` for guidelines.

## Contact
If you have questions about the repository contents, open an issue or submit a PR.

# Evaluation result replay with dlt

Model-evaluation batches sometimes get retried, and labels sometimes get corrected after the first load. This example uses dlt's merge disposition and a synthetic sample ID to keep one current result per sample. When a reviewer adds a field, the older row shows NULL for that field.

## Run locally

Use Python 3.12 or 3.13. Create a fresh virtual environment with `python -m venv .venv` and activate it. On Windows PowerShell run `.venv\Scripts\Activate.ps1`. On macOS or Linux run `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python demo.py
python -m unittest -v
```

Expected output:

```text
initial: [('a', False), ('b', True)]
replayed: [('a', False), ('b', True)]
corrected: [('a', True, True), ('b', True, None)]
```

Each run uses synthetic rows and a temporary local DuckDB database. No credentials, external API requests, or cloud resources are needed after installation. The merge assumes that input arrives in revision order. If batches can arrive out of order, reject stale revisions upstream or incorporate a version-aware merge before using this for production. A multi-model dataset would also need a key that includes the model or run identifier.

# SLM Cost and Latency Research

A small Python project for exploring customer-support ticket datasets and measuring the latency and memory use of the local Llama 3.2 model through Ollama.

## Project contents

- `datasets/` - fictional support-ticket examples and the prepared benchmark CSV.
- `results/` - example latency, resource, and detailed timing results.
- `src/` - scripts for dataset generation, validation, analysis, Ollama connectivity, and measurements.

## Requirements

- Python 3.10 or later
- [Ollama](https://ollama.com/) installed and running locally
- The `llama3.2` model available in Ollama

## Setup (Windows PowerShell)

From the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
ollama pull llama3.2
```

If PowerShell prevents virtual-environment activation, either allow scripts for the current terminal with `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, or use the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Ollama must be running before running the model test or measurement scripts. On systems where Ollama is not already running as a background service, start it in a separate terminal with `ollama serve`.

## Run the scripts

Run commands from the project root so the relative dataset and result paths resolve correctly.

Validate the expanded dataset:

```powershell
python src\validate_dataset.py
```

Generate the expanded dataset and benchmark CSV:

```powershell
python src\generate_dataset.py
python src\prepare_benchmark.py
```

Analyze the original support-ticket dataset:

```powershell
python src\dataset_analysis.py
```

Check the local Ollama connection:

```powershell
python src\test_ollama.py
```

Run the latency and resource experiments:

```powershell
python src\measure_latency.py
python src\measure_resources.py
```

The measurement scripts call the local `llama3.2` model five times and write CSV output under `results/`. Results depend on the machine, model, and Ollama runtime; the checked-in CSVs are example measurements, not guaranteed performance targets.

## Notes

- The included support tickets are fictional examples and should not be replaced with real customer data without appropriate authorization and privacy review.
- Resource monitoring in `measure_resources.py` looks for the Windows process `llama-server.exe`; the reported memory value may not represent every Ollama installation or operating system.
- The scripts use relative paths and are intended to be run from the project root.

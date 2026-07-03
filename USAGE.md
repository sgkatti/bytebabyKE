# ByteBabyLabs Knowledge Engine (BKE) Usage

## Overview

ByteBabyLabs Knowledge Engine converts vendor-specific network telemetry into canonical vendor-independent JSON objects.

This first version supports:

- Vendor: Nokia 1830 PSS
- Input: CSV and Excel files
- Output: Canonical JSON objects
- Technology: Optical

## Install

```bash
cd /workspaces/bytebabyKE
python -m pip install -e .[dev]
```

## CLI Usage

Run the application using the module entrypoint. Required flags are `--input`, `--output`, `--vendor` and `--technology`.

```bash
python -m bke --input /path/to/input.csv \
  --output /path/to/output.json \
  --vendor nokia --technology optical [--verbose]
```

### CLI Options

- `--input`: Path to the source CSV or XLSX file
- `--output`: Path to the output JSON file
- `--vendor nokia`: Vendor identifier; currently only `nokia` is supported
- `--technology optical`: Technology domain; currently only `optical` is supported
- `--verbose`: Enable more detailed logging

## Example (run against the included synthetic PM sample)

```bash
python -m bke \
  --input ./synthetic_samples/nokia_pss_optical_pm.csv \
  --output ./output/canonical_metrics.json \
  --vendor nokia \
  --technology optical \
  --verbose
```

The output file will contain JSON objects with fields such as:

- `metric`
- `value`
- `unit`
- `vendor`
- `confidence`
- `source`
- `timestamp`
- `location`

## Testing

Run the unit tests with:

```bash
pytest -q
```

## Architecture Notes

- `bke/cli`: Command-line entry point only
- `bke/core`: Pipeline orchestration
- `bke/reader`: CSV/XLSX reader implementation
- `bke/detector`: Schema detection and analysis
- `bke/mapper`: Canonical mapping logic
- `bke/normalization`: Metric tokenization and classification
- `bke/knowledge`: Canonical metric catalog
- `bke/validator`: Validation rules for output objects
- `bke/exporters`: JSON export logic
- `bke/plugins`: Vendor/technology adapters for extensibility

## Future Extension

To add a new vendor or technology, implement a new plugin adapter under `bke/plugins` and wire it into the pipeline.

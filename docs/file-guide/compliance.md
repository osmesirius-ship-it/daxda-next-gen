# File guide: compliance

Compliance templates and tooling.

Descriptions come from each file's own title, docstring or comment where it has one, otherwise from its type or contents. They report what a file says about itself; no claim in them has been verified.

[Back to the repository guide](../REPOSITORY_GUIDE.md)

## compliance

| File | Description |
|---|---|
| [TRACEABILITY_MATRIX.md](../../compliance/TRACEABILITY_MATRIX.md) | Requirements Traceability Matrix (template) |
| [add_disclaimers.py](../../compliance/add_disclaimers.py) | Idempotently prepend a non-clinical disclaimer banner to clinical-looking markdown docs. |
| [install_hook.sh](../../compliance/install_hook.sh) | Installs a git pre-commit hook running the PHI scan on staged files (requires git init). |
| [make_sbom.py](../../compliance/make_sbom.py) | Minimal CycloneDX 1.5 SBOM from installed Python packages + declared requirements/package.json files. |
| [phi_scan.py](../../compliance/phi_scan.py) | Heuristic PHI/secret scanner (no deps). Usage: phi_scan.py [paths...]; exit 1 on findings. |
| [sbom.cdx.json](../../compliance/sbom.cdx.json) | JSON data with keys: bomFormat, specVersion, version, metadata, components |

# Changelog

## [Unreleased]

### Added
- FastAPI ingest + normalization worker on Postgres (compose demo verified locally).
- Kubernetes manifests (postgres/api/worker, Kustomize).
- Terraform Azure module (validate in CI; no apply claimed).
- CI: GitHub Actions + local GitLab (python tests, compose smoke, terraform validate).
- kind demo verified locally 2026-12-29 (see docs/demo/kind-demo.md; `make kind-demo`).

### Fixed
- wait_for_db retry (15x2s) in api/worker startup for DB readiness races.

### Planned
- Azure apply within free credit followed by destroy.

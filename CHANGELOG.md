# Changelog

## [Unreleased]

### Added
- FastAPI ingest + normalization worker on Postgres (compose demo verified locally).
- Kubernetes manifests (postgres/api/worker, Kustomize).
- Terraform Azure module (validate in CI; no apply claimed).
- CI: GitHub Actions + local GitLab (python tests, compose smoke, terraform validate).

### Planned
- kind apply demo, Azure apply within free credit followed by destroy.

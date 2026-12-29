# platform-doc-processing

Plattform für die Verarbeitung eingehender Dokumente: Ingest-API nimmt Dokumente entgegen,
ein Worker normalisiert sie (Whitespace, Slug, Wortzahl) und speichert das Ergebnis in Postgres.
Lokal per Docker Compose demonstriert; Kubernetes-Manifeste liegen bei, Terraform-Azure-Modul
validiert per `validate` (kein behauptetes Prod-Deployment).

## Schnellstart (lokal)

```bash
make smoke   # baut api+worker+postgres, sendet ein Testdokument, prüft die Normalisierung
make down
```

Oder manuell: `curl -fs localhost:18080/health`, dann `curl -fs -X POST http://127.0.0.1:18080/documents -H 'Content-Type: application/json' -d '{"title":"Invoice 2026-001","content":"Hello World"}'`,
danach `GET /documents/1` zeigt `status: done` mit `slug` und `word_count`.

## Umgesetzt (verifiziert 2026-12-29)

- FastAPI-Ingest (`POST /documents`, `GET /documents/{id}`, `/health`), Worker mit `SKIP LOCKED`-Polling.
- Compose-Demo Ende-zu-Ende lokal geprüft (pending -> done).
- Terraform Azure (ACR, Storage, PostgreSQL Flexible) — `fmt` + `init -backend=false` + `validate` grün (lokal und in CI); kein Apply behauptet.
- CI grün (2026-12-29): GitHub Actions Runs 52562845433/52564003833 und lokales GitLab Pipeline 15 auf Jetson (python-tests, compose-smoke, terraform-validate).
- k8s-Manifeste (`k8s/`, Kustomize) im kind-Cluster angewendet und geprüft (2026-12-29): alle Deployments rolled out, Smoke über Port-Forward pending -> done (siehe `docs/demo/kind-demo.md`).

## Geplant

- Azure-Apply nur im Free-Kredit-Fenster (30 Tage/$200) mit anschließendem Destroy.

---

## English (additional)

Document-processing platform: ingest API -> queue (Postgres table) -> Python normalization workers -> Postgres.
Local Docker Compose demo verified end-to-end; Terraform Azure module validated (fmt/init/validate);
Kubernetes manifests applied and verified on a local kind cluster (2026-12-29, see docs/demo/kind-demo.md). No production Azure deployment is claimed.

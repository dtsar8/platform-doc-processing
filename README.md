# platform-doc-processing

Status: geplant (Skelett, erster Commit).

Ökosystem für Dokumentenverarbeitung: Ingest-API -> Warteschlange -> Python-Normalisierungs-Worker -> Postgres.

Lokale Demo auf kind/k3d mit Helm-Charts; Terraform Azure-Modul wird in CI mit validate/plan geprüft. Keine Prod-Bereitstellung in Azure wird behauptet.

Nacheiskriterien für v1: lokale kind-Demo (Upload -> normalisierter Datensatz), Contract-Tests in CI, Helm-Lint/Template, terraform fmt/validate.

Das Demo beginnt mit simulierten Knoten in Docker; echte Raspberry-Pi-Knoten folgen später.

---

## English (additional)

Status: planned (skeleton, first commit). See the German section above for scope and evidence criteria; the English summary follows the same structure (scope, CI stages, evidence criteria before any v1 claim).

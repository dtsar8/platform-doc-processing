# kind-Demo (Transkript, 2026-12-29)

Lokal verifiziert (kind v0.24.0, Kubernetes v1.31.0, Docker): derselbe Ablauf ist als
`make kind-demo` im Makefile hinterlegt (idempotenter Cluster-Create, Port-Forward mit
Trap-Kill, Polling auf `status=done`); Aufräumen mit `make kind-down`.

Kurzfassung der manuellen Schritte:

```bash
kind get clusters | grep -qx doc-processing || kind create cluster --name doc-processing --wait 180s
kubectl config use-context kind-doc-processing
docker build -f Dockerfile.api    -t doc-processing-api:latest .
docker build -f Dockerfile.worker -t doc-processing-worker:latest .
kind load docker-image doc-processing-api:latest doc-processing-worker:latest --name doc-processing
kubectl apply -k k8s/
kubectl rollout status deployment/postgres -n doc-processing --timeout=180s
kubectl rollout status deployment/api -n doc-processing --timeout=180s
kubectl rollout status deployment/worker -n doc-processing --timeout=120s
kubectl port-forward -n doc-processing svc/api 18080:8000 & PF=$!
trap "kill $PF" EXIT
curl -fs localhost:18080/health
# {"status":"ok"}
curl -fs -X POST localhost:18080/documents -H 'Content-Type: application/json' \
  -d '{"title":"Kind Demo Invoice","content":"Kind Cluster Works"}'
# {"id":1,"status":"pending"}
for i in 1 2 3 4 5 6 7 8 9 10; do out=$(curl -fs localhost:18080/documents/1); echo "$out" | grep -q '"status":"done"' && echo "$out" && break; sleep 2; done
# {"id":1,"title":"Kind Demo Invoice","normalized_text":"Kind Cluster Works","slug":"kind-demo-invoice","word_count":3,"status":"done"}
kubectl logs -n doc-processing -l app=worker --tail=3
# worker started / normalized document 1 slug=kind-demo-invoice
kill $PF
kind delete cluster --name doc-processing
```

Hinweis: Demo-Zugangsdaten in `k8s/secret.yaml` sind lokale Laborwerte
(`docs-dev-only`), keine Produktivgeheimnisse.

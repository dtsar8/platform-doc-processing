#!/usr/bin/env bash
set -euo pipefail

kind get clusters | grep -qx doc-processing || kind create cluster --name doc-processing --wait 180s
kubectl config use-context kind-doc-processing
docker build -f Dockerfile.api -t doc-processing-api:latest .
docker build -f Dockerfile.worker -t doc-processing-worker:latest .
kind load docker-image doc-processing-api:latest doc-processing-worker:latest --name doc-processing
kubectl apply -k k8s/
kubectl rollout status deployment/postgres -n doc-processing --timeout=180s
kubectl rollout status deployment/api -n doc-processing --timeout=180s
kubectl rollout status deployment/worker -n doc-processing --timeout=120s

kubectl port-forward -n doc-processing svc/api 18080:8000 &
PF=$!
trap "kill $PF" EXIT
sleep 3
curl -fs http://127.0.0.1:18080/health
echo
resp=$(curl -fs -X POST http://127.0.0.1:18080/documents \
  -H 'Content-Type: application/json' \
  -d '{"title":"Kind Demo Invoice","content":"Kind Cluster Works"}')
echo "$resp"
doc_id=$(echo "$resp" | sed -n 's/.*"id":\([0-9]*\).*/\1/p')
test -n "$doc_id"
for i in $(seq 1 10); do
  out=$(curl -fs "http://127.0.0.1:18080/documents/$doc_id")
  if echo "$out" | grep -q '"status":"done"'; then
    echo "$out"
    exit 0
  fi
  sleep 2
done
echo "document not normalized in time" >&2
exit 1

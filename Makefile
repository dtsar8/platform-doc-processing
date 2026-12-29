.PHONY: test smoke terraform-validate down kind-demo kind-down

test:
	pip install -e ".[dev]"
	pytest -q tests/

smoke:
	docker compose up -d --build
	@sleep 8
	curl -fs http://127.0.0.1:18080/health
	curl -fs -X POST http://127.0.0.1:18080/documents -H 'Content-Type: application/json' -d '{"title":"CI Smoke","content":"Hello   World"}'
	@for i in 1 2 3 4 5 6 7 8 9 10; do \
	  out=$$(curl -fs http://127.0.0.1:18080/documents/1); \
	  echo "$$out" | grep -q '"status":"done"' && echo "$$out" && exit 0; \
	  sleep 2; \
	done; echo "document not normalized in time"; exit 1

terraform-validate:
	cd terraform/azure && terraform fmt -check && terraform init -backend=false -input=false && terraform validate

down:
	docker compose down -v

kind-demo:
	bash scripts/kind-demo.sh

kind-down:
	kind delete cluster --name doc-processing

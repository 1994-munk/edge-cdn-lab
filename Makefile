.PHONY: up down deploy smoke flows lint

up:
	docker compose up -d --build

down:
	docker compose down -v

deploy:
	cd ansible && ansible-playbook site.yml

smoke:
	./tests/smoke.sh
	./tests/regression_cache_headers.sh

flows:
	docker logs -f edge-iad 2>&1 | grep -E '^\{' | python scripts/flow_export.py

lint:
	cd ansible && ansible-lint .
	nginx -t -c $$(pwd)/nginx/nginx.conf || true

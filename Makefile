.PHONY: install dev serve test lint build-docker

install:
	pip install -e ".[full]"

dev:
	pip install -e ".[full]"

serve:
	harnesskit serve --host 0.0.0.0 --port 8000

doctor:
	harnesskit doctor

test:
	python -m pytest tests/ -q

lint:
	python -m compileall harnesskit -q

build-docker:
	docker build -t harnesskit:latest .

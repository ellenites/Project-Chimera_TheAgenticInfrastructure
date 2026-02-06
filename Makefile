setup:
	pip install uv
	uv pip install pytest pydantic mcp

test:
	pytest tests/

build:
	docker build -t chimera-factory .
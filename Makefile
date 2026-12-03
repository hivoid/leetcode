.PHONY: test test-python test-go

test: test-python test-go

test-python:
	cd py && uv run pytest -v

test-go:
	cd go && go test ./...

clean:
	cd py && rm -rf .venv __pycache__ .pytest_cache
	cd go && go clean

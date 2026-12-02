.PHONY: test test-python test-go

test: test-python test-go

test-python:
	cd py && uv run pytest -v

test-go:
	cd go && go test ./...

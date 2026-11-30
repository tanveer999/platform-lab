.PHONY: lint test shellcheck all

lint:
	ruff check .
	ruff format --check .

test:
	pytest --cov=platform_lab --cov-report=term-missing

shellcheck:
	@files=$$(find scripts -name '*.sh'); \
	if [ -n "$$files" ]; then shellcheck $$files; else echo "no scripts yet"; fi

all: lint shellcheck test

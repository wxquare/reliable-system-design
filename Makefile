PYTHON = python3
MDBOOK ?= $(shell command -v mdbook 2>/dev/null || echo .agents/work/bin/mdbook)
.PHONY: check test build serve integration
check:
	$(PYTHON) -I tools/check_book.py
	$(PYTHON) -I tools/verify_examples.py
	$(PYTHON) -I tools/verify_configuration.py

test:
	$(PYTHON) -I -m unittest discover -s tests -v

build:
	$(MDBOOK) build
	$(PYTHON) -I tools/check_links.py

serve:
	$(MDBOOK) serve

integration:
	$(PYTHON) -I tools/verify_examples.py --integration

.PHONY: publish
publish:
	$(PYTHON) tools/publish_pages.py

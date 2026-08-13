.PHONY: portal single check clean all

all: check portal single

portal:
	@python3 tools/build_portal.py
	@echo "→ site/index.html"

single:
	@python3 tools/merge.py
	@echo "→ dist/COMPLETE.md"

check:
	@python3 tools/check_links.py

clean:
	@rm -rf site dist

# The relay's test tiers. The relay is one module, so `deep M=...`, `deep-changed` and
# `deep-since T=<tag>` run all its deep tests whatever they are given: any change is the module.
PYTHON ?= .venv/bin/python

.PHONY: quick deep deep-changed deep-since

## quick: every quick test (CI's gate runs this)
quick:
	$(PYTHON) -m pytest -q -m quick

## deep: every deep test, once before a change is called done (none yet: pytest's "no tests
## collected", exit 5, is a pass here)
deep:
	$(PYTHON) -m pytest -q -m deep || [ $$? -eq 5 ]

## deep-changed: the deep tests of the modules this branch changed (the relay is one module)
deep-changed: deep

## deep-since: the deep tests of the modules changed since a release tag (the relay is one module)
deep-since: deep

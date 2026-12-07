# Build paper.pdf with the first available free engine:
# latexmk, pdflatex+bibtex, or tectonic. No paid services.
.PHONY: all pdf clean mostlyclean

MAIN := note

all: pdf

pdf:
	@if command -v latexmk >/dev/null 2>&1; then \
		echo "Building with latexmk"; \
		latexmk -pdf -interaction=nonstopmode $(MAIN).tex; \
	elif command -v pdflatex >/dev/null 2>&1 && command -v bibtex >/dev/null 2>&1; then \
		echo "Building with pdflatex + bibtex"; \
		pdflatex -interaction=nonstopmode $(MAIN).tex; \
		bibtex $(MAIN); \
		pdflatex -interaction=nonstopmode $(MAIN).tex; \
		pdflatex -interaction=nonstopmode $(MAIN).tex; \
	elif command -v tectonic >/dev/null 2>&1; then \
		echo "Building with tectonic"; \
		tectonic -X compile $(MAIN).tex; \
	else \
		echo "No TeX engine found (looked for latexmk, pdflatex, tectonic)." >&2; \
		echo "Install a free engine, or use the Markdown fallback paper.md." >&2; \
		echo "Do not use Overleaf or any paid service." >&2; \
		exit 1; \
	fi

clean: mostlyclean
	rm -f $(MAIN).pdf

mostlyclean:
	rm -f $(MAIN).aux $(MAIN).bbl $(MAIN).blg $(MAIN).log $(MAIN).out \
		$(MAIN).toc $(MAIN).fls $(MAIN).fdb_latexmk $(MAIN).synctex.gz \
		$(MAIN).xdv

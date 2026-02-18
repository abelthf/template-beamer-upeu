LATEX ?= lualatex
LATEXFLAGS ?= -interaction=nonstopmode -halt-on-error
BIBER ?= biber
TEXFILE ?= main.tex
PDF := $(TEXFILE:.tex=.pdf)

.PHONY: all pdf clean rebuild force

all: pdf

pdf: $(PDF)

# Force rebuild by removing PDF first
rebuild force:
	rm -f $(PDF)
	$(MAKE) pdf

$(PDF): $(TEXFILE) upeu-beamer.sty referencias.bib
	$(LATEX) $(LATEXFLAGS) $(TEXFILE)
	$(BIBER) $(TEXFILE:.tex=)
	$(LATEX) $(LATEXFLAGS) $(TEXFILE)
	$(LATEX) $(LATEXFLAGS) $(TEXFILE)

clean:
	rm -f $(PDF) *.aux *.log *.nav *.snm *.toc *.out *.vrb *.fls *.fdb_latexmk *.synctex.gz *.bbl *.bcf *.blg *.run.xml

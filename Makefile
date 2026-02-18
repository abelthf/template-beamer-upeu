# Compiler configuration - using LuaLaTeX for better font support
LATEX := lualatex
LATEXFLAGS := -interaction=nonstopmode -halt-on-error
BIBER := biber
TEXFILE := main.tex
PDF := $(TEXFILE:.tex=.pdf)
PDF_OPTIMIZED := $(TEXFILE:.tex=-optimized.pdf)
GS := gs

.PHONY: all pdf clean rebuild force optimize pdf-no-optimize

all: pdf

# Default: compile and optimize automatically
pdf: $(PDF)
	@echo "Optimizing PDF..."
	@$(MAKE) optimize

# Compile without optimization
pdf-no-optimize: $(PDF)

# Optimize existing PDF using Ghostscript
optimize:
	@if command -v $(GS) >/dev/null 2>&1; then \
		echo "Compressing PDF with Ghostscript..."; \
		$(GS) -sDEVICE=pdfwrite -dCompatibilityLevel=1.5 \
		-dPDFSETTINGS=/screen -dNOPAUSE -dQUIET -dBATCH \
		-dCompressFonts=true -dSubsetFonts=true \
		-dCompressPages=true -dDetectDuplicateImages=true \
		-sOutputFile=$(PDF_OPTIMIZED) $(PDF) && \
		mv $(PDF_OPTIMIZED) $(PDF) && \
		echo "PDF optimized successfully!"; \
	else \
		echo "Warning: Ghostscript (gs) not found. Install with: brew install ghostscript"; \
	fi

# Force rebuild by removing PDF first (with optimization)
rebuild force:
	rm -f $(PDF)
	$(MAKE) pdf

# Rebuild without optimization
rebuild-no-optimize:
	rm -f $(PDF)
	$(MAKE) pdf-no-optimize

$(PDF): $(TEXFILE) upeu-beamer.sty referencias.bib
	$(LATEX) $(LATEXFLAGS) $(TEXFILE)
	$(BIBER) $(TEXFILE:.tex=)
	$(LATEX) $(LATEXFLAGS) $(TEXFILE)
	$(LATEX) $(LATEXFLAGS) $(TEXFILE)

clean:
	rm -f $(PDF) $(PDF_OPTIMIZED) *.aux *.log *.nav *.snm *.toc *.out *.vrb *.fls *.fdb_latexmk *.synctex.gz *.bbl *.bcf *.blg *.run.xml

.PHONY: paper check
paper:
	mkdir -p tmp/pdfs output/pdf
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs symmetry.tex
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs symmetry.tex
	cp tmp/pdfs/symmetry.pdf output/pdf/symmetry.pdf
check:
	python3 check.py

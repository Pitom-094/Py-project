from PyPDF2 import PdfMerger

ALLPDF=["1.pdf","22.pdf"]
merge = PdfMerger()

for i in ALLPDF:
    merge.append(i)

merge.write("pitom.pdf")
merge.close()


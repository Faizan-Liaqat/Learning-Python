# BASE OF EACH PROGRAM
from PyPDF2 import PdfWriter,PdfReader
with open ('a.pdf','rb' ) as f:                     # OPENING IN BINARY MODE IS MUST BECAUSE PDF ALWAYS EXIST IN BINARY MODE.
    writer=PdfWriter()                          # POINT OF INTEREST: () IS EMPTY , WE WILL ADD PAGES SOON.
    reader= PdfReader(f)

# # GETTING DATA FROM SPECIFIC PAGE
    page=reader.pages[1]                        # USED TO GET ENCODED INFORMATION FROM INDEX OF PAGES.
    print(page.extract_text())                     # USED TO GET DECODED INFORMATION FROM THAT PAGE.



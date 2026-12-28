# BASE OF EACH PROGRAM
# from PyPDF2 import PdfFileReader,PdfFileWriter
# with open ('a.pdf','rb' ) as f:                     # OPENING IN BINARY MODE IS MUST BECAUSE PDF ALWAYS EXIST IN BINARY MODE.
#     writer=PdfFileWriter()                          # POINT OF INTEREST: () IS EMPTY , WE WILL ADD PAGES SOON.
#     reader= PdfFileReader(f)


# # GETTING METADATA.
    # information= reader.getDocumentInfo()         # USED TO GET METADATA (AUTHOR , DATE , PUBLISHER etc.)ABOUT PDF
    # print(information)


# # GETTING NUMBER OF PAGES
    # print(reader.getNumPages())                   # USED TO GET NUMBER OF PAGES (int)


# # GETTING DATA FROM SPECIFIC PAGE
    # page=reader.getPage(0)                        # USED TO GET ENCODED INFORMATION FROM INDEX OF PAGES.
    # print(page.extractText())                     # USED TO GET DECODED INFORMATION FROM THAT PAGE.



# # ROTATING PAGES AND SAVING IT
    # page=reader.getPage(3)                        # USED TO SELECT PAGE.
    # page.rotate_clockwise(180)                    # ROTATES CLOCKWISE AS SPECIFIC DEGREE (180 in this case)
    # writer.addPage(page)                          # ADDS THE PAGE IN writer OBJECT.
    
    # with open ("New File.pdf","ab")as a:          # WE NEED TO MAKE NEW FILE TO SAVE CHANGES.
    #             writer       .    write(a)        # MEANS PdfFileWriter KE ANDR KA CONTENT a MEIN WRITE KRO.
    # # NORMALLY :
    # #               NEW_FILE    .    NEW_CONTENT 
    # # IN THIS CASE:
    # #               NEW_CONTENT .    NEW_FILE                 # THIS IS DUE TO PDF FILE.


# # MERGING OF FILES.
    # files= ["a.pdf","New File.pdf"]                         # MAKE LIST OF FILES TO BE ACCESSED.
    # for items in files:
    #     pdf_reader= PdfFileReader(items)                    # IT READS FILE FROM LIST ONE BY ONE.
    #     for i in range (pdf_reader.getNumPages()):
    #         Page=pdf_reader.getPage(i)                      # THEN READ PAGE OF THAT
    #         writer.addPage(Page)                            # THEN ADD PAGES TO writer OBJECT
    
    # with open ("Latest File.pdf","wb") as nf:               # MAKE NEW FILES CONTAINING ALL FILES FROM LIST
    #     writer.write(nf)


# # ACCESSING SPECIFIC PAGE.
    # PAGE= reader.getPage(5)
    # writer.addPage(PAGE)
    # with open ("New_File.pdf",'wb') as a:
    #     writer.write(a)


# # ACCESSING EACH PAGE SEPARETLY AND SAVING IT.
    # for i in range(reader.getNumPages()):
    #     write= PdfFileWriter()                                 # WITHOUT THIS , YOUR 2nd , 3rd , 4th WILL CONTAIN ALL PREVIOUS PAGES.
    #     pg= reader.getPage(i)
    #     write.addPage(pg)
    #     with open(F"Page ({i+1}).pdf", "wb") as g:
    #         write.write(g)


# # ADDING WATERMARK
    # Read= PdfFileReader("New_File.pdf" , "rb")                   # READ THE FILE HAVING WATERMARK
    # watermark= Read.getPage(0)                                   # zamzar.com HELPS US TO CNVERT PNG FILE TO PDF.
    
    # reader = PdfFileReader("a.pdf", "rb")
    # writer = PdfFileWriter()
    # for i in range(reader.getNumPages()):
    #     pdf= reader.getPage(i)
    #     pdf.mergePage(watermark)                                 # ADD WATERMARK TO EACH PAGE
    #     writer.addPage(pdf)
    
    # with open ("Merged file.pdf" , "wb") as j:
    #     writer.write(j)


# # PUTTING PASSWORD
    # # THIS METHOD CAN PROTECT YOUR FILE FROM NOOB COMPUTER USER NOT FOR EXPERTS
    # for i in range(reader.getNumPages()):
    #     pages= reader.getPage(i)
    #     writer.addPage(pages)
    
    # # encrypt METHOD TAKES 3 ARGUMENTS (user_password , owner_password , use_128bit)  
    # writer.encrypt(user_password="not-a-real-password" , owner_password=None , use_128bit=True )      # INTEGER IS NOT ALLOWED IN user_password.
    # # ALWAYS TRY TO (owner_password= None , use_128bit= True)
    # with open ("LATEST FILES.pdf" , "wb") as k:
    #     writer.write(k)


# # CONVERTING IMAGE TO PDF
# from img2pdf import convert
# img= "D:\Python Programs\YAGAMI LIGHT LAUGH.jpg"
# with open ("image.pdf" , "wb") as output_file:
#     output_file.write(convert(img))

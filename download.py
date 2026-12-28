import requests as f

url = input ("Enter the url of image:")

# Change the name according to type of file i.e: text= .txt , doc= .doc
req= f.get(url)
with open ("Downloads.png" , "wb") as file:
    file.write(req.content)
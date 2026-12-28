import win32com.client 

def speak(txt):
    win32com.client.Dispatch("SAPI.SPvoice").speak(txt)

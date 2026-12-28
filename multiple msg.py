import pyautogui
import time as t

chat = "Hello sweete"
tm= 1000
times=tm+1

t.sleep(6)
for i in range (times):
    pyautogui.typewrite(f"{chat}\n")


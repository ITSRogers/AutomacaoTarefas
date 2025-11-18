import pyautogui # pip install pyautogui
import time

# tempo de pause até a próxima execução
pyautogui.PAUSE = 1

# abrir o nagevador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# entrar no site
pyautogui.write("https://rostelecom.hubsoft.com.br/login")
pyautogui.press("enter")
time.sleep(1)
pyautogui.click(x=822, y=585)
pyautogui.write("suporte.rodrigo@rostelecom.com.br")
pyautogui.press("enter")
time.sleep(0.25)
pyautogui.click(x=863, y=633)
pyautogui.write("MEgui222!")
pyautogui.press("enter")
time.sleep(2)

# acesso ao menu
pyautogui.click(x=91, y=298)
pyautogui.click(x=980, y=385)


# logout
pyautogui.click(x=1821, y=113, clicks=3, interval=1.25)
pyautogui.click(x=1701, y=448)
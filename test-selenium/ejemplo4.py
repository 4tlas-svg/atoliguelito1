import time 
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get('https://practicetestautomation.com/practice-test-login/')

campo_nombre_usuario = driver.find_element(By.NAME, "username")
campo_nombre_usuario.send_keys("student")
time.sleep(1)

campo_contraseña = driver.find_element(By.NAME, "password")
campo_contraseña.send_keys("Password123")
time.sleep(1)

boton_login = driver.find_element(By.ID, "submit")
boton_login.click()

time.sleep(5)


boton_logout = driver.find_element(By.LINK_TEXT, "Log out")

if boton_logout == True:
    print("log in exitoso")
else:
    print("contraseña incorrecta")

driver.quit()



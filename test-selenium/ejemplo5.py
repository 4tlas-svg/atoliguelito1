import time 
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get('https://demo.automationtesting.in/Alerts.html')

btn_alerta_activacion_2 = driver.find_element(By.XPATH, "//a[@href='#Textbox']") 

btn_alerta_activacion_2.click()

time.sleep(3)

btn_alerta_activacion = driver.find_element(By.CLASS_NAME, "btn-info")

btn_alerta_activacion.click()

time.sleep(3)

alerta = driver.switch_to.alert
alerta.send_keys("Atl :)")

alerta.accept()

time.sleep(5)

driver.quit()
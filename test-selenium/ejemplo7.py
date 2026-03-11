import time
from selenium import webdriver

driver = webdriver.Chrome()

driver.get('https://www.linkedin.com') 

driver.execute_script("alert('mensaje de selenium no autorizado')")

time.sleep(2)

alert = driver.switch_to.alert

print("texto de la alerta: ", alert.text)

time.sleep(2)

alert.accept()

driver.quit()
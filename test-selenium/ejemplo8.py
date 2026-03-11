import time 
import random
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

driver.get('https://ecommerce-playground.lambdatest.io/index.php?route=account/register')
time.sleep(5)


nombre_campo = driver.find_element(By.ID, 'input-firstname')
nombre_campo.send_keys('Atl')

apellido_campo = driver.find_element(By.ID, 'input-lastname')
apellido_campo.send_keys('Torres')

correo_electronico = "cuenta" + str(random.randint(0, 999999)) + "@outlook.com"
email_campo = driver.find_element(By.ID, 'input-email')
email_campo.send_keys(correo_electronico)

telefono_campo = driver.find_element(By.ID, 'input-telephone')
telefono_campo.send_keys('1234567890')

pass_generica = "123456"
contrasena_campo = driver.find_element(By.ID, 'input-password')
contrasena_campo.send_keys(pass_generica)

confirmar_contrasena_campo = driver.find_element(By.ID, 'input-confirm')
confirmar_contrasena_campo.send_keys(pass_generica)

newsletter = driver.find_element(By.XPATH, "//label[@for='input-newsletter-yes']")
newsletter.click()

terminosyCondiciones = driver.find_element(By.XPATH, "//label[@for='input-agree']")
terminosyCondiciones.click()

continuar_boton = driver.find_element(By.XPATH, "//input[@value='Continue']")
continuar_boton.click()

time.sleep(4)

assert driver.title == "Your Account Has Been Created!"

time.sleep(2)

driver.quit()
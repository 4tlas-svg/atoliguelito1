import time
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

cajabusqueda = driver.find_element(By.NAME, "q")

cajabusqueda.send_keys("tec de monterrey")

time.sleep(1)

cajabusqueda.send_keys(Keys.RETURN)

time.sleep(5)

driver.quit()

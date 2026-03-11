import time 
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.linkedin.com/")

time.sleep(3)

driver.save_screenshot("foto.png")

driver.quit()
import time 
from selenium import webdriver
from selenium.webdriver.common.by import By

opciones = webdriver.ChromeOptions()

opciones.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like" \
" Gecko) Chrome/58.0.3029.110 Safari/537.36")

driver = webdriver.Chrome(options=opciones)

driver.get("https://medium.com/@moraneus")

time.sleep(5)

titulares = driver.find_elements(By.CLASS_NAME, "mx")

for titular in titulares:
    print(titular.text)

driver.quit()
import time 
import random
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

items=[
	{
		"first_name": "Casey",
        "last_name": "Orn",
		"phone": "+1 429-569-6189",
		"email": "casey49@gmail.com",
		"password": "K2EU",
		"number": "4564904"
	},
	{
		"first_name": "Cayla",
        "last_name": "Pfeffer",
		"phone": "+1 955-619-5602",
		"email": "cayla6@gmail.com",
		"password": "ngVP",
		"number": "3534582"
	},
	{
		"first_name": "Colin",
        "last_name": "Murphy",
		"phone": "+1 641-425-8733",
		"email": "colin.murphy@hotmail.com",
		"password": "RMed",
		"number": "654155"
	},
	{
		"first_name": "Abby",
        "last_name": "Johnston",
		"phone": "+1 916-779-1310",
		"email": "abby_johnston@yahoo.com",
		"password": "U63i",
		"number": "4969935"
	},
	{
		"first_name": "Ephraim",
        "last_name": "Schaden",
		"phone": "+1 542-706-9376",
		"email": "ephraim.schaden@yahoo.com",
		"password": "69xO",
		"number": "9170550"
	},
	{
		"first_name": "Horace",
        "last_name": "Lockman",
		"phone" : "+1 683-030-1836",
		"email": "horace49@yahoo.com",
		"password": "P7Iv",
		"number": "4837197"
	},
	{
		"first_name": "Richard",
        "last_name": "Rice",
		"phone": "+1 938-266-6452",
		"email": "richard_rice50@gmail.com",
		"password": "C9tI",
		"number": "5408302"
	},
	{
		"first_name": "Willard",
        "last_name": "Rau",
		"phone": "+1 945-092-2436",
		"email": "willard.rau@yahoo.com",
		"password": "70RC",
		"number": "6239239"
	},
	{
		"first_name": "Al",
        "last_name": "Volkman",
		"phone": "+1 774-461-1404",
		"email": "al_volkman77@yahoo.com",
		"password": "4ANy",
		"number": "1909451"
	},
	{
		"first_name": "Eladio",
        "last_name": "Bernier",
		"phone": "+1 861-492-5335",
		"email": "eladio.bernier@yahoo.com",
		"password": "Eoo8",
		"number": "6660143"
	},
	{
		"first_name": "Jed",
        "last_name": "Stamm",
		"phone": "+1 736-166-7038",
		"email": "jed66@gmail.com",
		"password": "V0pw",
		"number": "4346472"
	},
	{
		"first_name": "Carlee",
        "last_name": "Franey",
		"phone": "+1 264-957-0167",
		"email": "carlee52@yahoo.com",
		"password": "mcE9",
		"number": "1233710"
	},
	{
		"first_name": "Max",
        "last_name": "Schimmel",
		"phone": "+1 501-304-2064",
		"email": "max37@hotmail.com",
		"password": "uc6B",
		"number": "6510483"
	},
	{
		"first_name": "Brandi",
        "last_name": "Ernser",
		"phone": "+1 836-036-6799",
		"email": "brandi_ernser@gmail.com",
		"password": "W2sE",
		"number": "4535138"
	},
	{
		"first_name": "Jaqueline",
        "last_name": "Baumbach",
		"phone": "+1 505-264-0879",
		"email": "jaqueline.baumbach@gmail.com",
		"password": "J0py",
		"number": "246046"
	},
	{
		"first_name": "Ervin",
        "last_name": "Hegmann",
		"phone": "+1 985-288-9794",
		"email": "ervin_hegmann@hotmail.com",
		"password": "7YJU",
		"number": "3748913"
	},
	{
		"first_name": "Marcelo",
        "last_name": "Keebler",
		"phone": "+1 609-124-6536",
		"email": "marcelo.keebler18@yahoo.com",
		"password": "ohk3",
		"number": "2452319"
	},
	{
		"first_name": "Krystel",
        "last_name": "Beahan",
		"phone": "+1 626-762-1030",
		"email": "krystel.beahan@gmail.com",
		"password": "BLQg",
		"number": "5936933"
	},
	{
		"first_name": "Brandyn",
        "last_name": "Cummings",
		"phone": "+1 644-769-4711",
		"email": "brandyn_cummings34@gmail.com",
		"password": "1nG9",
		"number": "5757388"
	}
]

for usuario in items:
    driver.get('https://ecommerce-playground.lambdatest.io/index.php?route=account/register')
    time.sleep(5)

    nombre_campo = driver.find_element(By.ID, 'input-firstname')
    nombre_campo.send_keys(usuario["first_name"])

    apellido_campo = driver.find_element(By.ID, 'input-lastname')
    apellido_campo.send_keys(usuario["last_name"])

    email_campo = driver.find_element(By.ID, 'input-email')
    email_campo.send_keys(usuario["email"])

    telefono_campo = driver.find_element(By.ID, 'input-telephone')
    telefono_campo.send_keys(usuario["number"])

    contrasena_campo = driver.find_element(By.ID, 'input-password')
    contrasena_campo.send_keys(usuario["password"])

    confirmar_contrasena_campo = driver.find_element(By.ID, 'input-confirm')
    confirmar_contrasena_campo.send_keys(usuario["password"])

    newsletter = driver.find_element(By.XPATH, "//label[@for='input-newsletter-yes']")
    newsletter.click()

    terminosyCondiciones = driver.find_element(By.XPATH, "//label[@for='input-agree']")
    terminosyCondiciones.click()

    driver.save_screenshot("/mnt/c/Users/ttorres/Documents/test-selenium/ActividadImagenes/registro_usuario_" + str(usuario['number']) + ".png")

    time.sleep(1)

    continuar_boton = driver.find_element(By.XPATH, "//input[@value='Continue']")
    continuar_boton.click()

    time.sleep(4)

    assert driver.title == "Your Account Has Been Created!"

    time.sleep(2)

driver.quit()
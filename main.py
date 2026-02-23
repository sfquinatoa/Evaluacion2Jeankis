from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
import time

service = Service("msedgedriver.exe")
driver = webdriver.Edge(service=service)

driver.get("https://webdriveruniversity.com/Ajax-Loader/index.html")
driver.maximize_window()


def esperar(condicion, timeout=20, descripcion="elemento"):
    try:
        resultado = WebDriverWait(driver, timeout).until(condicion)
        print(f"  OK  → {descripcion}")
        return resultado
    except TimeoutException:
        print(f"  TIMEOUT ({timeout}s) → {descripcion}")
        driver.quit()
        raise


esperar(
    EC.presence_of_element_located((By.ID, "loader")),
    descripcion="Spinner / loader presente en el DOM"
)

inicio = time.time()   

esperar(
    EC.invisibility_of_element_located((By.ID, "loader")),
    timeout=20,
    descripcion="Loader desaparecido (invisible)"
)

tiempo_carga = round(time.time() - inicio, 2)
print(f" Tiempo de carga del Ajax Loader: {tiempo_carga}s")


boton_ajax = esperar(
    EC.element_to_be_clickable((By.ID, "button1")),
    descripcion="Botón Ajax clickeable"
)
boton_ajax.click()

modal = esperar(
    EC.visibility_of_element_located((By.CLASS_NAME, "modal")),
    descripcion="Modal visible"
)

assert modal.is_displayed(), "ERROR: El modal no se mostró correctamente"
print(f" Modal mostrado correctamente")


# Resumen final
print("\n" + "=" * 40)
print("  RESULTADO:  PRUEBA PASADA")
print(f"  Tiempo de carga medido: {tiempo_carga}s")
print("=" * 40 + "\n")

driver.quit()

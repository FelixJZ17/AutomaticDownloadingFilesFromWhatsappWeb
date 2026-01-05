import os
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

def iniciar_driver(ruta_descarga):
    chrome_options = Options()
    
    # Configuración de ruta de descarga dinámica
    prefs = {
        "download.default_directory": ruta_descarga,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True
    }
    chrome_options.add_experimental_option("prefs", prefs)
    
    # Opcional: Usar tu perfil de Chrome para evitar login de Google
    # IMPORTANTE: Asegúrate de que Chrome esté CERRADO antes de ejecutar
    #chrome_options.add_argument(r"--user-data-dir=C:\Users\FJges\AppData\Local\Google\Chrome\User Data")
    #chrome_options.add_argument(r"--profile-directory=Default")
    # Evita que Chrome detecte que es un bot
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window()
    return driver

def descargar_carpeta_completa(driver, url_carpeta):
    driver.get(url_carpeta)
    # Esperar a que los elementos de la lista carguen
    wait = WebDriverWait(driver, 20)
    # Esperar a que el contenedor principal sea visible
    wait.until(EC.presence_of_element_located((By.XPATH, '//div[@role="main"]')))
    time.sleep(3) # Tiempo extra para asegurar que el JS cargue los archivos

    # 1. Hacer clic en cualquier parte del área de archivos para dar foco
    area_archivos = driver.find_element(By.XPATH, '//div[@role="main"]')
    # //*[@id=":4u"]/div/c-wiz/div/div/c-wiz[2]/div/div
    area_archivos.click()

    # 2. Seleccionar todo: CTRL + A
    print("Seleccionando todos los archivos...")
    actions = ActionChains(driver)
    actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
    time.sleep(1)

    # 3. Click derecho sobre un elemento seleccionado
    try:
        elemento_seleccionado = driver.find_element(By.XPATH, '//div[@aria-selected="true"]')
        actions.context_click(elemento_seleccionado).perform()
        print("Menú contextual abierto.")
        time.sleep(1.5)

        # 4. Enviar tecla ENTER (La opción Descargar es la primera y está pre-seleccionada)
        actions.send_keys(Keys.ENTER).perform()
        
        print("Esperando a que Google comprima y empiece la descarga...")
        # Al ser un ZIP, Drive tarda en procesar. No cerramos el driver hasta confirmar.
        input("⚠️  Presiona ENTER cuando veas que la descarga ha terminado en Chrome...")
        
    except Exception as e:
        print(f"❌ Error en la interacción de descarga: {e}")

# 2. Bucle de descargas
def bucle_descargas():
    # 1. Cargar el listado (Asegúrate de tener instalada la librería 'openpyxl')
    df = pd.read_excel('lista_descargas_drive.xlsx')
    total = len(df)

    for index, fila in df.iterrows():
        nombre = fila['Cliente']
        url = fila['Enlace_Google_Drive']
        destino = fila['Carpeta_Destino']

        if not os.path.exists(destino):
            os.makedirs(destino)

        print(f"---Procesando {index + 1} de {total}: {nombre} | Destino: {destino} ---")
        
        # Iniciamos el driver con la carpeta específica de esta fila
        driver = iniciar_driver(destino)
                
        try:
            # Esto cierra cualquier ventana de Chrome abierta para liberar el perfil
            os.system("taskkill /f /im chrome.exe")

            descargar_carpeta_completa(driver, url)

            print(f"✅ {nombre} descargado en {destino}")
            
        except Exception as e:
            print(f"❌ Error descargando {nombre}: {e}")
        
        finally:
            driver.quit()
            print("Proceso finalizado.")

def main():
    bucle_descargas()

if __name__ == "__main__":
    main()

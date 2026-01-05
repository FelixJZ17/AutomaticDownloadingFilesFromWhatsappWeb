import os
import time
import json
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

# para driver de Firefox
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from webdriver_manager.firefox import GeckoDriverManager


# --- CONFIGURACIÓN ---
# Usa una ruta absoluta para evitar confusiones, perfil de whatsapp para no estar siempre con el QR. 
PROFILE_PATH = os.path.abspath("perfil_whatsapp")
# Configuracion interna del navegador
GRUPO_NOMBRE = "Tickets"  # "Nombre exacto de tu grupo"
PATH_DESCARGAS = r"C:\Users\FJges\Downloads\pruebaDescargas" # "descargas_whatsapp"
LOG_FILE = "descargados.json" # "Nombre del archivo log


# Si no existe la carpeta de descargas, la crea, aunque por errores, al final lo quitaré y moveré los archivos al final mediante otro script. Me da menos problemas. 
if not os.path.exists(PATH_DESCARGAS):
    os.makedirs(PATH_DESCARGAS)

# Si no existe el archivo de sesión la crea
if not os.path.exists(PROFILE_PATH):
    os.makedirs(PROFILE_PATH)

# Cargar registro de archivos ya descargados
if os.path.exists(LOG_FILE):
    with open(LOG_FILE, 'r') as f:
        descargados = json.load(f)
else:
    descargados = []

# Configuración de Selenium para mantener la sesión
options = Options()

### --- comentar la siguiente linea solo funcionará en Chrome...
"""options.add_argument(f"user-data-dir={PROFILE_PATH}")

options.add_experimental_option("prefs", {
    "download.default_directory": PATH_DESCARGAS,
    "download.prompt_for_download": False,
    "safebrowsing.enabled": True
})"""



## Utiliza el driver según el navegador preferido. Chrome // Firefox
# --- CONFIGURACIÓN PARA CHROME ---
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# --- CONFIGURACIÓN PARA FIREFOX ---
options = Options()

# Configuración crítica para Firefox y persistencia
options.add_argument("-profile")
options.add_argument(PROFILE_PATH)

# configuracion de las descargas en FIREFOX.
options.set_preference("browser.download.dir", PATH_DESCARGAS)
options.set_preference("browser.download.folderList", 2)
options.set_preference("browser.download.manager.showWhenStarting", False)
options.set_preference("browser.download.useDownloadDir", True)
# Forzamos la última carpeta utilizada también
options.set_preference("browser.download.lastDir", PATH_DESCARGAS)
# Opcional: Desactivar el visor de PDF interno para que lo descargue directamente
options.set_preference("pdfjs.disabled", True)
# Esto evita que Firefox pregunte qué hacer con cada tipo de archivo
options.set_preference("browser.helperApps.neverAsk.saveToDisk", "application/pdf,image/jpeg,image/png,video/mp4,application/octet-stream,application/zip")

# Esto evita que Firefox use una carpeta temporal y fuerce el uso de tu carpeta (para mantener la sesión)
options.set_preference("browser.shell.checkDefaultBrowser", False)
options.set_preference("dom.webdriver.enabled", False)
options.set_preference("useAutomationExtension", False)
# Forzar a que no sea una sesión 'efímera'
options.set_preference("browser.tabs.warnOnClose", False)
options.set_preference("browser.cleanOnQuit", False)


driver = webdriver.Firefox(
    service=Service(GeckoDriverManager().install()), 
    options=options
)

def descargar_archivos():
    # comprobación de perfiles, al final todos estos print irán comentados
    actual_profile = driver.capabilities.get('moz:profile', 'No detectado')
    print(f"Perfil configurado en Firefox: {PROFILE_PATH}")
    print(f"PERFIL EN USO POR FIREFOX: {actual_profile}")
    if actual_profile.lower() != PROFILE_PATH.lower():
        print("⚠️ ALERTA: Firefox está usando un perfil temporal, no tu carpeta.")
    else:
        print("✅ ÉXITO: Firefox está usando tu carpeta perfil_whatsapp.")

    # Ejecución
    driver.get("https://web.whatsapp.com")
    print("Esperando carga de WhatsApp...")
    
    # Espera manual para el primer inicio (escanear QR si es necesario)
    input("Presiona Enter cuando WhatsApp Web esté cargado y el grupo sea visible...")

    try:
        # 1. Buscar y entrar al grupo
        search_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]')
        search_box.send_keys(GRUPO_NOMBRE)
        time.sleep(2)
        group_element = driver.find_element(By.XPATH, f'//span[@title="{GRUPO_NOMBRE}"]')
        group_element.click()
        time.sleep(3)

        # 2. Identificar mensajes con archivos (Documentos/Imágenes)
        # Este selector busca contenedores de mensajes que suelen tener botones de descarga
        mensajes = driver.find_elements(By.XPATH, '//div[contains(@class, "message-in")]')

        for msg in mensajes:
            try:
                # Usamos el texto del mensaje o una marca de tiempo como ID único simple
                print(f"Encontrado: {msg.text.split('\n')[2]} - {msg.text.split('\n')[3]}")
                msg_text = msg.text.split('\n')[2]  # La tercera posición [2] es la que indica el nombre
                
                # 1. Pasar el ratón sobre el mensaje para que aparezca la flecha del menú
                actions = ActionChains(driver)
                print("Before move to element")
                actions.move_to_element(msg).perform()
                time.sleep(3)
                print("After move to element")
                
                # 2. Click en la flecha del menú desplegable
                btn_down = msg.find_element(By.XPATH, ".//div[@role='button'])[last()]")
                print("Before click in down-arrow")
                btn_down.click()
                print("After click in down-arrow")
                time.sleep(3)

                print(msg_text not in descargados)
                
                # 3. Click en "Descargar" (ic-download o texto Descargar)
                if msg_text not in descargados:
                    print(f"Descargando nuevo archivo: {msg_text}")
                    # Buscamos el elemento en el menú flotante que se acaba de abrir
                    btn_option = driver.find_element(By.XPATH, ".//span[@data-icon='ic-download']")  
                    btn_option.click()

                    # Registrar como descargado
                    descargados.append(msg_text)
                    time.sleep(2) # Pausa para evitar saturación
            except:
                continue # El mensaje no tiene archivo descargable

    finally:
        # Guardar progreso
        with open(LOG_FILE, 'w') as f:
            json.dump(descargados, f)
        print("Proceso finalizado.")
        driver.quit()

if __name__ == "__main__":
    descargar_archivos()
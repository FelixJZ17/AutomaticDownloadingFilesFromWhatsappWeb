README for DOWNLOADINGFILES folder
****************************************

WARNING: 
Finalmente, no he podido hacerlo funcionar, ya que la app de Whatsapp cambia constantemente...
A veces no muestra los elementos, y muchas cambia la clases de nombre por lo que Selenium no puede pinchar en ellas. 
Dejo el proyecto a medias sin acabar y sin funcionar, pero dejo aquí por si en el futuro fuera interesante retomarlo. 


-----------------------
Pasos para crear el .exe de cualquier código:
- Instala la librería necesaria: pip install pyinstaller
- Navega a la ruta del script que quiera tener el .exe
- Por ejemplo "lanzador.py"
- Ejecuta PyInstaller en tu terminal:
    pyinstaller --noconsole --onefile lanzador.py

    La magia de usar PyInstaller: el archivo .exe resultante es totalmente independiente.
    Aquí te explico qué sucede técnicamente para que te quedes tranquilo:
1. ¿Qué pasa si no tiene Python?
    No importa. Cuando ejecutas el comando pyinstaller --onefile, la herramienta "congela" el intérprete de Python y lo mete dentro del archivo .exe.
    El usuario final no necesita instalar Python.
    El archivo lleva consigo todo lo necesario para "auto-ejecutarse" en cualquier ordenador con Windows.
2. ¿Qué pasa con las librerías (Pandas, Openpyxl)?
    Van incluidas en el paquete. PyInstaller analiza tu código, detecta que usas pandas y openpyxl, y copia todos los archivos de esas librerías dentro del ejecutable.
    Al abrir el .exe, este crea una carpeta temporal invisible, descomprime las librerías allí y las usa.
    Por eso notarás que el archivo .exe puede pesar entre 30MB y 60MB; ese peso es, básicamente, Pandas y el motor de Python comprimidos.


------------------------

Para este proyecto, necesito instalar: 

- selenium
- webdriver-manager
- openpyxl

ejemplo de instalación en consola:
   |--> pip install selenium webdriver-manager

Puedes saber si lo tienes instalado con "pip list" en la consola. 

----------------------------
--------------------------
Tras configurar todo, abres la consola de windows y vas con el comando
--> cd --> a la ruta donde está el script de python a ejecutar. 

y en el directorio, escribes "python nombreScript.py" y se ejecutará ese codigo.


Si quieres acceder a un NAS, con cd, por ejemplo, si el archivo python está en la red, 
debes de crear un disco duro virtual con acceso a esa ruta, y a partir de ahí navegar
normal con CD. 

pushd \\MISERVIDOR\resto_ruta

Intenta poner directamente la ruta a los scripts de python, así la letra z: solo será de los scripts. 

OJO, este siguiente se supone que es mejor y más permanente, pero no me ha 
funcionado todas las veces, prefiero mapear con PUSHD, que con NET USE. Pero lo
dejo el codigo por si hiciera falta. 

en consola --> net use Z: \\MiServidor\PythonScripts\etc
en consola (si necesitas usuario y contraseña)  --> net use Z: \\SERVIDOR\CARPETA /user:Usuario Contraseña


Despues de esto se debería ver así: 
cd Z:>

para eliminar el mapeo (en ningún caso elimina la información, solo el mapeo): 
net use Z: /delete


------------------------------------------
CONFIGURACION
Crea una carpeta en el directorio del programa .py que se llame perfil-whatsapp
En esa carpeta, el programa creará la sesión de Whatsapp para no tener que loguearse cada vez. 
Si no la crea correctamente, sigue los siguientes pasos: 
1. Ve a la carpeta de tu script.
2. Crea una carpeta llamada perfil_whatsapp.
3. Abre tu Firefox normal, ve a about:profiles. Simplemente escribelo en tu barra de busqueda "about:profiles"
4. Crea un perfil nuevo llamado "BotWhatsapp" y elige como ruta la carpeta que acabas de crear.
5. Abre ese perfil desde ahí, loguéate en WhatsApp Web una vez.
6. Cierra ese Firefox y vuelve a lanzar tu script apuntando a esa carpeta.

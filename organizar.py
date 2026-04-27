#script para organizar archivos en la carpetas descargas
import os
from pathlib import Path

#configuro entorno
#carpeta_objetivo = Path.home() / "Downloads"
#limpio el texto para usarlo como ruta
carpeta_objetivo = input("Ingrese ruta del directorio: ").strip()
#convierto el string limpio de ruta en objeto Path
carpeta_objetivo = Path(carpeta_objetivo).expanduser()

#definimos categorias de extension
categorias = {
    "Imagenes": [".png", ".jpg", ".jpeg", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav"],
    "Ejecutables": [".exe"]
}

#categoria donde ira archivos que no esten en las anteriores
categ_prederteminadas = ["otros"]

extension_a_categoria = {}
for categoria, exts in categorias.items():
    for ext in exts:
        extension_a_categoria[ext.lower()] = categoria

#listar archivos y filtrarlos
archivos = [f for f in carpeta_objetivo.iterdir() if f.is_file()]

for archivo in archivos:
    #obtenemos la extension con punto
    ext = archivo.suffix.lower()
    #buscamos en nuestra categoria o si cae en otros
    categoria = extension_a_categoria.get(ext, "Otros")
    destino_dir = carpeta_objetivo / categoria
    #creamos la cerpeta si no existe
    destino_dir.mkdir(exist_ok=True)
    #se mueve el archivo al directorio creado
    archivo.rename(destino_dir / archivo.name)
    print(f"Movido {archivo.name} a {categoria}/")
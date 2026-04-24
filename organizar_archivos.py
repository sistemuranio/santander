import argparse
from pathlib import Path
CATEGORIAS = {
    "Imagenes": [".png", ".jpg", ".jpeg", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav"],
    "Ejecutables": [".exe"],
}
def construir_indice_categorias():
    extension_a_categoria = {}
    for categoria, extensiones in CATEGORIAS.items():
        for extension in extensiones:
            extension_a_categoria[extension.lower()] = categoria
    return extension_a_categoria
def parsear_argumentos():
    parser = argparse.ArgumentParser(
        description="Organiza archivos por categoria en subcarpetas."
    )
    parser.add_argument(
        "--carpeta",
        help="Ruta de la carpeta a organizar.",
    )
    return parser.parse_args()

def solicitar_carpeta_por_consola():
    carpeta_default = Path.home() / "Downloads"
    print("Seleccion de carpeta a organizar")
    print(f"Presiona Enter para usar la predeterminada: {carpeta_default}")
    entrada = input("Ruta de la carpeta: ").strip()
    if not entrada:
        return carpeta_default
    return Path(entrada).expanduser()

def organizar_archivos(carpeta_objetivo):
    extension_a_categoria = construir_indice_categorias()
    archivos = [archivo for archivo in carpeta_objetivo.iterdir() if archivo.is_file()]
    for archivo in archivos:
        extension = archivo.suffix.lower()
        categoria = extension_a_categoria.get(extension, "Otros")
        destino_dir = carpeta_objetivo / categoria
        destino_dir.mkdir(exist_ok=True)
        archivo.rename(destino_dir / archivo.name)
        print(f"Movido {archivo.name} a {categoria}/")
def main():
    args = parsear_argumentos()
    if args.carpeta:
        carpeta_objetivo = Path(args.carpeta).expanduser()
    else:
        carpeta_objetivo = solicitar_carpeta_por_consola()
    carpeta_objetivo = carpeta_objetivo.resolve()
    if not carpeta_objetivo.exists():
        raise SystemExit(f"La ruta no existe: {carpeta_objetivo}")
    if not carpeta_objetivo.is_dir():
        raise SystemExit(f"La ruta no es una carpeta: {carpeta_objetivo}")
    organizar_archivos(carpeta_objetivo)
if __name__ == "__main__":
    main()

#progrma para contar palabras en archivo de texto

#pedir al usuario la ruta del archivo de texto
archivo = input("Ingrese la ruta del archivo de texto: ")
try:
    with open(archivo, "r", encoding="utf-8") as f:
        contenido = f.read()
except FileNotFoundError:
    print("el archivo especificado no existe")
    exit(1)

#separar el contenido en palabras
import re
palabras = re.findall(r"\w+", contenido.lower())
total_palabras = len(palabras)
print(f"el archivo tiene {total_palabras} palabras")

#contar las palabras mas comunes
from collections import Counter
contador = Counter(palabras)
mas_comunes = contador.most_common(10)
print("\nlas 10 palabras mas comunes son:")
for palabra, frecuencia in mas_comunes:
    print(f"{palabra}: {frecuencia}")
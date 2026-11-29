import csv
import json
import pathlib

from faker import Faker

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CARPETA_DATOS = RAIZ / "datos"

fake = Faker("es_AR")

def leer_csv_login(nombre_archivo="login.csv"):
    casos = []
    with open(CARPETA_DATOS / nombre_archivo, newline="", encoding="utf-8") as archivo:
        for fila in csv.DictReader(archivo):
            debe_funcionar = fila["debe_funcionar"].strip().lower() == "true"  # texto -> booleano
            casos.append(
                (
                    fila["usuario"],
                    fila["clave"],
                    debe_funcionar,
                    fila["mensaje_esperado"],
                    fila["descripcion"],
                )
            )
    return casos


def leer_json_productos(nombre_archivo="productos.json"):
    with open(CARPETA_DATOS / nombre_archivo, encoding="utf-8") as archivo:
        return json.load(archivo)


def generar_datos_comprador():
    return {
        "nombre": fake.first_name(),
        "apellido": fake.last_name(),
        "codigo_postal": fake.postcode(),
    }


def generar_post():
    return {
        "title": fake.sentence(nb_words=4),
        "body": fake.text(max_nb_chars=100),
        "userId": 1,
    }


if __name__ == "__main__":
    print(leer_csv_login())
    print(leer_json_productos())
    print(generar_datos_comprador())

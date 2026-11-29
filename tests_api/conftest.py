"""Fixtures compartidas por los tests de API (clase 12)."""
import os

import pytest
import requests

from utils.datos import generar_post
from utils.logger import logger

# La URL base vive en un solo lugar; se puede cambiar con la variable API_BASE_URL
BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def post_url(base_url):
    """Devuelve una función que arma la URL de un post según su id."""
    def _armar(post_id):
        return f"{base_url}/posts/{post_id}"
    return _armar


@pytest.fixture
def post_creado(base_url):
    """Crea un post con datos de Faker, lo entrega al test y después lo borra (teardown)."""
    payload = generar_post()
    respuesta = requests.post(f"{base_url}/posts", json=payload, timeout=10)
    logger.info("POST de preparación -> %s", respuesta.status_code)
    datos = {"payload": payload, "respuesta": respuesta.json()}

    yield datos

    requests.delete(f"{base_url}/posts/{datos['respuesta']['id']}", timeout=10)
    logger.info("Teardown: post %s eliminado", datos["respuesta"]["id"])

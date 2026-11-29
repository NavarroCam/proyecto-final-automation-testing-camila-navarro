"""Tests de API sobre JSONPlaceholder: GET, POST, DELETE, casos de error y encadenamiento.

Cada test aplica los 5 niveles de validación de la clase 11:
1) status code · 2) headers · 3) estructura · 4) contenido · 5) tiempo de respuesta
"""
import pytest
import requests

from utils.datos import generar_post
from utils.logger import logger

CAMPOS_POST = {"userId", "id", "title", "body"}


@pytest.mark.api
@pytest.mark.smoke
def test_get_post_existente(post_url):
    r = requests.get(post_url(1), timeout=10)
    logger.info("GET /posts/1 -> %s en %.2fs", r.status_code, r.elapsed.total_seconds())

    assert r.status_code == 200                                   # 1
    assert "application/json" in r.headers["Content-Type"]        # 2
    data = r.json()
    assert CAMPOS_POST <= set(data.keys())                        # 3
    assert data["id"] == 1 and isinstance(data["userId"], int)    # 4
    assert len(data["title"]) > 0
    assert r.elapsed.total_seconds() < 3                          # 5


@pytest.mark.api
@pytest.mark.regression
def test_get_lista_de_posts(base_url):
    r = requests.get(f"{base_url}/posts", timeout=10)

    assert r.status_code == 200
    posts = r.json()
    assert isinstance(posts, list) and len(posts) == 100
    for post in posts:
        assert CAMPOS_POST <= set(post.keys())


@pytest.mark.api
@pytest.mark.regression
@pytest.mark.parametrize("post_id", [1, 50, 100])
def test_get_varios_posts(post_url, post_id):
    r = requests.get(post_url(post_id), timeout=10)
    assert r.status_code == 200
    assert r.json()["id"] == post_id


@pytest.mark.api
@pytest.mark.smoke
def test_crear_post(base_url):
    payload = generar_post()
    r = requests.post(f"{base_url}/posts", json=payload, timeout=10)
    logger.info("POST /posts -> %s", r.status_code)

    assert r.status_code == 201
    assert "application/json" in r.headers["Content-Type"]
    data = r.json()
    assert "id" in data and isinstance(data["id"], int)
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert r.elapsed.total_seconds() < 3


@pytest.mark.api
@pytest.mark.regression
def test_eliminar_post(post_url):
    r = requests.delete(post_url(1), timeout=10)
    logger.info("DELETE /posts/1 -> %s", r.status_code)

    # JSONPlaceholder simula el borrado: devuelve 200 y un objeto vacío (otras APIs usan 204)
    assert r.status_code == 200
    assert r.json() == {}
    assert r.elapsed.total_seconds() < 3


@pytest.mark.api
@pytest.mark.regression
def test_get_post_inexistente_devuelve_404(post_url):
    """Escenario de error: un id que no existe."""
    r = requests.get(post_url(99999), timeout=10)
    logger.info("GET /posts/99999 -> %s", r.status_code)

    assert r.status_code == 404
    assert r.json() == {}


@pytest.mark.api
@pytest.mark.e2e
def test_ciclo_de_vida_post(base_url, post_url):
    """Encadenamiento: POST crea -> PATCH usa el id creado -> DELETE lo elimina."""
    # 1. Crear
    creado = requests.post(f"{base_url}/posts", json=generar_post(), timeout=10)
    assert creado.status_code == 201
    post_id = creado.json()["id"]
    logger.info("Ciclo de vida: post creado con id %s", post_id)

    # 2. Actualizar con el id que devolvió el POST.
    # JSONPlaceholder no guarda lo creado, así que el PATCH va sobre un id existente (1)
    # cuando el id nuevo es 101; en una API real se usaría siempre post_id.
    id_a_editar = post_id if post_id <= 100 else 1
    nuevo_titulo = "Título actualizado por QA"
    actualizado = requests.patch(post_url(id_a_editar), json={"title": nuevo_titulo}, timeout=10)
    assert actualizado.status_code == 200
    assert actualizado.json()["title"] == nuevo_titulo
    assert {"body", "userId"} <= set(actualizado.json().keys())  # PATCH conserva el resto

    # 3. Eliminar
    eliminado = requests.delete(post_url(post_id), timeout=10)
    assert eliminado.status_code == 200
    logger.info("Ciclo de vida completo")


@pytest.mark.api
@pytest.mark.regression
def test_actualizar_post_creado_con_fixture(post_creado, post_url):
    """Usa la fixture con teardown: el post se borra solo al terminar."""
    assert post_creado["respuesta"]["title"] == post_creado["payload"]["title"]
    r = requests.put(
        post_url(1),
        json={"id": 1, "title": "Reemplazo completo", "body": "Nuevo cuerpo", "userId": 1},
        timeout=10,
    )
    assert r.status_code == 200
    assert r.json()["title"] == "Reemplazo completo"

"""Caso 4: agregar al carrito cada producto del JSON y verificar nombre, precio y contador"""
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.datos import leer_json_productos
from utils.logger import logger

PRODUCTOS = leer_json_productos()


@pytest.fixture
def usuario_logueado(driver):
    """Hace login antes de cada test de carrito y devuelve la página de inventario."""
    LoginPage(driver).abrir().login_completo("standard_user", "secret_sauce")
    return InventoryPage(driver)


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize("producto", PRODUCTOS, ids=[p["nombre"] for p in PRODUCTOS])
def test_agregar_producto_desde_json(usuario_logueado, producto):
    inventario = usuario_logueado
    logger.info("Agregando al carrito: %s", producto["nombre"])
    inventario.agregar_producto(producto["nombre"])
    assert inventario.obtener_contador_carrito() == 1

    carrito = inventario.ir_al_carrito()
    assert carrito.obtener_nombres_productos() == [producto["nombre"]]
    assert carrito.obtener_precios_productos() == [producto["precio"]]


@pytest.mark.ui
@pytest.mark.smoke
def test_agregar_todos_los_productos(usuario_logueado):
    inventario = usuario_logueado
    for producto in PRODUCTOS:
        inventario.agregar_producto(producto["nombre"])

    assert inventario.obtener_contador_carrito() == len(PRODUCTOS)
    carrito = inventario.ir_al_carrito()
    assert carrito.obtener_cantidad_productos() == len(PRODUCTOS)


@pytest.mark.ui
@pytest.mark.regression
def test_eliminar_producto_del_carrito(usuario_logueado):
    inventario = usuario_logueado
    inventario.agregar_producto("Sauce Labs Backpack")
    inventario.agregar_producto("Sauce Labs Bike Light")

    carrito = inventario.ir_al_carrito()
    logger.info("Eliminando 'Sauce Labs Backpack' del carrito")
    carrito.eliminar_producto("Sauce Labs Backpack")

    assert carrito.obtener_nombres_productos() == ["Sauce Labs Bike Light"]
    assert carrito.obtener_contador_carrito() == 1

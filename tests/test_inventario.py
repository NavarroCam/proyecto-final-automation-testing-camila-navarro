"""Caso 3: el inventario muestra productos, precios, menú y filtro."""
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger


@pytest.mark.ui
@pytest.mark.regression
def test_inventario_muestra_productos(driver):
    LoginPage(driver).abrir().login_completo("standard_user", "secret_sauce")
    inventario = InventoryPage(driver)

    logger.info("Validando catálogo")
    assert inventario.obtener_titulo() == "Products"
    assert inventario.obtener_cantidad_productos() == 6
    assert "Sauce Labs Backpack" in inventario.obtener_nombres_productos()
    assert inventario.obtener_precio_producto("Sauce Labs Backpack") == 29.99
    assert inventario.menu_visible()
    assert inventario.filtro_visible()
    assert inventario.obtener_contador_carrito() == 0

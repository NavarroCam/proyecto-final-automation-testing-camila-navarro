"""Casos 1 y 2: login exitoso y login parametrizado desde CSV con escenarios negativos"""
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.datos import leer_csv_login
from utils.logger import logger

CASOS_LOGIN = leer_csv_login()


@pytest.mark.ui
@pytest.mark.smoke
def test_login_exitoso(driver):
    logger.info("Login con standard_user")
    LoginPage(driver).abrir().login_completo("standard_user", "secret_sauce")

    inventario = InventoryPage(driver)
    assert "inventory.html" in driver.current_url
    assert inventario.obtener_titulo() == "Products"
    logger.info("Login exitoso, se ve el inventario")


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize(
    "usuario, clave, debe_funcionar, mensaje_esperado, descripcion",
    CASOS_LOGIN,
    ids=[caso[4] for caso in CASOS_LOGIN],
)
def test_login_desde_csv(driver, usuario, clave, debe_funcionar, mensaje_esperado, descripcion):
    logger.info("Caso de login: %s (usuario='%s')", descripcion, usuario)
    login = LoginPage(driver).abrir().login_completo(usuario, clave)

    if debe_funcionar:
        inventario = InventoryPage(driver)
        assert "inventory.html" in driver.current_url
        assert inventario.obtener_titulo() == "Products"
    else:
        mensaje = login.obtener_mensaje_error()
        logger.info("Mensaje de error mostrado: %s", mensaje)
        assert "Epic sadface" in mensaje
        assert mensaje_esperado in mensaje

"""Caso 7: cerrar sesión desde el menú lateral vuelve al login."""
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.regression
def test_logout(driver):
    LoginPage(driver).abrir().login_completo("standard_user", "secret_sauce")
    login = InventoryPage(driver).hacer_logout()

    assert driver.current_url == LoginPage.URL
    assert login.boton_login_visible()

"""Casos 5 y 6: compra completa con datos de Faker, y checkout sin datos (negativo)."""
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.datos import generar_datos_comprador
from utils.logger import logger


@pytest.mark.ui
@pytest.mark.e2e
def test_compra_completa(driver):
    LoginPage(driver).abrir().login_completo("standard_user", "secret_sauce")
    inventario = InventoryPage(driver)
    inventario.agregar_producto("Sauce Labs Backpack")

    comprador = generar_datos_comprador()
    logger.info("Checkout con datos generados: %s", comprador)
    checkout = inventario.ir_al_carrito().ir_al_checkout()
    checkout.completar_datos(comprador["nombre"], comprador["apellido"], comprador["codigo_postal"])
    checkout.continuar()

    subtotal = checkout.obtener_subtotal()
    impuestos = checkout.obtener_impuestos()
    total = checkout.obtener_total()
    logger.info("Subtotal %.2f + impuestos %.2f = total %.2f", subtotal, impuestos, total)
    assert subtotal == 29.99  # precio de la mochila
    assert total == pytest.approx(subtotal + impuestos)  # evita errores de redondeo de float
    checkout.finalizar()
    assert checkout.obtener_mensaje_confirmacion() == "Thank you for your order!"
    logger.info("Compra finalizada")


@pytest.mark.ui
@pytest.mark.regression
def test_checkout_sin_datos_muestra_error(driver):
    LoginPage(driver).abrir().login_completo("standard_user", "secret_sauce")
    inventario = InventoryPage(driver)
    inventario.agregar_producto("Sauce Labs Bike Light")

    checkout = inventario.ir_al_carrito().ir_al_checkout()
    checkout.continuar()  # sin completar nada

    assert "First Name is required" in checkout.obtener_mensaje_error()

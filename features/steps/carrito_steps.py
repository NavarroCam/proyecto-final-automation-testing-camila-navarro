"""Steps del carrito: reutilizan LoginPage e InventoryPage."""
from behave import given, when, then

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger


@given('que inicié sesión como "{usuario}"')
def step_login_previo(context, usuario):
    logger.info("[BDD] Login previo con '%s'", usuario)
    LoginPage(context.driver).abrir().login_completo(usuario, "secret_sauce")
    context.inventario = InventoryPage(context.driver)


@when('agrego "{producto}" al carrito')
def step_agregar(context, producto):
    logger.info("[BDD] Agregando '%s'", producto)
    context.inventario.agregar_producto(producto)


@then("el contador del carrito muestra {cantidad:d}")
def step_contador(context, cantidad):
    assert context.inventario.obtener_contador_carrito() == cantidad

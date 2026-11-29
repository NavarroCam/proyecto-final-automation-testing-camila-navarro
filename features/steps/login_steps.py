"""Steps de login: conectan las frases de login.feature con LoginPage e InventoryPage."""
from behave import given, when, then

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger


@given("que estoy en la página de login")
def step_abrir_login(context):
    logger.info("[BDD] Abriendo la página de login")
    context.login_page = LoginPage(context.driver).abrir()


@when('ingreso el usuario "{usuario}" y la clave "{clave}"')
def step_ingresar_credenciales(context, usuario, clave):
    logger.info("[BDD] Login con usuario '%s'", usuario)
    context.login_page.login_completo(usuario, clave)


@when('ingreso el usuario "{usuario}" y la clave ""')
def step_ingresar_sin_clave(context, usuario):
    """Variante para el ejemplo con la clave vacía."""
    logger.info("[BDD] Login con usuario '%s' y clave vacía", usuario)
    context.login_page.login_completo(usuario, "")


@then("veo la página de inventario")
def step_ver_inventario(context):
    inventario = InventoryPage(context.driver)
    assert inventario.obtener_titulo() == "Products"


@then('veo el mensaje de error "{mensaje}"')
def step_ver_error(context, mensaje):
    texto = context.login_page.obtener_mensaje_error()
    logger.info("[BDD] Mensaje de error: %s", texto)
    assert mensaje in texto, f"Se esperaba '{mensaje}' y se vio '{texto}'"

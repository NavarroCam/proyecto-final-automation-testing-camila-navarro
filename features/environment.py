"""Hooks globales de Behave (clase 14): preparan y limpian el entorno."""
import pathlib
from datetime import datetime

from utils.logger import logger
from utils.navegador import crear_driver

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CARPETA_CAPTURAS = RAIZ / "reports" / "screenshots"


def before_all(context):
    """Abre el navegador una sola vez para toda la suite."""
    context.driver = crear_driver()
    logger.info("[BDD] Navegador iniciado")


def before_scenario(context, scenario):
    """Cada escenario arranca limpio: sin sesión ni carrito del escenario anterior."""
    logger.info("[BDD] Escenario: %s", scenario.name)
    context.driver.delete_all_cookies()
    if context.driver.current_url.startswith("http"):
        context.driver.execute_script("window.localStorage.clear();")


def after_step(context, step):
    """Si un paso falla, guarda una captura con nombre del paso + fecha/hora."""
    if step.status == "failed":
        CARPETA_CAPTURAS.mkdir(parents=True, exist_ok=True)
        nombre = "".join(c if c.isalnum() else "_" for c in step.name)[:60]
        fecha_hora = datetime.now().strftime("%Y%m%d_%H%M%S")
        archivo = CARPETA_CAPTURAS / f"bdd_{nombre}_{fecha_hora}.png"
        context.driver.save_screenshot(str(archivo))
        logger.error("[BDD] Falló el paso '%s'. Captura: %s", step.name, archivo)


def after_all(context):
    """Cierra el navegador al terminar."""
    context.driver.quit()
    logger.info("[BDD] Navegador cerrado")

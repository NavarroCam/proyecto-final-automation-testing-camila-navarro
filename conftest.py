import pytest

from utils.logger import logger
from utils.navegador import crear_driver

pytest_plugins = ["utils.hook_screenshot", "utils.hook_reporte"]


@pytest.fixture
def driver():
    driver = crear_driver()
    logger.info("Navegador iniciado")

    yield driver

    driver.quit()
    logger.info("Navegador cerrado")


@pytest.fixture(autouse=True)
def registrar_test(request):
    logger.info("==== INICIO: %s", request.node.nodeid)
    yield
    logger.info("==== FIN: %s", request.node.nodeid)

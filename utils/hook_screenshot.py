import base64
import pathlib
from datetime import datetime

import pytest
import pytest_html

from utils.logger import logger

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CARPETA_CAPTURAS = RAIZ / "reports" / "screenshots"

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        logger.error("FALLÓ: %s", item.nodeid)
        driver = item.funcargs.get("driver")

        # Los tests de API no tienen navegador: sin este if, el hook rompe
        if driver is None:
            return

        CARPETA_CAPTURAS.mkdir(parents=True, exist_ok=True)
        # La consigna pide nombre del test + fecha/hora
        nombre_test = item.name.replace("[", "_").replace("]", "").replace(" ", "_")
        fecha_hora = datetime.now().strftime("%Y%m%d_%H%M%S")
        archivo = CARPETA_CAPTURAS / f"{nombre_test}_{fecha_hora}.png"

        driver.save_screenshot(str(archivo))
        logger.error("Captura guardada en %s", archivo)

        imagen = base64.b64encode(archivo.read_bytes()).decode("utf-8")
        # Se suma a los extras existentes en lugar de reemplazarlos
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.png(imagen, name="Screenshot"))
        report.extras = extras

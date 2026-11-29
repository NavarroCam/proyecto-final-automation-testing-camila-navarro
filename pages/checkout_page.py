from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    _FIRST_NAME = (By.ID, "first-name")
    _LAST_NAME = (By.ID, "last-name")
    _POSTAL_CODE = (By.ID, "postal-code")
    _CONTINUE_BUTTON = (By.ID, "continue")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    _SUBTOTAL_LABEL = (By.CLASS_NAME, "summary_subtotal_label")
    _TAX_LABEL = (By.CLASS_NAME, "summary_tax_label")
    _TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")
    _FINISH_BUTTON = (By.ID, "finish")

    _COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        super().__init__(driver)
        self.wait.until(EC.url_contains("checkout-step-one.html"))

    def completar_datos(self, nombre, apellido, codigo_postal):
        self._escribir(self._FIRST_NAME, nombre)
        self._escribir(self._LAST_NAME, apellido)
        self._escribir(self._POSTAL_CODE, codigo_postal)
        return self

    def continuar(self):
        self._clic(self._CONTINUE_BUTTON)
        return self

    def obtener_subtotal(self):
        return self._leer_importe(self._SUBTOTAL_LABEL)

    def obtener_impuestos(self):
        return self._leer_importe(self._TAX_LABEL)

    def obtener_total(self):
        return self._leer_importe(self._TOTAL_LABEL)

    def finalizar(self):
        self.wait.until(EC.element_to_be_clickable(self._FINISH_BUTTON))
        self._clic(self._FINISH_BUTTON)
        return self

    def obtener_mensaje_confirmacion(self):
        self.wait.until(EC.visibility_of_element_located(self._COMPLETE_HEADER))
        return self._texto(self._COMPLETE_HEADER)

    def obtener_mensaje_error(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self._ERROR_MESSAGE))
        except TimeoutException:
            return ""
        return self._texto(self._ERROR_MESSAGE)

    def _leer_importe(self, locator):
        self.wait.until(EC.visibility_of_element_located(locator))
        return float(self._texto(locator).split("$")[1])

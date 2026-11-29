"""Page Object del checkout: datos del comprador, resumen y confirmación."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException


class CheckoutPage:
    # Paso 1: datos del comprador
    _FIRST_NAME = (By.ID, "first-name")
    _LAST_NAME = (By.ID, "last-name")
    _POSTAL_CODE = (By.ID, "postal-code")
    _CONTINUE_BUTTON = (By.ID, "continue")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    # Paso 2: resumen
    _SUBTOTAL_LABEL = (By.CLASS_NAME, "summary_subtotal_label")
    _TAX_LABEL = (By.CLASS_NAME, "summary_tax_label")
    _TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")
    _FINISH_BUTTON = (By.ID, "finish")
    # Confirmación
    _COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.wait.until(EC.url_contains("checkout-step-one.html"))

    def completar_datos(self, nombre, apellido, codigo_postal):
        self.driver.find_element(*self._FIRST_NAME).send_keys(nombre)
        self.driver.find_element(*self._LAST_NAME).send_keys(apellido)
        self.driver.find_element(*self._POSTAL_CODE).send_keys(codigo_postal)
        return self

    def continuar(self):
        self.driver.find_element(*self._CONTINUE_BUTTON).click()
        return self

    def obtener_subtotal(self):
        """Subtotal sin impuestos, como número. Ej.: 'Item total: $29.99' -> 29.99"""
        return self._leer_importe(self._SUBTOTAL_LABEL)

    def obtener_impuestos(self):
        """Impuestos, como número. Ej.: 'Tax: $2.40' -> 2.4"""
        return self._leer_importe(self._TAX_LABEL)

    def obtener_total(self):
        """Total a pagar, como número. Ej.: 'Total: $32.39' -> 32.39"""
        return self._leer_importe(self._TOTAL_LABEL)

    def finalizar(self):
        self.wait.until(EC.element_to_be_clickable(self._FINISH_BUTTON)).click()
        return self

    def obtener_mensaje_confirmacion(self):
        return self.wait.until(EC.visibility_of_element_located(self._COMPLETE_HEADER)).text

    def obtener_mensaje_error(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self._ERROR_MESSAGE)).text
        except TimeoutException:
            return ""

    def _leer_importe(self, locator):
        """Lee un texto con '$' y devuelve el importe como float."""
        texto = self.wait.until(EC.visibility_of_element_located(locator)).text
        return float(texto.split("$")[1])

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    _USER_INPUT = (By.ID, "user-name")
    _PASS_INPUT = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login-button")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir(self):
        self.driver.get(self.URL)
        self.wait.until(EC.visibility_of_element_located(self._USER_INPUT))
        return self

    def completar_usuario(self, usuario):
        self._escribir(self._USER_INPUT, usuario)
        return self

    def completar_clave(self, clave):
        self._escribir(self._PASS_INPUT, clave)
        return self

    def hacer_clic_login(self):
        self._clic(self._LOGIN_BUTTON)
        return self

    def login_completo(self, usuario, clave):
        self.completar_usuario(usuario)
        self.completar_clave(clave)
        self.hacer_clic_login()
        return self

    def hay_error(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self._ERROR_MESSAGE))
            return True
        except TimeoutException:
            return False

    def boton_login_visible(self):
        self.wait.until(EC.visibility_of_element_located(self._LOGIN_BUTTON))
        return self._visible(self._LOGIN_BUTTON)

    def obtener_mensaje_error(self):
        if self.hay_error():
            return self._texto(self._ERROR_MESSAGE)
        return ""

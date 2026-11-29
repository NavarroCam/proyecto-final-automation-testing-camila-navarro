from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10, ignored_exceptions=[StaleElementReferenceException])

    def _reintentar(self, accion):
        return self.wait.until(lambda driver: [accion()])[0]

    def _clic(self, locator):
        self._reintentar(lambda: self.driver.find_element(*locator).click())

    def _escribir(self, locator, texto):
        def accion():
            campo = self.driver.find_element(*locator)
            campo.clear()
            campo.send_keys(texto)
        self._reintentar(accion)

    def _texto(self, locator):
        return self._reintentar(lambda: self.driver.find_element(*locator).text)

    def _textos(self, locator):
        return self._reintentar(lambda: [e.text for e in self.driver.find_elements(*locator)])

    def _visible(self, locator):
        return self._reintentar(lambda: self.driver.find_element(*locator).is_displayed())

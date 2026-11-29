from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    _CART_ITEMS = (By.CLASS_NAME, "cart_item")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _ITEM_BUTTON = (By.TAG_NAME, "button")
    _ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    _ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    _CHECKOUT_BUTTON = (By.ID, "checkout")
    _CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    def __init__(self, driver):
        super().__init__(driver)
        self.wait.until(EC.url_contains("cart.html"))
        self.wait.until(EC.presence_of_element_located(self._CHECKOUT_BUTTON))

    def obtener_cantidad_productos(self):
        return self._reintentar(lambda: len(self.driver.find_elements(*self._CART_ITEMS)))

    def obtener_nombres_productos(self):
        return self._textos(self._ITEM_NAMES)

    def obtener_precios_productos(self):
        return [float(precio.replace("$", "")) for precio in self._textos(self._ITEM_PRICES)]

    def obtener_contador_carrito(self):
        def accion():
            badges = self.driver.find_elements(*self._CART_BADGE)
            return int(badges[0].text) if badges else 0
        return self._reintentar(accion)

    def eliminar_producto(self, nombre):
        def accion():
            for item in self.driver.find_elements(*self._CART_ITEMS):
                if item.find_element(*self._ITEM_NAMES).text == nombre:
                    item.find_element(*self._ITEM_BUTTON).click()
                    return
            raise ValueError(f"No está en el carrito: {nombre}")
        self._reintentar(accion)
        self.wait.until(lambda d: nombre not in self.obtener_nombres_productos())
        return self

    def continuar_comprando(self):
        self._clic(self._CONTINUE_SHOPPING)
        from pages.inventory_page import InventoryPage
        return InventoryPage(self.driver)

    def ir_al_checkout(self):
        self._clic(self._CHECKOUT_BUTTON)
        from pages.checkout_page import CheckoutPage
        return CheckoutPage(self.driver)

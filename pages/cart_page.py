"""Page Object del carrito de compras."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    _CART_ITEMS = (By.CLASS_NAME, "cart_item")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _ITEM_BUTTON = (By.TAG_NAME, "button")
    _ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    _ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    _CHECKOUT_BUTTON = (By.ID, "checkout")
    _CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.wait.until(EC.url_contains("cart.html"))

    def obtener_cantidad_productos(self):
        return len(self.driver.find_elements(*self._CART_ITEMS))

    def obtener_nombres_productos(self):
        return [e.text for e in self.driver.find_elements(*self._ITEM_NAMES)]

    def obtener_precios_productos(self):
        return [float(e.text.replace("$", "")) for e in self.driver.find_elements(*self._ITEM_PRICES)]

    def obtener_contador_carrito(self):
        """Número del badge del carrito; 0 si quedó vacío."""
        badges = self.driver.find_elements(*self._CART_BADGE)
        return int(badges[0].text) if badges else 0

    def eliminar_producto(self, nombre):
        """Hace clic en 'Remove' del producto con ese nombre."""
        for item in self.driver.find_elements(*self._CART_ITEMS):
            if item.find_element(*self._ITEM_NAMES).text == nombre:
                item.find_element(*self._ITEM_BUTTON).click()
                # Espera a que el producto desaparezca de la lista
                self.wait.until(lambda d: nombre not in self.obtener_nombres_productos())
                return self
        raise ValueError(f"No está en el carrito: {nombre}")

    def continuar_comprando(self):
        self.driver.find_element(*self._CONTINUE_SHOPPING).click()
        from pages.inventory_page import InventoryPage
        return InventoryPage(self.driver)

    def ir_al_checkout(self):
        self.driver.find_element(*self._CHECKOUT_BUTTON).click()
        from pages.checkout_page import CheckoutPage
        return CheckoutPage(self.driver)

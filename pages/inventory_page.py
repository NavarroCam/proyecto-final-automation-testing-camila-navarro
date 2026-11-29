"""Page Object de la página de inventario"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException


class InventoryPage:
    _TITLE = (By.CLASS_NAME, "title")
    _PRODUCTS = (By.CLASS_NAME, "inventory_item")
    _PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    _PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")
    _PRODUCT_BUTTON = (By.TAG_NAME, "button")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    _SORT_SELECT = (By.CLASS_NAME, "product_sort_container")
    _MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    _LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        # Confirma que estamos en la página correcta
        self.wait.until(EC.url_contains("inventory.html"))

    def obtener_titulo(self):
        return self.driver.find_element(*self._TITLE).text

    def obtener_cantidad_productos(self):
        return len(self.driver.find_elements(*self._PRODUCTS))

    def obtener_nombres_productos(self):
        return [e.text for e in self.driver.find_elements(*self._PRODUCT_NAME)]

    def obtener_precio_producto(self, nombre):
        """Devuelve el precio (float) del producto con ese nombre."""
        producto = self._buscar_producto(nombre)
        precio = producto.find_element(*self._PRODUCT_PRICE).text
        return float(precio.replace("$", ""))

    def menu_visible(self):
        return self.driver.find_element(*self._MENU_BUTTON).is_displayed()

    def filtro_visible(self):
        return self.driver.find_element(*self._SORT_SELECT).is_displayed()

    def obtener_contador_carrito(self):
        """Número del badge del carrito; 0 si no hay productos."""
        try:
            return int(self.driver.find_element(*self._CART_BADGE).text)
        except NoSuchElementException:
            return 0

    def agregar_producto(self, nombre):
        """Hace clic en 'Add to cart' del producto con ese nombre."""
        self._buscar_producto(nombre).find_element(*self._PRODUCT_BUTTON).click()
        return self

    def ir_al_carrito(self):
        self.driver.find_element(*self._CART_LINK).click()
        from pages.cart_page import CartPage
        return CartPage(self.driver)

    def hacer_logout(self):
        self.driver.find_element(*self._MENU_BUTTON).click()
        self.wait.until(EC.element_to_be_clickable(self._LOGOUT_LINK)).click()
        from pages.login_page import LoginPage
        return LoginPage(self.driver)

    def _buscar_producto(self, nombre):
        for producto in self.driver.find_elements(*self._PRODUCTS):
            if producto.find_element(*self._PRODUCT_NAME).text == nombre:
                return producto
            
        raise ValueError(f"No se encontró el producto: {nombre}")

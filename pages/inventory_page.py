from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class InventoryPage(BasePage):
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
        super().__init__(driver)
        self.wait.until(EC.url_contains("inventory.html"))
        self.wait.until(EC.presence_of_all_elements_located(self._PRODUCTS))

    def obtener_titulo(self):
        return self._texto(self._TITLE)

    def obtener_cantidad_productos(self):
        return self._reintentar(lambda: len(self.driver.find_elements(*self._PRODUCTS)))

    def obtener_nombres_productos(self):
        return self._textos(self._PRODUCT_NAME)

    def obtener_precio_producto(self, nombre):
        def accion():
            precio = self._buscar_producto(nombre).find_element(*self._PRODUCT_PRICE).text
            return float(precio.replace("$", ""))
        return self._reintentar(accion)

    def menu_visible(self):
        return self._visible(self._MENU_BUTTON)

    def filtro_visible(self):
        return self._visible(self._SORT_SELECT)

    def obtener_contador_carrito(self):
        def accion():
            badges = self.driver.find_elements(*self._CART_BADGE)
            return int(badges[0].text) if badges else 0
        return self._reintentar(accion)

    def agregar_producto(self, nombre):
        self._reintentar(lambda: self._buscar_producto(nombre).find_element(*self._PRODUCT_BUTTON).click())
        return self

    def ir_al_carrito(self):
        self._clic(self._CART_LINK)
        from pages.cart_page import CartPage
        return CartPage(self.driver)

    def hacer_logout(self):
        self._clic(self._MENU_BUTTON)
        self.wait.until(EC.element_to_be_clickable(self._LOGOUT_LINK))
        self._clic(self._LOGOUT_LINK)
        from pages.login_page import LoginPage
        return LoginPage(self.driver)

    def _buscar_producto(self, nombre):
        for producto in self.driver.find_elements(*self._PRODUCTS):
            if producto.find_element(*self._PRODUCT_NAME).text == nombre:
                return producto
        raise ValueError(f"No se encontró el producto: {nombre}")

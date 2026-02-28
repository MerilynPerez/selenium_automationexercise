"""
pages/products_page.py
Page Object para la página de Productos.
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductsPage(BasePage):
    """Representa la página de listado de productos."""

    PRODUCTS_HEADING = (By.CSS_SELECTOR, "h2.title")
    PRODUCT_LIST     = (By.CSS_SELECTOR, ".features_items .product-image-wrapper")
    SEARCH_INPUT     = (By.ID, "search_product")
    SEARCH_BUTTON    = (By.ID, "submit_search")
    SEARCHED_HEADING = (By.CSS_SELECTOR, "h2.title.text-center")
    VIEW_PRODUCT_BTN = (By.CSS_SELECTOR, ".choose a")

    def open(self):
        self.navigate_to("/products")
        return self

    def is_products_page(self):
        return self.is_element_present(self.PRODUCTS_HEADING)

    def get_product_count(self):
        """Retorna la cantidad de productos listados."""
        self.wait_for_element(self.PRODUCT_LIST)
        return len(self.driver.find_elements(*self.PRODUCT_LIST))

    def search_product(self, keyword):
        self.type_text(self.SEARCH_INPUT, keyword)
        self.click(self.SEARCH_BUTTON)

    def get_search_results_count(self):
        return len(self.driver.find_elements(*self.PRODUCT_LIST))

    def view_first_product(self):
        buttons = self.driver.find_elements(*self.VIEW_PRODUCT_BTN)
        if buttons:
            buttons[0].click()

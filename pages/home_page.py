"""
pages/home_page.py
Page Object para la página principal de automationexercise.com
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    """Representa la página de inicio del sitio."""

    # ---- Localizadores ---- #
    LOGO          = (By.CSS_SELECTOR, "div#header img")
    NAV_HOME      = (By.CSS_SELECTOR, "a[href='/']")
    NAV_PRODUCTS  = (By.CSS_SELECTOR, "a[href='/products']")
    NAV_CART      = (By.CSS_SELECTOR, "a[href='/view_cart']")
    NAV_LOGIN     = (By.CSS_SELECTOR, "a[href='/login']")
    NAV_SIGNUP    = (By.CSS_SELECTOR, "a[href='/login']")          # misma URL
    SLIDER_BANNER = (By.CSS_SELECTOR, "#slider")
    FEATURES_SECTION = (By.CSS_SELECTOR, ".features_items")
    FOOTER        = (By.CSS_SELECTOR, "footer")
    SUBSCRIPTION_EMAIL = (By.ID, "susbscribe_email")
    SUBSCRIPTION_BTN   = (By.ID, "subscribe")
    SUBSCRIPTION_MSG   = (By.CSS_SELECTOR, "#success-subscribe .alert-success")

    def open(self):
        self.navigate_to("/")
        return self

    def is_logo_visible(self):
        return self.is_element_present(self.LOGO)

    def go_to_products(self):
        self.click(self.NAV_PRODUCTS)

    def go_to_login(self):
        self.click(self.NAV_LOGIN)

    def go_to_cart(self):
        self.click(self.NAV_CART)

    def subscribe_with_email(self, email):
        """Suscripción en el footer."""
        self.scroll_to_element(self.FOOTER)
        self.type_text(self.SUBSCRIPTION_EMAIL, email)
        self.click(self.SUBSCRIPTION_BTN)

    def get_subscription_message(self):
        return self.get_text(self.SUBSCRIPTION_MSG)

    def is_features_section_visible(self):
        return self.is_element_present(self.FEATURES_SECTION)

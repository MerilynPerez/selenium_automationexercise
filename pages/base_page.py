"""
pages/base_page.py
Clase base con métodos reutilizables para todas las páginas (Page Object Model).
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException


class BasePage:
    """Clase base que encapsula operaciones comunes de Selenium."""

    BASE_URL = "https://automationexercise.com"
    DEFAULT_TIMEOUT = 15

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

    # ------------------------------------------------------------------ #
    #  Métodos de navegación                                               #
    # ------------------------------------------------------------------ #
    def navigate_to(self, path=""):
        """Navega a una URL relativa del sitio base."""
        self.driver.get(f"{self.BASE_URL}{path}")

    def get_title(self):
        return self.driver.title

    def get_current_url(self):
        return self.driver.current_url

    # ------------------------------------------------------------------ #
    #  Esperas explícitas                                                  #
    # ------------------------------------------------------------------ #
    def wait_for_element(self, locator, timeout=None):
        """Espera hasta que el elemento sea visible y lo devuelve."""
        t = timeout or self.DEFAULT_TIMEOUT
        return WebDriverWait(self.driver, t).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator, timeout=None):
        """Espera hasta que el elemento sea clicable."""
        t = timeout or self.DEFAULT_TIMEOUT
        return WebDriverWait(self.driver, t).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_url_contains(self, partial_url, timeout=None):
        t = timeout or self.DEFAULT_TIMEOUT
        return WebDriverWait(self.driver, t).until(
            EC.url_contains(partial_url)
        )

    def is_element_present(self, locator, timeout=5):
        """Retorna True si el elemento aparece antes de que venza el timeout."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    # ------------------------------------------------------------------ #
    #  Interacciones básicas                                               #
    # ------------------------------------------------------------------ #
    def click(self, locator):
        self.wait_for_clickable(locator).click()

    def type_text(self, locator, text):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.wait_for_element(locator).text

    def scroll_to_element(self, locator):
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        return element

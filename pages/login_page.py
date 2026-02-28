"""
pages/login_page.py
Page Object para las páginas de Login y Registro.
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Representa la página de login / signup."""

    # ---- Login localizadores ---- #
    LOGIN_EMAIL    = (By.CSS_SELECTOR, "input[data-qa='login-email']")
    LOGIN_PASSWORD = (By.CSS_SELECTOR, "input[data-qa='login-password']")
    LOGIN_BUTTON   = (By.CSS_SELECTOR, "button[data-qa='login-button']")
    LOGIN_ERROR    = (By.CSS_SELECTOR, "p[style*='color: red']")

    # ---- Signup localizadores ---- #
    SIGNUP_NAME    = (By.CSS_SELECTOR, "input[data-qa='signup-name']")
    SIGNUP_EMAIL   = (By.CSS_SELECTOR, "input[data-qa='signup-email']")
    SIGNUP_BUTTON  = (By.CSS_SELECTOR, "button[data-qa='signup-button']")

    # ---- Encabezado ---- #
    LOGIN_HEADING  = (By.XPATH, "//h2[text()='Login to your account']")
    SIGNUP_HEADING = (By.XPATH, "//h2[text()='New User Signup!']")

    def open(self):
        self.navigate_to("/login")
        return self

    def is_login_form_visible(self):
        return self.is_element_present(self.LOGIN_HEADING)

    def is_signup_form_visible(self):
        return self.is_element_present(self.SIGNUP_HEADING)

    def login(self, email, password):
        """Realiza el flujo completo de inicio de sesión."""
        self.type_text(self.LOGIN_EMAIL, email)
        self.type_text(self.LOGIN_PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def get_login_error(self):
        return self.get_text(self.LOGIN_ERROR)

    def fill_signup_name_and_email(self, name, email):
        self.type_text(self.SIGNUP_NAME, name)
        self.type_text(self.SIGNUP_EMAIL, email)
        self.click(self.SIGNUP_BUTTON)

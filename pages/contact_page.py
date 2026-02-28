"""
pages/contact_page.py
Page Object para la página de Contacto.
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ContactPage(BasePage):
    """Representa la página de formulario de contacto."""

    HEADING       = (By.CSS_SELECTOR, "h2.title.text-center")
    NAME_INPUT    = (By.CSS_SELECTOR, "input[data-qa='name']")
    EMAIL_INPUT   = (By.CSS_SELECTOR, "input[data-qa='email']")
    SUBJECT_INPUT = (By.CSS_SELECTOR, "input[data-qa='subject']")
    MESSAGE_INPUT = (By.CSS_SELECTOR, "textarea[data-qa='message']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "input[data-qa='submit-button']")
    SUCCESS_MSG   = (By.CSS_SELECTOR, ".status.alert.alert-success")

    def open(self):
        self.navigate_to("/contact_us")
        return self

    def is_contact_form_visible(self):
        return self.is_element_present(self.HEADING)

    def submit_contact_form(self, name, email, subject, message):
        self.type_text(self.NAME_INPUT, name)
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.SUBJECT_INPUT, subject)
        self.type_text(self.MESSAGE_INPUT, message)
        self.click(self.SUBMIT_BUTTON)
        # El sitio muestra un alert de confirmación del navegador
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
        except Exception:
            pass

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MSG)

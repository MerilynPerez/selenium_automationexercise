"""
tests/test_contact.py
=====================
Escenario 4: Formulario de Contacto
-------------------------------------
Casos de prueba:
  TC16 - La página de contacto carga correctamente.
  TC17 - El formulario de contacto es visible.
  TC18 - Envío del formulario con datos válidos muestra mensaje de éxito.
"""
import pytest
from pages.contact_page import ContactPage


class TestContactForm:

    def test_TC16_contact_page_loads(self, driver):
        contact = ContactPage(driver)
        contact.open()
        assert "/contact_us" in contact.get_current_url(), "[TC16] URL incorrecta"

    def test_TC17_contact_form_is_visible(self, driver):
        contact = ContactPage(driver)
        contact.open()
        assert contact.is_contact_form_visible(), "[TC17] Formulario de contacto no visible"

    def test_TC18_submit_contact_form_success(self, driver):
        contact = ContactPage(driver)
        contact.open()
        contact.submit_contact_form(
            name    ="Selenium Tester",
            email   ="tester@automation.com",
            subject ="Prueba automatizada con Selenium",
            message ="Este es un mensaje de prueba enviado automáticamente.",
        )
        msg = contact.get_success_message()
        assert "Success" in msg, f"[TC18] Mensaje de éxito no encontrado. Obtenido: '{msg}'"

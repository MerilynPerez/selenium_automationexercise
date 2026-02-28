"""
tests/test_home_page.py
======================
Escenario 1: Validación de la Página de Inicio
----------------------------------------------
Casos de prueba:
  TC01 - Verificar que la página carga correctamente (título correcto).
  TC02 - Verificar que el logo es visible.
  TC03 - Verificar que la sección de productos destacados es visible.
  TC04 - Verificar la suscripción al newsletter.
  TC05 - Verificar la navegación al menú "Products".
"""
import pytest
from pages.home_page import HomePage


class TestHomePage:
    """Suite de pruebas para la página de inicio."""

    def test_TC01_page_title_is_correct(self, driver):
        """
        Precondición : Navegador abierto.
        Pasos        : Navegar a https://automationexercise.com
        Dato entrada : URL base
        Resultado esp: El título contiene 'Automation Exercise'
        """
        home = HomePage(driver)
        home.open()

        title = home.get_title()
        assert "Automation Exercise" in title, (
            f"[TC01] Título inesperado: '{title}'"
        )

    def test_TC02_logo_is_visible(self, driver):
        """
        Precondición : Página de inicio cargada.
        Pasos        : Verificar presencia del logo.
        Resultado esp: El logo es visible en el header.
        """
        home = HomePage(driver)
        home.open()

        assert home.is_logo_visible(), "[TC02] El logo no es visible"

    def test_TC03_features_section_visible(self, driver):
        """
        Precondición : Página de inicio cargada.
        Resultado esp: La sección '.features_items' es visible.
        """
        home = HomePage(driver)
        home.open()

        assert home.is_features_section_visible(), (
            "[TC03] La sección de productos destacados no es visible"
        )

    def test_TC04_newsletter_subscription(self, driver):
        """
        Precondición : Página de inicio cargada.
        Pasos        : Hacer scroll al footer, ingresar email, click Subscribe.
        Dato entrada : test@example.com
        Resultado esp: Mensaje de éxito visible.
        """
        home = HomePage(driver)
        home.open()
        home.subscribe_with_email("test_selenium@example.com")

        msg = home.get_subscription_message()
        assert "You have been successfully subscribed!" in msg, (
            f"[TC04] Mensaje de suscripción inesperado: '{msg}'"
        )

    def test_TC05_navigate_to_products(self, driver):
        """
        Precondición : Página de inicio cargada.
        Pasos        : Hacer click en 'Products' en la barra de navegación.
        Resultado esp: URL contiene '/products'.
        """
        home = HomePage(driver)
        home.open()
        home.go_to_products()

        home.wait_for_url_contains("/products")
        assert "/products" in home.get_current_url(), (
            "[TC05] No navegó a la página de productos"
        )

"""
tests/test_products.py
======================
Escenario 3: Catálogo de Productos y Búsqueda
----------------------------------------------
Casos de prueba:
  TC11 - La página de productos carga correctamente.
  TC12 - Se listan productos (conteo > 0).
  TC13 - La búsqueda por 'dress' retorna resultados.
  TC14 - Búsqueda de término inexistente retorna 0 resultados.
  TC15 - Click en 'View Product' lleva al detalle del producto.
"""
import pytest
from pages.products_page import ProductsPage


class TestProducts:

    def test_TC11_products_page_loads(self, driver):
        products = ProductsPage(driver)
        products.open()
        assert products.is_products_page(), "[TC11] Página de productos no cargó"
        assert "/products" in products.get_current_url(), "[TC11] URL incorrecta"

    def test_TC12_products_are_listed(self, driver):
        products = ProductsPage(driver)
        products.open()
        count = products.get_product_count()
        assert count > 0, f"[TC12] No se encontraron productos. Count={count}"

    def test_TC13_search_returns_results(self, driver):
        products = ProductsPage(driver)
        products.open()
        products.search_product("dress")
        count = products.get_search_results_count()
        assert count > 0, f"[TC13] Búsqueda 'dress' no retornó resultados. Count={count}"

    def test_TC14_search_no_results(self, driver):
        products = ProductsPage(driver)
        products.open()
        products.search_product("xyzabcnotexist99999")
        count = products.get_search_results_count()
        assert count == 0, f"[TC14] Se esperaban 0 resultados pero se obtuvieron {count}"

    def test_TC15_view_product_detail(self, driver):
        products = ProductsPage(driver)
        products.open()
        products.view_first_product()
        products.wait_for_url_contains("/product_details/")
        assert "/product_details/" in products.get_current_url(), (
            "[TC15] No redirigió al detalle del producto"
        )

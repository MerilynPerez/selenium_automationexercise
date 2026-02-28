"""
Configuración global de pytest y fixtures compartidos.
"""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from utils.report_manager import ReportManager


def pytest_configure(config):
    """Configura el reporte HTML de pytest."""
    config._metadata = {
        "Proyecto": "Automation Exercise - Selenium Tests",
        "Sitio Web": "https://automationexercise.com",
        "Lenguaje": "Python 3",
        "Framework": "Pytest + Selenium WebDriver",
    }


@pytest.fixture(scope="function")
def driver():
    """
    Fixture que inicializa y cierra el WebDriver para cada prueba.
    Scope 'function' garantiza un navegador limpio por cada test.
    """
    options = Options()
    #options.add_argument("--headless")          # Sin interfaz gráfica
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)                  # Espera implícita global: 10 s

    yield driver                                # Entrega el driver al test

    driver.quit()                               # Cierre garantizado al terminar


@pytest.fixture(scope="session")
def report():
    """Fixture de sesión para el gestor de reportes."""
    manager = ReportManager()
    yield manager
    manager.save()

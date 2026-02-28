# Automatización de Pruebas con Selenium — Automation Exercise

## Información General

| Campo | Detalle |
|---|---|
| **Sitio web** | https://automationexercise.com |
| **Lenguaje** | Python 3.9+ |
| **Framework** | Pytest + Selenium WebDriver 4 |
| **Patrón** | Page Object Model (POM) |
| **Reporte** | pytest-html + ReportManager propio |

---

## Estructura del Proyecto

```
selenium_automationexercise/
│
├── conftest.py                  # Fixtures globales de pytest (driver, report)
├── pytest.ini                   # Configuración de pytest y opciones
├── requirements.txt             # Dependencias del proyecto
│
├── pages/                       # Page Object Model
│   ├── base_page.py             # Clase base con métodos reutilizables
│   ├── home_page.py             # Página de inicio
│   ├── login_page.py            # Página de login / registro
│   ├── products_page.py         # Página de catálogo de productos
│   └── contact_page.py          # Página de contacto
│
├── tests/                       # Casos de prueba
│   ├── test_home_page.py        # TC01 – TC05
│   ├── test_login.py            # TC06 – TC10
│   ├── test_products.py         # TC11 – TC15
│   └── test_contact.py          # TC16 – TC18
│
├── utils/
│   └── report_manager.py        # Generador de reportes JSON + HTML
│
└── reports/                     # Reportes generados (auto-creado)
    ├── pytest_report.html
    └── test_results.json
```

---

## Configuración del Entorno

### 1. Prerrequisitos

- Python 3.9 o superior instalado
- Google Chrome instalado (versión reciente)
- `pip` actualizado

### 2. Instalación

```bash
# Clonar / descargar el proyecto
cd selenium_automationexercise

# Crear entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate          # Linux / macOS
venv\Scripts\activate             # Windows

# Instalar dependencias
pip install -r requirements.txt
```

> **Nota:** `webdriver-manager` descarga automáticamente el ChromeDriver correcto.  
> Si prefieres ChromeDriver manual, colócalo en el PATH del sistema.

---

## Escenarios y Casos de Prueba

### Escenario 1 — Página de Inicio (`test_home_page.py`)

| ID | Caso de Prueba | Datos de Entrada | Resultado Esperado |
|----|---------------|------------------|--------------------|
| TC01 | Título correcto | URL base | Título contiene "Automation Exercise" |
| TC02 | Logo visible | — | Logo presente en header |
| TC03 | Sección features visible | — | `.features_items` en pantalla |
| TC04 | Suscripción newsletter | test_selenium@example.com | Mensaje de éxito visible |
| TC05 | Navegar a Products | — | URL contiene "/products" |

### Escenario 2 — Login y Registro (`test_login.py`)

| ID | Caso de Prueba | Datos de Entrada | Resultado Esperado |
|----|---------------|------------------|--------------------|
| TC06 | Página login carga | URL /login | URL correcta y título válido |
| TC07 | Ambos formularios visibles | — | Login y Signup presentes |
| TC08 | Login con datos inválidos | noexiste@fake.com / wrongpassword | Mensaje de error visible |
| TC09 | Login exitoso | cuenta válida | Redirección al home |
| TC10 | Formulario registro presente | — | Campos nombre y email visibles |

### Escenario 3 — Catálogo de Productos (`test_products.py`)

| ID | Caso de Prueba | Datos de Entrada | Resultado Esperado |
|----|---------------|------------------|--------------------|
| TC11 | Página productos carga | URL /products | Heading y URL correctos |
| TC12 | Productos listados | — | Conteo > 0 |
| TC13 | Búsqueda con resultados | "dress" | Al menos 1 resultado |
| TC14 | Búsqueda sin resultados | "xyzabcnotexist99999" | 0 resultados |
| TC15 | Ver detalle producto | — | URL contiene /product_details/ |

### Escenario 4 — Formulario de Contacto (`test_contact.py`)

| ID | Caso de Prueba | Datos de Entrada | Resultado Esperado |
|----|---------------|------------------|--------------------|
| TC16 | Página contacto carga | URL /contact_us | URL correcta |
| TC17 | Formulario visible | — | Heading de contacto presente |
| TC18 | Envío formulario exitoso | Nombre, email, asunto, mensaje | Mensaje "Success!" visible |

---

## Ejecución de Pruebas

```bash
# Ejecutar TODAS las pruebas (genera reporte automático)
pytest

# Ejecutar solo una suite específica
pytest tests/test_home_page.py
pytest tests/test_login.py
pytest tests/test_products.py
pytest tests/test_contact.py

# Ejecutar un caso de prueba específico
pytest tests/test_home_page.py::TestHomePage::test_TC01_page_title_is_correct

# Modo verbose con salida detallada
pytest -v

# Con reporte HTML personalizado
pytest --html=reports/mi_reporte.html --self-contained-html
```

---

## Reportes

Después de ejecutar las pruebas se generan dos reportes en `reports/`:

1. **`pytest_report.html`** — Reporte nativo de pytest-html con detalles de cada test.
2. **`test_results.json`** — Datos JSON para integración con otras herramientas.

Para abrir el reporte HTML:
```bash
# Linux/macOS
open reports/pytest_report.html

# Windows
start reports/pytest_report.html
```

---

## Arquitectura — Page Object Model (POM)

El proyecto usa el patrón **Page Object Model** para separar la lógica de prueba de la interacción con el DOM:

```
Test (qué probar)  →  Page Object (cómo interactuar)  →  WebDriver (Selenium)
```

Beneficios:
- **Mantenibilidad**: Si cambia el HTML, solo se actualiza el Page Object.
- **Reutilización**: Los métodos se reutilizan entre múltiples pruebas.
- **Legibilidad**: Los tests describen comportamiento, no selectores CSS.

---

## Esperas en Selenium

| Tipo | Implementación | Cuándo usarlo |
|------|---------------|---------------|
| **Implícita** | `driver.implicitly_wait(10)` en conftest.py | Carga general de elementos |
| **Explícita** | `WebDriverWait(driver, 15).until(EC.visibility_of_element_located(...))` | Elementos dinámicos / ajax |

---

## Notas para el Video de Demostración

Para mostrar el funcionamiento con interfaz gráfica (no headless), comenta la línea en `conftest.py`:

```python
# options.add_argument("--headless")   ← comentar esta línea
```

Y ejecuta:
```bash
pytest tests/ -v
```

---

## Dependencias Principales

| Paquete | Versión | Propósito |
|---------|---------|-----------|
| selenium | 4.18.1 | WebDriver y automatización |
| pytest | 8.1.1 | Framework de pruebas |
| pytest-html | 4.1.1 | Reporte HTML de resultados |
| webdriver-manager | 4.0.1 | Gestión automática de ChromeDriver |

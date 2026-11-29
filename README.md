# Proyecto Final – Automation Testing

![CI](https://github.com/NavarroCam/proyecto-final-automation-testing-camila-navarro/actions/workflows/ci.yml/badge.svg)

Framework de automatización de pruebas en Python para el curso **Automation Testing** de Talento Tech.
Prueba la interfaz de [SauceDemo](https://www.saucedemo.com) con Selenium y la API pública
[JSONPlaceholder](https://jsonplaceholder.typicode.com) con Requests, genera reportes HTML con capturas
y registra cada paso en un log.

## Propósito

- Automatizar flujos completos de un e-commerce: login, catálogo, carrito, checkout y logout.
- Validar endpoints REST (GET, POST, PUT, PATCH, DELETE) en sus 5 niveles: status, headers, estructura, contenido y tiempo.
- Dejar evidencia clara de cada ejecución: reporte HTML, capturas de los fallos y log detallado.

## Tecnologías

| Herramienta | Uso |
| --- | --- |
| Python 3.10+ | Lenguaje |
| Pytest | Framework de testing, fixtures, markers y parametrización |
| Selenium WebDriver | Pruebas de UI |
| Requests | Pruebas de API |
| pytest-html | Reporte HTML |
| Faker | Datos aleatorios realistas |
| Behave | Escenarios BDD en Gherkin |
| GitHub Actions | Integración continua |

## Estructura

```text
proyecto-final-automation-testing-camila-navarro/
├── .github/workflows/ci.yml     # pipeline de CI (GitHub Actions)
├── datos/                       # datos de prueba externos
│   ├── login.csv
│   └── productos.json
├── features/                    # escenarios BDD (Behave)
│   ├── steps/                   # código de cada paso Gherkin
│   ├── environment.py           # hooks: navegador y capturas
│   ├── login.feature
│   └── carrito.feature
├── logs/                        # un log por ejecución (se genera al ejecutar)
├── pages/                       # Page Objects
│   ├── base_page.py             # esperas y reintentos comunes
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── reports/                     # report.html y screenshots/ (se generan al ejecutar)
├── tests/                       # tests de UI
│   ├── test_login.py
│   ├── test_inventario.py
│   ├── test_carrito.py
│   ├── test_checkout.py
│   └── test_logout.py
├── tests_api/                   # tests de API
│   ├── conftest.py              # URL base y fixtures de API
│   └── test_posts_api.py
├── tests_behave/                # ejecuta Behave desde Pytest
├── utils/
│   ├── datos.py                 # lectores de CSV/JSON y Faker
│   ├── logger.py                # logger
│   ├── navegador.py             # crea Chrome
│   ├── hook_screenshot.py       # captura en fallos
│   └── hook_reporte.py          # título del reporte HTML
├── .gitignore
├── behave.ini
├── conftest.py                  # fixtures y registro de los hooks de utils/
├── pytest.ini                   # opciones, reporte y markers
├── README.md
└── requirements.txt
```

Los tests no conocen selectores: usan los métodos de las clases de `pages/` (Page Object Model).
Los datos viven en `datos/` y se cargan con `utils/datos.py`.

## Instalación

Requisitos: Python 3.10 o superior y Google Chrome.

```bash
git clone https://github.com/NavarroCam/proyecto-final-automation-testing-camila-navarro.git
cd proyecto-final-automation-testing-camila-navarro
python -m venv .venv
# Windows: .venv\Scripts\activate    |    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecución

```bash
pytest -v                       # toda la suite (UI + API) con reporte HTML
pytest tests/                   # solo UI
pytest tests_api/               # solo API
pytest -m smoke                 # pruebas críticas
pytest -m "ui and regression"   # UI de regresión
behave                          # escenarios BDD
pytest tests_behave/            # Behave desde Pytest
```

Para correr Chrome sin ventana: `HEADLESS=1 pytest` (en PowerShell: `$env:HEADLESS="1"; pytest`).
En GitHub Actions corre sin ventana automáticamente, porque ahí existe la variable `CI`.

| Marker | Qué agrupa |
| --- | --- |
| `ui` | Tests de interfaz |
| `api` | Tests de API |
| `smoke` | Críticos y rápidos |
| `regression` | Regresión completa |
| `e2e` | Flujos de punta a punta (compra completa, ciclo de vida de un post) |
| `bdd` | Suite de Behave |

## Casos de prueba

**UI (SauceDemo):** login exitoso · login parametrizado desde CSV (3 usuarios válidos y 4 escenarios negativos) ·
catálogo de productos · agregar productos desde JSON · eliminar un producto del carrito ·
compra completa con datos de Faker y total = subtotal + impuestos · checkout sin datos (negativo) · logout.

**API (JSONPlaceholder):** GET de un post y de la lista · GET parametrizado · POST · PUT · DELETE ·
GET de un id inexistente (404) · ciclo de vida encadenado POST → PATCH → DELETE.

## Cómo interpretar los reportes

- **`reports/report.html`**: abrilo en el navegador. Arriba está el resumen (passed, failed, duración total)
  y los filtros por estado. Cada fila es un test con su resultado y duración; al desplegar uno fallido se ve
  el error, el traceback y la **captura de pantalla**.
- **`reports/screenshots/`**: una imagen por test de UI fallido, con nombre `test_AAAAMMDD_HHMMSS.png`.
- **`logs/log_DDMMAAAA_HHMMSS.log`**: un archivo por ejecución, paso a paso con fecha, hora y nivel. Buscá `ERROR` para encontrar
  qué test falló y dónde quedó su captura.
- **`reports/behave.html` / `behave.json`**: resultado de los escenarios BDD.
- **En GitHub Actions**: pestaña *Actions* → la ejecución → sección *Artifacts* para descargar `reportes` y `logs`.

## Autora

Camila Navarro – Talento Tech, Automation Testing.

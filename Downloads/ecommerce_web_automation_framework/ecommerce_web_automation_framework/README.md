# Framework de Automatización de Pruebas para E-commerce

Framework de automatización de pruebas de interfaz de usuario (UI) y pruebas end-to-end (E2E) para la aplicación de demostración nopCommerce. Está desarrollado utilizando Python, Selenium WebDriver, Pytest y el patrón de diseño Page Object Model (POM).

**Aplicación utilizada para las pruebas:** https://demo.nopcommerce.com/

## Escenarios de prueba implementados

1. Inicio de sesión con credenciales válidas (requiere una cuenta creada previamente en el sitio de demostración).
2. Validación del inicio de sesión con credenciales incorrectas.
3. Búsqueda de productos en la tienda.
4. Agregar un producto al carrito de compras.
5. Validar que el producto seleccionado aparezca correctamente en el carrito.
6. Verificar los mensajes de validación al enviar el formulario de registro con campos obligatorios vacíos.

## Tecnologías y herramientas utilizadas

- Python 3.10 o superior
- Selenium WebDriver 4
- Pytest: framework
- python-dotenv
- Git y GitHub

## Estructura del proyecto

```text
ecommerce_web_automation_framework/
│
├── pages/
│   ├── base_page.py
│   ├── home_page.py
│   ├── login_page.py
│   ├── search_page.py
│   ├── product_page.py
│   ├── cart_page.py
│   └── register_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_search_and_cart.py
│   └── test_form_validation.py
│
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
└── requirements.txt
```

### Descripción de las carpetas y archivos

- **pages/:** contiene las clases que representan las páginas de la aplicación. Cada clase centraliza los localizadores y las acciones disponibles en su respectiva página.
- **tests/:** contiene los casos de prueba automatizados organizados por funcionalidad.
- **conftest.py:** configura los fixtures de Pytest, la inicialización del navegador y las variables necesarias para ejecutar las pruebas.
- **pytest.ini:** contiene la configuración general de Pytest y las categorías de pruebas.
- **requirements.txt:** incluye las dependencias necesarias para ejecutar el proyecto.
- **.env.example:** proporciona una plantilla para configurar las variables de entorno.
- **.gitignore:** especifica los archivos y carpetas que no deben incluirse en el repositorio de GitHub.

## Instalación y configuración

### 1. Instalar Python

Instalar Python versión 3.10 o superior.

### 2. Crear y activar un entorno virtual

Desde la terminal, ejecutar:

```bash
python -m venv .venv
```

Activar el entorno virtual según el sistema operativo:

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 3. Instalar las dependencias

Ejecutar el siguiente comando desde la raíz del proyecto:

```bash
pip install -r requirements.txt
```
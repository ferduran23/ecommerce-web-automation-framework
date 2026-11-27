# E-commerce Web Automation Framework

## Descripción
Proyecto de automatización de pruebas End-to-End (E2E) para la plataforma [nopCommerce Demo](https://demo.nopcommerce.com/), desarrollado con Python, Selenium WebDriver y Pytest.

El objetivo es validar funcionalidades clave de una aplicación de comercio electrónico mediante pruebas automatizadas, aplicando el patrón de diseño Page Object Model (POM).

## Tecnologías
- **Python** – Lenguaje de programación.
- **Selenium WebDriver** – Automatización de pruebas web.
- **Pytest** – Ejecución y organización de pruebas.
- **Git & GitHub** – Control de versiones y gestión del proyecto.

## Escenarios de prueba
- Inicio de sesión con credenciales válidas e inválidas.
- Búsqueda de productos.
- Agregar productos al carrito de compras.
- Validación del contenido del carrito.
- Validación de mensajes de error en el formulario de registro.

## Estructura del proyecto
```text
ecommerce_web_automation_framework/
├── pages/       # Page Object Model
├── tests/       # Casos de prueba automatizados
├── conftest.py  # Fixtures y configuración de Pytest
├── pytest.ini   # Configuración de Pytest
├── requirements.txt
└── README.md
```

## Instalación y ejecución

1. Clonar el repositorio:
```bash
git clone https://github.com/ferduran23/ecommerce-web-automation-framework.git
```

2. Instalar las dependencias:
```bash
pip install -r requirements.txt
```

3. Ejecutar las pruebas:
```bash
pytest -v
```

## Enfoque de QA
El proyecto aplica:
- Page Object Model (POM).
- Explicit Waits para sincronización.
- Assertions para validar resultados esperados.
- Separación entre lógica de automatización y casos de prueba.

## Objetivo profesional
Fortalecer mis habilidades en **QA Automation**, desarrollando pruebas automatizadas para aplicaciones web y aplicando buenas prácticas de diseño, mantenimiento y validación de software.

# Taller SQA - Automatización de Pruebas con Selenium

## Descripción

Este proyecto fue desarrollado como parte del taller de Aseguramiento de la Calidad de Software (SQA). Su propósito es aplicar conceptos de automatización funcional utilizando Selenium y Python, siguiendo buenas prácticas de desarrollo y pruebas automatizadas.

La implementación utiliza el patrón de diseño Page Object Model (POM), permitiendo una estructura organizada, reutilizable y fácil de mantener.

## Objetivos

* Automatizar pruebas funcionales de aplicaciones web.
* Implementar el patrón Page Object Model (POM).
* Aplicar buenas prácticas de testing automatizado.
* Utilizar esperas explícitas para mejorar la estabilidad de las pruebas.
* Gestionar dependencias mediante entornos virtuales.
* Controlar versiones utilizando Git y GitHub.

## Tecnologías Utilizadas

* Python 3.14
* Selenium WebDriver
* Pytest
* Pytest-xdist
* WebDriver Manager
* Git
* GitHub
* Visual Studio Code

## Estructura del Proyecto

```text
Taller SQA/
│
├── conftest.py
│
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   └── login_page.py
│
├── tests/
│   ├── __init__.py
│   └── tests_smoke/
│       ├── __init__.py
│       └── test_login.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Patrón Page Object Model (POM)

El proyecto utiliza el patrón Page Object Model para separar la lógica de interacción con la interfaz de usuario de los casos de prueba.

### Beneficios

* Mayor mantenibilidad.
* Reutilización de código.
* Menor duplicación.
* Mejor organización del proyecto.
* Escalabilidad para futuras pruebas.

## Buenas Prácticas Implementadas

* Uso de localizadores estables mediante IDs y CSS Selectors.
* Implementación de esperas explícitas con WebDriverWait.
* Separación de lógica de páginas y pruebas.
* Independencia entre casos de prueba.
* Uso de entornos virtuales para aislar dependencias.
* Control de versiones mediante Git.

## Instalación

Clonar el repositorio:

```bash
git clone <url-del-repositorio>
cd Taller-SQA
```

Crear entorno virtual:

```bash
python -m venv venv
```

Activar entorno virtual:

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución de Pruebas

Ejecutar todas las pruebas:

```bash
pytest
```

Ejecutar pruebas en paralelo:

```bash
pytest -n auto
```

## Métricas Consideradas

### Funcionales

* Tasa de fallo por suite.
* Tiempo medio de ejecución.
* Cobertura de flujos críticos.

### Rendimiento

* Throughput (solicitudes por segundo).
* Percentiles P90, P95 y P99.

### Seguridad

* Número de vulnerabilidades detectadas.
* Nivel de severidad de las vulnerabilidades.

## Autor

Azkill

Proyecto desarrollado con fines académicos.

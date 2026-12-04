# Codificador de caracteres duplicados (TDD con `pytest`)

Proyecto en Python desarrollado con enfoque **Test-Driven Development (TDD)**, utilizando `pytest`, `markers`, `coverage` / `pytest-cov` y control de versiones con Git y VS Code.

## Enunciado del ejercicio

El objetivo de este ejercicio es convertir una cadena de texto en una nueva cadena donde cada carácter se transforma en:

* `(` si el carácter aparece **una sola vez** en la cadena original.
* `)` si el carácter aparece **más de una vez** en la cadena original.

Se debe **ignorar la capitalización** (mayúsculas y minúsculas) al determinar si un carácter está duplicado (por ejemplo, `'S'` y `'s'` se consideran el mismo carácter).

### Ejemplos

* `"din"`      => `"((("`
* `"recede"`   => `"()()()"`
* `"Success"`  => `")())())"`
* `"(( @"`     => `"))(("`

> **Nota:** en los mensajes de aserción de algunos idiomas o pruebas, si lees *"It Should encode XXX"*, `XXX` es el resultado esperado, no la entrada.

---

## Estructura del proyecto

* `src/`: código fuente de la solución.
* `tst/` o `test/`: pruebas unitarias con `pytest`.
* `pytest.ini`: configuración de `pytest` y registro de `markers` personalizados.
* `requirements.txt` (o `requirement.txt`): lista de dependencias del proyecto.
* `.gitignore`: archivos y directorios excluidos de Git.
* `README.md`: documentación general y guía de ejecución.

---

## Instalación y descarga de dependencias

1. Crea y activa el entorno virtual en la carpeta del proyecto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Actualiza `pip` y descarga/instala las dependencias desde el archivo de requisitos:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

*(Si tu repositorio utiliza `requirement.txt` en singular, ejecuta `pip install -r requirement.txt`.)*

---

## Ejecutar pruebas con `pytest` y `markers`

Con el entorno virtual activado y situado en la carpeta del proyecto:

* Ejecutar toda la suite de pruebas:

```powershell
pytest
```

* Ejecutar con salida detallada (`-v`):

```powershell
pytest -v
```

* Consultar los marcadores (`markers`) registrados en `pytest.ini`:

```powershell
pytest --markers
```

* Filtrar y ejecutar solo las pruebas de un marcador concreto:

```powershell
pytest -v -m "nombre_del_marcador"
```

* Combinar expresiones de marcadores (por ejemplo, excluir pruebas lentas o combinar condiciones):

```powershell
pytest -v -m "not slow"
pytest -v -m "unico or repetido"
```

Asegúrate de registrar todos los `markers` personalizados bajo `[pytest]` en `pytest.ini` para evitar avisos de marcador desconocido (`PytestUnknownMarkWarning`).

---

## Cobertura de código (`coverage` y `pytest-cov`)

* Ejecutar pruebas con cobertura sobre `src/`:

```powershell
pytest --cov=src
```

* Ejecutar `coverage` directamente y mostrar el informe línea por línea (`-m`) indicando qué sentencias faltan por cubrir:

```powershell
coverage run --source ./src -m pytest
coverage report -m
```

* Combinar `coverage` con un marcador específico y generar anotaciones en `./coverage_annotation`:

```powershell
coverage run --source ./src -m pytest -m "nombre_del_marcador"
coverage annotate -d ./coverage_annotation
```

---

## Notas de VS Code y Git

* **VS Code:** comprueba que el intérprete seleccionado sea el del entorno virtual (`.venv`), que `python.testing.pytestEnabled` esté en `true` y que `python.testing.pytestArgs` apunte a la carpeta de tests correspondiente a tu estructura de carpetas para que el panel **Testing** descubra las pruebas y la cobertura sin errores.
* **Git:** mantén la carpeta `.git` en la raíz correcta del repositorio (evitando repositorios Git anidados dentro de subcarpetas que provoquen enlaces rotos o errores 404 en GitHub) y revisa `.gitignore` para no versionar archivos temporales como `.coverage` o `./coverage_annotation`.
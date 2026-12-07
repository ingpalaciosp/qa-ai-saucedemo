# Estructura del proyecto

Explicación sencilla de cada carpeta y archivo del proyecto: para qué existe, qué significa y cuál es su función.

> 💡 Los recuadros como este explican los términos técnicos con palabras sencillas.

---

## Una forma fácil de entenderlo

Imagina que el proyecto es **un restaurante**:

- **`pages/`** es la **cocina**: ahí se sabe *cómo* se hace cada cosa.
- **`tests/`** son los **inspectores de calidad**: piden algo y comprueban que salga bien.
- **`data/`** es la **despensa**: los ingredientes (datos) que se usan.
- **`casos/`** y **`docs/`** son el **libro de recetas** escrito a mano.
- **`.github/`** es un **inspector automático** que revisa todo cada vez que alguien cambia algo.

```
saucedemo/
│
├── pages/                      🍳 La cocina (Page Objects)
│   ├── __init__.py
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   ├── checkout_step_one_page.py
│   ├── checkout_step_two_page.py
│   └── checkout_complete_page.py
│
├── tests/                      🔍 Los inspectores (los tests)
│   ├── conftest.py
│   ├── test_login.py
│   ├── test_checkout.py
│   └── test_ordenar_productos.py
│
├── data/                       🥫 La despensa (datos de prueba)
│   ├── __init__.py
│   ├── usuarios.py
│   └── checkout.py
│
├── scripts/                    🧹 Revisión de las normas del framework
│   └── revisar_reglas_qa.py
│
├── casos/                      📖 Casos de prueba escritos a mano
├── docs/                       📖 Documentación
│
├── .github/
│   ├── workflows/tests.yml     🤖 El inspector automático (CI)
│   └── ISSUE_TEMPLATE/bug.md   🐞 Plantilla para reportar bugs
│
├── pytest.ini                  ⚙️ Configuración de pytest
├── ruff.toml                   🧽 Configuración de Ruff (linter general)
├── .pre-commit-config.yaml     🚦 Comprobaciones antes de cada commit
├── requirements.txt            📦 Lista de "compras" (librerías)
├── README.md                   🪪 La portada del proyecto
├── .gitignore                  🚫 Lo que git no debe guardar
├── .env.example                🔑 Plantilla de las variables de entorno (sin valores)
├── .gitattributes              ↩️ Finales de línea LF para todos
│
├── CLAUDE.md                   📏 Las normas del framework para la IA
├── .claude/  .mcp.json         🤝 Configuración para trabajar con IA
│
└── (carpetas automáticas: .venv, __pycache__, .pytest_cache, test-results, .playwright-mcp)
```

---

## 🍳 `pages/`: las páginas de la web

**Para qué existe:** guarda una clase por cada pantalla de SauceDemo. Es la base del **Page Object Model (POM)**.

**Qué significa:** un *Page Object* es un "objeto" de código que representa una página. Sabe dos cosas:

1. **Dónde** está cada elemento (el campo de usuario, el botón, el mensaje de error). Son los **localizadores**.
2. **Qué puede hacer** el usuario ahí (escribir, hacer clic, iniciar sesión). Son los **métodos**.

| Archivo | Qué hace |
|---|---|
| `base_page.py` | La clase "madre" de todas las páginas. Guarda la página del navegador (`self.page`), localiza el título de arriba de la pantalla (`self.titulo`, que el login no tiene) y tiene la acción `abrir()`, que va a la `RUTA` de cada página. Las demás páginas **heredan** de ella y no repiten ese código. |
| `login_page.py` | La pantalla de login. Sabe dónde están el usuario, la contraseña, el botón y el mensaje de error. Tiene la acción `login()`. |
| `inventory_page.py` | La pantalla de productos. Sabe dónde están las imágenes, los nombres de los productos, los botones "Add to cart", el icono del carrito y el desplegable de orden. Tiene las acciones `agregar_al_carrito()`, `ir_al_carrito()`, `obtener_src_imagenes()`, que devuelve la dirección de cada foto, y `ordenar()`, que elige una opción del desplegable. |
| `cart_page.py` | La pantalla del carrito. Sabe dónde está el botón "Checkout" y tiene la acción `ir_al_checkout()`. |
| `checkout_step_one_page.py` | El paso 1 del checkout (*Your Information*). Sabe dónde están los tres campos y el botón "Continue". Tiene la acción `continuar()`, que rellena los campos y pulsa "Continue". |
| `checkout_step_two_page.py` | El paso 2 del checkout (*Overview*). Sabe dónde están el resumen, los productos con su nombre, precio y cantidad, y el botón "Finish". Tiene la acción `finalizar()`. |
| `checkout_complete_page.py` | La confirmación del pedido (*Complete!*). Sabe dónde está el mensaje de confirmación. |
| `__init__.py` | Un archivo vacío. Le dice a Python "esta carpeta es un **paquete**", y gracias a eso puedes escribir `from pages.login_page import LoginPage`. |

> 💡 **¿Qué es heredar?** `class CartPage(BasePage):` significa que `CartPage` recibe todo lo de `BasePage` sin escribirlo. Por eso todas las páginas tienen `abrir()` aunque no aparezca en su archivo.

> 💡 **¿Qué es `RUTA`?** Cada página guarda su dirección dentro de la web, por ejemplo `RUTA = "/cart.html"`.
> Los tests la usan para comprobar a qué página llegaron (`base_url + CartPage.RUTA`) y `abrir()` la usa para ir directo.
> Si la dirección cambia, se corrige en un solo sitio.

> 💡 **Regla de oro:** en `pages/` **no se comprueba nada**. Las páginas solo *hacen* cosas;
> quienes *verifican* son los tests.

---

## 🔍 `tests/`: los tests

**Para qué existe:** aquí están las pruebas automáticas. Pytest busca en esta carpeta todos los archivos que empiezan por `test_` y los ejecuta.

| Archivo | Qué hace |
|---|---|
| `test_login.py` | Los 9 tests de login. Cada uno usa las páginas para actuar y `expect()` para comprobar el resultado. |
| `test_checkout.py` | Los 7 tests del checkout: entrar con productos, continuar con datos válidos, revisar el resumen, finalizar el pedido y abrir las 3 pantallas del checkout sin haber iniciado sesión. |
| `test_ordenar_productos.py` | Los 4 tests de ordenar productos: 3 con una tabla de datos (`parametrize`: Z a A, precio de menor a mayor y de mayor a menor) y 1 que vuelve de Z a A a A a Z. |
| `conftest.py` | Un archivo **especial** de pytest. Contiene las **fixtures** compartidas. |

> 💡 **¿Qué es una fixture?** Es un "ayudante" que prepara algo antes del test y se lo entrega listo.
> Tu `conftest.py` tiene estas:
>
> - `url_login`: la dirección de la página de login.
> - `url_inventario`: la dirección de la página de productos.
> - `login_page`: crea la página de login y la abre, así el test empieza ya en el login.
> - `iniciar_sesion`: inicia sesión por el formulario (con el usuario estándar si no se indica otro) y deja al test en el inventario. La usan los tests de login.
> - `sesion_estandar`: inicia sesión **una sola vez** por el formulario y guarda la sesión (la cookie) en memoria.
> - `inventario`: le pone esa cookie al navegador del test y lo deja en el inventario, sin pasar por el formulario.
> - `carrito_a`: parte de `inventario`, añade "Sauce Labs Backpack" y "Sauce Labs Bike Light" y deja al test en el carrito.
> - `paso_1_carrito_a` y `paso_2_carrito_a`: avanzan desde el Carrito A hasta el paso 1 o el paso 2 del checkout.
> - `comprador`: inventa con **Faker** un nombre, un apellido y un código postal válidos, en español, para el paso 1 del checkout.
>
> Lo que pongas en `conftest.py` lo pueden usar **todos** los tests sin importarlo. Pytest lo encuentra solo.

> 💡 **Fixtures encadenadas:** `paso_2_carrito_a` usa `paso_1_carrito_a`, que usa `carrito_a`, que usa `inventario`.
> Cada una da un paso más, como las precondiciones de `casos/checkout.md`.
> Así un test que necesita estar en el paso 2 solo pide `paso_2_carrito_a`, y pytest prepara todo lo anterior.

> 💡 **¿Por qué no todos los tests pasan por el formulario de login?** Cada test abre un navegador nuevo,
> así que empieza sin sesión. En vez de rellenar el formulario en cada test, `sesion_estandar` entra una vez
> (`scope="session"`) y guarda la cookie con `storage_state()`. Después, `inventario` se la pone a cada navegador nuevo.
> - Los tests siguen siendo independientes: cada uno tiene su navegador limpio.
> - Son más rápidos, porque el formulario se rellena una vez en vez de una por test.
> - El formulario solo se prueba en `test_login.py`. Si el login se rompe, fallan los tests de login
>   y se ve enseguida dónde está el problema.
>
> La cookie de SauceDemo dura 10 minutos, más que lo que tardan los tests. La sesión se guarda en memoria,
> no en un archivo, así que no hay nada que se pueda subir a GitHub por error.

> 💡 **¿Por qué el comprador es inventado?** Faker es una librería que inventa datos realistas. Cada ejecución
> usa un comprador distinto, así los tests no dependen de un nombre concreto y se ve que cualquier dato válido sirve.
> - **La semilla** decide qué datos inventa Faker. Sale al principio de la salida de pytest:
>   `Semilla de Faker: 54338 (para repetir los mismos datos: FAKER_SEED=54338)`.
> - **Si un test falla**, pytest enseña el comprador que usó ("Captured stdout"). Para repetir exactamente los mismos
>   datos: en PowerShell `$env:FAKER_SEED=54338; pytest` y en bash `FAKER_SEED=54338 pytest`.
>   En PowerShell la variable se queda puesta en esa terminal: se quita con `Remove-Item Env:FAKER_SEED`.
> - **Los casos negativos y de límites** (campo vacío, código postal con letras…) llevan datos **fijos**:
>   ahí el valor exacto es lo que se prueba, así que no puede ser aleatorio.

---

## 🥫 `data/`: los datos de prueba

**Para qué existe:** separa los **datos** (usuarios, contraseñas, mensajes) del **código** de los tests.

| Archivo | Qué hace |
|---|---|
| `usuarios.py` | Los usuarios de SauceDemo, la contraseña y los mensajes de error, cada uno con un nombre claro como `ERROR_USUARIO_BLOQUEADO`. |
| `checkout.py` | Los datos del checkout: los productos del Carrito A con su precio, los títulos de cada paso y el mensaje de error al entrar sin sesión. |
| `__init__.py` | Igual que en `pages/`: convierte la carpeta en paquete para poder importarla. |

> 💡 **¿Por qué separarlo?** Si mañana cambia un mensaje de error, lo cambias **en un solo lugar**
> y todos los tests se actualizan.

> 💡 **Variable de entorno:** la contraseña se lee con `os.getenv("SAUCE_PASSWORD")` y no está escrita en ningún archivo del repositorio.
> En tu PC viene del archivo `.env` (que carga `load_dotenv()` y no se sube a GitHub); en el CI, del secret de GitHub.
> Si no existe, los tests se detienen con un mensaje que explica qué hacer. En proyectos reales así se evita escribir contraseñas en el código.

---

## 📖 `casos/` y `docs/`: la documentación

**Para qué existen:** guardan lo que escribes **para personas**, no para la computadora. No se ejecutan.

| Carpeta | Qué contiene |
|---|---|
| `casos/` | Tus casos de prueba **manuales** en tablas: login, carrito, checkout y ordenar productos, más la comparación de lo que acertó la IA. Los tests automáticos nacen de aquí. |
| `docs/` | El diagrama del flujo de bugs (`flujo-de-bugs.md`), la revisión del proyecto (`revision-del-proyecto.md`) y este documento (`estructura-del-proyecto.md`). |

> 💡 Esto se llama **trazabilidad**: cada test automático corresponde a un caso escrito aquí.
> Por eso los tests llevan el Id del caso en el nombre, como `TC-LOGIN-004_username_vacio`
> o `test_tc_checkout_024_finalizar_el_pedido`, y el caso dice `Automatizado: tests/test_checkout.py`.

---

## 🤖 `.github/workflows/tests.yml`: el CI

**Para qué existe:** le dice a **GitHub Actions** que ejecute tus tests automáticamente cada vez que subes código o abres un *pull request*.

> 💡 **CI (Integración Continua)** es como tener un compañero que, cada vez que alguien cambia algo,
> prueba todo y avisa si se rompió.

El archivo indica los pasos:

1. Descargar el código.
2. Instalar Python.
3. Revisar las normas del framework (`scripts/revisar_reglas_qa.py`). Va antes de instalar nada, así que si algo no cumple las normas, el CI falla en segundos.
4. Instalar las librerías (`requirements.txt`).
5. Revisar el código con Ruff (`ruff check .`): imports sin usar, errores típicos de Python y orden de los imports.
6. Instalar el navegador Chromium.
7. Ejecutar los tests.
8. Guardar el informe, y las trazas y capturas si algo falló.

> 💡 El punto al inicio de `.github` significa que es una carpeta **oculta**.
> Es normal en carpetas de configuración.

---

## 🐞 `.github/ISSUE_TEMPLATE/bug.md`: la plantilla de bugs

**Para qué existe:** cuando creas un issue en GitHub y eliges **Bug**, la plantilla rellena el issue con la estructura de siempre: el título `Bug Fixing - [Flujo] - [Módulo] - [Pantalla] - ` y las etiquetas `bug` y `Componente: frontend`.

Severidad, Prioridad y Módulo se añaden a mano. El flujo completo está en `docs/flujo-de-bugs.md`.

> 💡 GitHub solo lee las plantillas que están en la rama `main`.

---

## ⚙️ Archivos sueltos de la raíz

| Archivo | Para qué sirve |
|---|---|
| `pytest.ini` | La **configuración de pytest**. Dice dónde están los tests (`tests`), la dirección de la web (`base_url`), qué navegador usar y que guarde trazas y capturas **solo cuando un test falla**. |
| `requirements.txt` | La **lista de compras**: las librerías que necesita el proyecto, con su versión exacta. Se instalan con `pip install -r requirements.txt`. |
| `ruff.toml` | La **configuración de Ruff**, el linter general de Python: qué familias de reglas revisa (errores reales, estilo, orden de imports, trampas típicas y buenas prácticas de pytest) y el largo máximo de línea (120). Complementa a `scripts/revisar_reglas_qa.py`: Ruff revisa la higiene de cualquier código Python y el script, las normas propias del framework. En local: `python -m ruff check .` |
| `README.md` | La **portada** del proyecto en GitHub. Explica qué es y muestra tus resultados. |
| `.gitignore` | La lista de cosas que **git no debe guardar**, porque se generan solas o son privadas. |
| `.env.example` | La **plantilla** de las variables de entorno: tiene el nombre `SAUCE_PASSWORD` sin su valor. Se copia como `.env` (privado, en `.gitignore`) y ahí se escribe la contraseña. |
| `.pre-commit-config.yaml` | Las **comprobaciones que se ejecutan solas antes de cada commit**: las normas del framework, Ruff, que no haya contraseñas ni tokens (detect-secrets), que los YAML estén bien escritos y que no se añadan archivos grandes. Si algo falla, el commit se cancela y se ve qué arreglar. Se activa una vez con `python -m pre_commit install`. |
| `.gitattributes` | Obliga a guardar todos los archivos de texto con finales de línea **LF**, igual que el CI en Linux. Así Windows no cambia los finales de línea y no aparecen cambios "fantasma". |

> 💡 **¿Qué es un hook?** Un script que Git ejecuta solo en un momento concreto, aquí justo antes de guardar
> un commit. Si encuentra un problema, Git cancela el commit. Es como revisar la maleta antes de salir de casa:
> el CI sería el control del aeropuerto, que sigue estando, pero es mejor no llegar ahí con el problema.
>
> Si un aviso de contraseña es un falso positivo (por ejemplo, la contraseña falsa de los tests de error),
> la línea se marca con `# pragma: allowlist secret` y se explica el motivo en la línea de arriba.

> 💡 **¿Qué es una traza?** Una "grabación" paso a paso de lo que hizo el test.
> Si falla, la abres con `playwright show-trace` y ves exactamente qué pasó.

---

## 🤝 Configuración para trabajar con IA

| Archivo / carpeta | Para qué sirve |
|---|---|
| `.claude/` | La configuración de Claude Code y tus dos skills: `casos-de-prueba`, tu plantilla para escribir casos, y `reportar-bug`, que convierte un caso ❌ en el borrador de un issue y solo lo publica cuando tú lo apruebas. |
| `.mcp.json` | Conecta el **servidor MCP de Playwright**. |
| `CLAUDE.md` | Las **normas del framework** que Claude Code lee antes de escribir código: selectores solo en `pages/`, aserciones solo en los tests, nada de esperas fijas, el Id del caso en cada test… |
| `scripts/revisar_reglas_qa.py` | El **guardarraíl** de esas normas, un **linter**: lee el código sin ejecutarlo y busca selectores en los tests, selectores frágiles (sin `data-test`, por posición o XPath), aserciones en los Page Objects, esperas fijas, tests sin aserción, sin Id de caso o saltados (skip) y Page Objects que no heredan de `BasePage`. Si encuentra algo, dice el archivo, la línea y cómo arreglarlo, y el CI falla. En local: `python scripts/revisar_reglas_qa.py`. |

> 💡 Un **guardarraíl** es una comprobación automática que impide que algo malo llegue a `main`.
> La IA puede saltarse una norma escrita; el script no se la salta.

> 💡 Un **MCP** es un "enchufe" que permite a la IA usar herramientas; en este caso,
> abrir y controlar un navegador.

---

## 🗑️ Carpetas que se crean solas (no las toques)

Las genera la computadora y están en `.gitignore`, así que no se suben a GitHub:

| Carpeta | Quién la crea y para qué |
|---|---|
| `.venv/` | El **entorno virtual**: una "caja" aislada donde se instalan las librerías de *este* proyecto, para no mezclarlas con otros. |
| `__pycache__/` | La crea Python. Guarda versiones "pre-traducidas" de tu código para que arranque más rápido. |
| `.pytest_cache/` | La crea pytest. Recuerda, por ejemplo, qué tests fallaron la última vez. |
| `test-results/` | La crea Playwright cuando un test falla. Ahí quedan las trazas y capturas. |
| `.playwright-mcp/` | La crea el MCP cuando la IA navega: capturas y registros de esa exploración. |

---

## 🔄 Cómo trabajan juntas las piezas

Cuando escribes `pytest`, pasa esto:

```
1. pytest lee pytest.ini         → "los tests están en tests/, la web es saucedemo.com"
2. pytest abre tests/            → encuentra test_login.py, test_checkout.py y test_ordenar_productos.py
3. pytest lee conftest.py        → prepara las fixtures (abre el login, o llega hasta el paso 2 del checkout)
4. El test toma datos de data/   → usuario y contraseña, o los datos del comprador
5. El test usa pages/            → login_page.login(usuario, password) / paso_1.continuar(nombre, apellido, código)
6. El test comprueba con expect  → "¿llegué al inventario?" / "¿salió el mensaje correcto?"
7. Si falla → se guarda una traza en test-results/
```

**En una frase:** `tests/` decide *qué* probar, `pages/` sabe *cómo* hacerlo,
`data/` aporta *con qué* datos, y `pytest.ini` y `conftest.py` lo preparan todo.

Cuando automatices otra pantalla (por ejemplo, el ordenamiento de productos), la idea será la misma: una página nueva en `pages/`, sus datos en `data/` y sus tests en `tests/`.

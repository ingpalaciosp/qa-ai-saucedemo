import os
import random
from typing import NamedTuple

import pytest
from faker import Faker
from playwright.sync_api import Browser, Page

from data.checkout import CARRITO_A
from data.usuarios import PASSWORD, USUARIO_ESTANDAR
from pages.cart_page import CartPage
from pages.checkout_step_one_page import CheckoutStepOnePage
from pages.checkout_step_two_page import CheckoutStepTwoPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

# Semilla de Faker: decide qué datos inventa. Cambia en cada ejecución, salvo que se fije con FAKER_SEED.
# Si un test falla, se repite con la misma semilla y salen exactamente los mismos datos.
SEMILLA_FAKER = int(os.getenv("FAKER_SEED") or random.randrange(100_000))


def pytest_report_header() -> str:
    """Muestra la semilla al principio de la salida de pytest."""
    return f"Semilla de Faker: {SEMILLA_FAKER} (para repetir los mismos datos: FAKER_SEED={SEMILLA_FAKER})"


class Comprador(NamedTuple):
    nombre: str
    apellido: str
    codigo_postal: str


@pytest.fixture
def comprador(request: pytest.FixtureRequest) -> Comprador:
    """Datos válidos del comprador inventados por Faker, en español."""
    fake = Faker("es_ES")
    # Semilla + nombre del test: cada test tiene sus datos, y se repiten aunque se ejecute solo ese test
    fake.seed_instance(f"{SEMILLA_FAKER}-{request.node.nodeid}")
    datos = Comprador(fake.first_name(), fake.last_name(), fake.postcode())
    print(f"Comprador: {datos}")  # pytest lo enseña si el test falla
    return datos


@pytest.fixture
def url_login(base_url: str) -> str:
    return base_url + LoginPage.RUTA


@pytest.fixture
def url_inventario(base_url: str) -> str:
    return base_url + InventoryPage.RUTA


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    pagina = LoginPage(page)
    pagina.abrir()
    return pagina


@pytest.fixture
def iniciar_sesion(page: Page, login_page: LoginPage):
    """Devuelve una función que inicia sesión y deja al test en el inventario."""

    def _iniciar_sesion(usuario: str = USUARIO_ESTANDAR) -> InventoryPage:
        login_page.login(usuario, PASSWORD)
        return InventoryPage(page)

    return _iniciar_sesion


# Sesión guardada: el formulario de login solo se prueba en test_login.py.
# El resto de tests entra con la sesión que se guarda una vez al principio.


@pytest.fixture(scope="session")
def sesion_estandar(browser: Browser, base_url: str) -> dict:
    """Inicia sesión una sola vez por el formulario y guarda la sesión (cookies) para todos los tests.

    scope="session": se ejecuta una vez por cada ejecución de pytest, no una vez por test.
    La cookie de SauceDemo dura 10 minutos, más que lo que tardan los tests.
    """
    contexto = browser.new_context(base_url=base_url)  # un navegador aparte, solo para entrar
    login = LoginPage(contexto.new_page())
    login.abrir()
    login.login(USUARIO_ESTANDAR, PASSWORD)
    login.page.wait_for_url(f"**{InventoryPage.RUTA}")  # la cookie existe cuando ya estamos dentro
    sesion = contexto.storage_state()  # en memoria, sin archivo: nada que subir a GitHub por error
    contexto.close()
    return sesion


@pytest.fixture
def inventario(page: Page, sesion_estandar: dict) -> InventoryPage:
    """Sesión del usuario estándar ya iniciada, sin pasar por el formulario; deja al test en /inventory.html."""
    # El navegador del test sigue siendo nuevo: solo se le añade la cookie de la sesión
    page.context.add_cookies(sesion_estandar["cookies"])
    pagina = InventoryPage(page)
    pagina.abrir()
    return pagina


# Estados de partida de casos/checkout.md. Cada test abre un navegador nuevo,
# así que el carrito empieza vacío y no hace falta limpiarlo.


@pytest.fixture
def carrito_a(page: Page, inventario: InventoryPage) -> CartPage:
    """Carrito A: sesión iniciada, solo "Sauce Labs Backpack" y "Sauce Labs Bike Light"; deja al test en /cart.html."""
    for producto_id, *_ in CARRITO_A:
        inventario.agregar_al_carrito(producto_id)
    inventario.ir_al_carrito()
    return CartPage(page)


@pytest.fixture
def paso_1_carrito_a(page: Page, carrito_a: CartPage) -> CheckoutStepOnePage:
    """Paso 1 con Carrito A: deja al test en /checkout-step-one.html con los campos vacíos."""
    carrito_a.ir_al_checkout()
    return CheckoutStepOnePage(page)


@pytest.fixture
def paso_2_carrito_a(
    page: Page, paso_1_carrito_a: CheckoutStepOnePage, comprador: Comprador
) -> CheckoutStepTwoPage:
    """Paso 2 con Carrito A: datos válidos del comprador escritos; deja al test en /checkout-step-two.html."""
    paso_1_carrito_a.continuar(comprador.nombre, comprador.apellido, comprador.codigo_postal)
    return CheckoutStepTwoPage(page)

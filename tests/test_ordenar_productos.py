import pytest
from playwright.sync_api import Page, expect


def test_tc_sort_004_ordenar_por_nombre_a_z(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Name (Z to A)")
    inventario.ordenar("Name (A to Z)")

    expect(inventario.nombres_productos.first).to_have_text("Sauce Labs Backpack")
    expect(inventario.nombres_productos.last).to_have_text("Test.allTheThings() T-Shirt (Red)")

# ---------------------------------------------------------------------
#1. LO QUE DECIDI
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    "opcion, primero, ultimo",
    [
        pytest.param(
            "Name (Z to A)", "Test.allTheThings() T-Shirt (Red)", "Sauce Labs Backpack",
            id="TC-SORT-001_nombre_z_a",
        ),
        pytest.param(
            "Price (low to high)", "Sauce Labs Onesie", "Sauce Labs Fleece Jacket",
            id="TC-SORT-002_precio_menor_a_mayor",
        ),
        pytest.param(
            "Price (high to low)", "Sauce Labs Fleece Jacket", "Sauce Labs Onesie",
            id="TC-SORT-003_precio_mayor_a_menor",
        ),
    ],
)
def test_ordenar_productos(page: Page, iniciar_sesion, opcion, primero, ultimo):
    inventario = iniciar_sesion()
    inventario.ordenar(opcion)

    expect(inventario.nombres_productos.first).to_have_text(primero)
    expect(inventario.nombres_productos.last).to_have_text(ultimo)

# ---------------------------------------------------------------------
# 2. LA ALTERNATIVA que NO elegi: un test por caso.
# ---------------------------------------------------------------------
def test_tc_sort_001_alternativa_nombre_z_a(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Name (Z to A)")

    expect(inventario.nombres_productos.first).to_have_text("Test.allTheThings() T-Shirt (Red)")
    expect(inventario.nombres_productos.last).to_have_text("Sauce Labs Backpack")


def test_tc_sort_002_alternativa_precio_menor_a_mayor(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Price (low to high)")

    expect(inventario.nombres_productos.first).to_have_text("Sauce Labs Onesie")
    expect(inventario.nombres_productos.last).to_have_text("Sauce Labs Fleece Jacket")


def test_tc_sort_003_alternativa_precio_mayor_a_menor(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Price (high to low)")

    expect(inventario.nombres_productos.first).to_have_text("Sauce Labs Fleece Jacket")
    expect(inventario.nombres_productos.last).to_have_text("Sauce Labs Onesie")    

# ---------------------------------------------------------------------
# 2. EN QUE ME EQUIVOQUE
# ---------------------------------------------------------------------
def test_tc_sort_004_error_pasaba_siempre(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Name (A to Z)")  # <- faltaba ordenar Z-A antes

    expect(inventario.nombres_productos.first).to_have_text("Sauce Labs Backpack")
    expect(inventario.nombres_productos.last).to_have_text("Test.allTheThings() T-Shirt (Red)")


# Error 
def test_tc_sort_004_error_sin_expect(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Name (Z to A)")
    inventario.ordenar("Name (A to Z)")
    # <- aqui estaban los dos expect y desaparecieron

# ---------------------------------------------------------------------
# 3. QUE HARIA DISTINTO HOY
# ---------------------------------------------------------------------
def test_tc_sort_004_hoy_a_z_sin_nombres(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Name (Z to A)")
    inventario.ordenar("Name (A to Z)")

    nombres = inventario.nombres_productos.all_text_contents()
    assert nombres == sorted(nombres)  # sorted ordena de la A a la Z


def test_tc_sort_001_hoy_z_a_sin_nombres(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Name (Z to A)")

    nombres = inventario.nombres_productos.all_text_contents()
    assert nombres == sorted(nombres, reverse=True)  # reverse=True: de la Z a la A

# ---------------------------------------------------------------------
# EJEMPLO DEL LINTER : un data-test escrito DENTRO del test (lo que mi norma prohibe)
# ---------------------------------------------------------------------

# MAL: el selector esta en el test.
def test_tc_sort_004_ejemplo_selector_en_el_test(page: Page, iniciar_sesion):
    iniciar_sesion()
    page.locator('[data-test="product-sort-container"]').select_option(label="Name (Z to A)")
    page.locator('[data-test="product-sort-container"]').select_option(label="Name (A to Z)")

    expect(page.locator('[data-test="inventory-item-name"]').first).to_have_text("Sauce Labs Backpack")
    expect(page.locator('[data-test="inventory-item-name"]').last).to_have_text("Test.allTheThings() T-Shirt (Red)")


# BIEN: el selector vive en el Page Object (pages/inventory_page.py).

def test_tc_sort_004_ejemplo_selector_en_page_object(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Name (Z to A)")
    inventario.ordenar("Name (A to Z)")

    expect(inventario.nombres_productos.first).to_have_text("Sauce Labs Backpack")
    expect(inventario.nombres_productos.last).to_have_text("Test.allTheThings() T-Shirt (Red)")

# ---------------------------------------------------------------------
# EJEMPLO: un expect DENTRO del Page Object (lo que mi norma 3 prohibe)
# ---------------------------------------------------------------------

# MAL: el expect esta escondido en pages/inventory_page.py.
# Leyendo el test no se ve QUE comprueba: hay que abrir el Page Object.
def test_tc_sort_004_ejemplo_expect_en_page_object(page: Page, iniciar_sesion): 
    inventario = iniciar_sesion()
    inventario.ordenar("Name (Z to A)")
    inventario.ordenar("Name (A to Z)")

    inventario.comprobar_primer_producto("Sauce Labs Backpack")


# BIEN: el Page Object solo da el localizador; el expect va en el test, a la vista.
def test_tc_sort_004_ejemplo_expect_en_el_test(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Name (Z to A)")
    inventario.ordenar("Name (A to Z)")

    expect(inventario.nombres_productos.first).to_have_text("Sauce Labs Backpack")
    expect(inventario.nombres_productos.last).to_have_text("Test.allTheThings() T-Shirt (Red)")

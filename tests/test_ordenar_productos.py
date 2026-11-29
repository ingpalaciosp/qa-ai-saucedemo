import pytest
from playwright.sync_api import Page, expect


def test_tc_sort_004_ordenar_por_nombre_a_z(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Name (Z to A)")
    inventario.ordenar("Name (A to Z)")

    expect(inventario.nombres_productos.first).to_have_text("Sauce Labs Backpack")
    expect(inventario.nombres_productos.last).to_have_text("Test.allTheThings() T-Shirt (Red)")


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


# =====================================================================
# CODE REVIEW A MI YO DEL PASADO
# =====================================================================

# ---------------------------------------------------------------------
# 1. LA ALTERNATIVA que NO elegi: un test por caso.
#    Los 3 tests repiten los mismos pasos; solo cambian los datos.
#    Por eso elegi el parametrize de arriba: los pasos se escriben una vez.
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

# Error 1: pasaba siempre.
# La lista YA viene de la A a la Z, asi que elegir "A to Z" no cambia nada.
# Aunque el desplegable estuviera roto, este test saldria verde.
def test_tc_sort_004_error_pasaba_siempre(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Name (A to Z)")  # <- faltaba ordenar Z-A antes

    expect(inventario.nombres_productos.first).to_have_text("Sauce Labs Backpack")
    expect(inventario.nombres_productos.last).to_have_text("Test.allTheThings() T-Shirt (Red)")


# Error 2 (el grande): al limpiar tests viejos me lleve los expect.
# Sigue en verde, pero ya no comprueba nada.
# Hoy el linter lo marca como "test sin asercion".
def test_tc_sort_004_error_sin_expect(page: Page, iniciar_sesion):
    inventario = iniciar_sesion()
    inventario.ordenar("Name (Z to A)")
    inventario.ordenar("Name (A to Z)")
    # <- aqui estaban los dos expect y desaparecieron


# ---------------------------------------------------------------------
# 3. QUE HARIA DISTINTO HOY: no escribir los nombres a mano.
#    Leo lo que hay en pantalla y lo comparo con la misma lista ordenada.
#    Funciona aunque cambie el catalogo (6 productos o 6.000).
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

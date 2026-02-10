"""
Texas TDLR TABS Construction Permit Data Scraper - VERSIÓN 7.1 (MODULAR SRP)
==================================================================================
Versión refactorizada con Single Responsibility Principle:
- Funciones claras y especializadas
- Mejor manejo de errores por función
- Código reutilizable y mantenible
- Mantiene lógica de tiempos aleatorios y comportamiento humano
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import pandas as pd
import time
import random
from datetime import datetime, timedelta
import sys

# ============================================================================
# CONSTANTES GLOBALES
# ============================================================================

CIUDADES_OBJETIVO = ["Houston", "Galveston", "Pearland", "Baytown", "Humble", "Arcola"]
URL_TDLR = "https://www.tdlr.texas.gov/TABS/Search"
TIMEOUT_WAIT = 15

# ============================================================================
# FUNCIÓN: Configurar WebDriver
# ============================================================================

def configurar_driver():
    """
    Inicializa y configura el WebDriver de Chrome.

    Retorna:
        WebDriver: Driver configurado listo para usar, o None si falla.

    Excepciones:
        Captura errores de inicialización y retorna None.
    """
    print("=" * 80)
    print("PASO 1: Inicializando WebDriver")
    print("=" * 80)

    try:
        service = Service(ChromeDriverManager().install())
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        prefs = {"profile.default_content_setting_values.notifications": 2}
        chrome_options.add_experimental_option("prefs", prefs)

        driver = webdriver.Chrome(service=service, options=chrome_options)
        print("✓ WebDriver inicializado\n")
        return driver
    except Exception as e:
        print(f"✗ Error inicializando WebDriver: {e}\n")
        return None


# ============================================================================
# FUNCIÓN: Navegar a TDLR
# ============================================================================

def navegar_a_tdlr(driver):
    """
    Navega a la página de búsqueda de TDLR y espera a que cargue.

    Args:
        driver (WebDriver): WebDriver configurado.

    Retorna:
        bool: True si navegó exitosamente, False en caso de error.
    """
    print("=" * 80)
    print("PASO 2: Navegando a TDLR TABS")
    print("=" * 80)

    try:
        driver.get(URL_TDLR)
        print(f"✓ Página: {URL_TDLR}")
        espera = random.uniform(4.2, 6.8)
        print(f"⏳ Esperando {espera:.2f} segundos para parecer humano...")
        time.sleep(espera)
        print("✓ Página cargada\n")
        return True
    except Exception as e:
        print(f"✗ Error navegando a TDLR: {e}\n")
        return False


# ============================================================================
# FUNCIÓN: Buscar proyectos por ciudad
# ============================================================================

def buscar_proyectos_por_ciudad(driver, ciudad, fecha_inicio, fecha_fin):
    """
    Ejecuta la búsqueda en TDLR para una ciudad específica.

    Args:
        driver (WebDriver): WebDriver configurado.
        ciudad (str): Nombre de la ciudad a buscar.
        fecha_inicio (str): Fecha inicio en formato MM/DD/YYYY.
        fecha_fin (str): Fecha fin en formato MM/DD/YYYY.

    Retorna:
        bool: True si la búsqueda fue exitosa, False en caso de error.

    Nota:
        Incluye todas las pausas aleatorias y "human-like behavior".
    """
    print(f"🔍 Buscando: {ciudad}")

    try:
        wait = WebDriverWait(driver, TIMEOUT_WAIT)

        # ===== Scroll arriba =====
        driver.execute_script("window.scrollTo(0, 0);")
        espera = random.uniform(0.7, 1.4)
        print(f"   ⏳ Esperando {espera:.2f}s...")
        time.sleep(espera)

        # ===== Seleccionar ciudad =====
        try:
            city_field = wait.until(
                EC.presence_of_element_located((By.ID, "filter-location-city"))
            )

            driver.execute_script("arguments[0].focus();", city_field)
            espera = random.uniform(0.3, 0.9)
            time.sleep(espera)

            driver.execute_script("arguments[0].value = '';", city_field)
            espera = random.uniform(0.2, 0.6)
            time.sleep(espera)

            city_field.send_keys(ciudad)
            print(f"   ✓ Escrito: '{ciudad}'")
            espera = random.uniform(2.5, 4.0)
            time.sleep(espera)

            # Buscar sugerencia
            suggestion = None
            elements = driver.find_elements(By.XPATH, f"//*[text()='{ciudad}']")
            for elem in elements:
                try:
                    if elem.is_displayed():
                        suggestion = elem
                        break
                except:
                    pass

            if not suggestion:
                elements = driver.find_elements(By.XPATH, f"//*[contains(text(), '{ciudad}')]")
                for elem in elements:
                    try:
                        if elem.is_displayed() and elem.text.strip() == ciudad:
                            suggestion = elem
                            break
                    except:
                        pass

            if suggestion:
                driver.execute_script("arguments[0].click();", suggestion)
                print(f"   ✓ Sugerencia '{ciudad}' seleccionada")
                espera = random.uniform(1.5, 2.8)
                time.sleep(espera)
            else:
                print(f"   ⚠ No se encontró sugerencia para '{ciudad}'")
                city_field.send_keys(Keys.RETURN)
                espera = random.uniform(1.5, 2.8)
                time.sleep(espera)

        except Exception as e:
            print(f"   ✗ Error al seleccionar ciudad: {str(e)[:50]}")
            return False

        # ===== Filtrar por fecha =====
        try:
            date_begin = wait.until(
                EC.presence_of_element_located((By.ID, "filter-registration-date-begin"))
            )
            date_end = driver.find_element(By.ID, "filter-registration-date-end")

            driver.execute_script("arguments[0].focus();", date_begin)
            espera = random.uniform(0.2, 0.5)
            time.sleep(espera)
            driver.execute_script("arguments[0].value = '';", date_begin)
            date_begin.send_keys(fecha_inicio)
            espera = random.uniform(0.3, 0.7)
            time.sleep(espera)

            driver.execute_script("arguments[0].focus();", date_end)
            espera = random.uniform(0.2, 0.5)
            time.sleep(espera)
            driver.execute_script("arguments[0].value = '';", date_end)
            date_end.send_keys(fecha_fin)
            espera = random.uniform(0.3, 0.7)
            time.sleep(espera)

            print(f"   ✓ Filtro de fecha aplicado ({fecha_inicio} a {fecha_fin})")

        except Exception as e:
            print(f"   ⚠ Error al aplicar filtro de fecha: {str(e)[:40]}")

        # ===== Hacer clic en búsqueda =====
        try:
            search_button = wait.until(
                EC.element_to_be_clickable((By.ID, "btn-project-search"))
            )

            driver.execute_script("arguments[0].scrollIntoView();", search_button)
            espera = random.uniform(0.2, 0.6)
            time.sleep(espera)
            driver.execute_script("arguments[0].click();", search_button)
            print(f"   ✓ Búsqueda ejecutada")

        except Exception as e:
            print(f"   ✗ Error al hacer clic en búsqueda: {str(e)[:50]}")
            return False

        # ===== Esperar resultados =====
        espera = random.uniform(4.2, 6.8)
        print(f"   ⏳ Esperando {espera:.2f}s para que carguen resultados...")
        time.sleep(espera)

        return True

    except Exception as e:
        print(f"   ✗ Error general en búsqueda: {str(e)[:60]}")
        return False


# ============================================================================
# FUNCIÓN: Extraer tabla de resultados
# ============================================================================

def extraer_tabla_resultados(driver):
    """
    Parsea la tabla HTML de resultados y extrae TODOS los datos disponibles.

    Incluye:
    1. Detección rápida de "sin resultados"
    2. Maximizar vista (buscar dropdown "items per page")
    3. Extraer todas las filas de la página actual
    4. Manejar paginación (si existe botón "Next")

    Args:
        driver (WebDriver): WebDriver configurado.

    Retorna:
        list: Lista de diccionarios (todas las filas), o lista vacía si falla.
    """
    datos_totales = []

    try:
        wait = WebDriverWait(driver, TIMEOUT_WAIT)

        # ===== DETECCIÓN RÁPIDA: ¿Sin resultados? =====
        print("   ⏳ Verificando si hay resultados...")

        try:
            # Buscar mensaje "No data available in table"
            no_data_msg = driver.find_elements(By.XPATH, "//*[contains(text(), 'No data available')]")
            if no_data_msg and no_data_msg[0].is_displayed():
                print("   ⚠ Sin datos disponibles en esta búsqueda")
                return datos_totales
        except:
            pass

        try:
            # Buscar contador "Showing 0 to 0"
            counter = driver.find_elements(By.XPATH, "//*[contains(text(), 'Showing 0 to 0')]")
            if counter and counter[0].is_displayed():
                print("   ⚠ Contador muestra 0 resultados")
                return datos_totales
        except:
            pass

        # ===== PASO 1: Maximizar vista (buscar dropdown items per page) =====
        print("   ⏳ Buscando opciones para maximizar vista...")

        try:
            # Intento 1: Buscar elemento <select> para "items per page"
            select_elementos = driver.find_elements(By.TAG_NAME, "select")

            for select_elem in select_elementos:
                try:
                    # Revisar si es un select de items per page
                    label_texto = select_elem.get_attribute("name") or select_elem.get_attribute("id")

                    if label_texto and any(x in label_texto.lower() for x in ["page", "entries", "items", "rows"]):
                        # Encontrado select de paginación
                        select = Select(select_elem)
                        opciones = select.options

                        if opciones:
                            # Seleccionar última opción (debería ser la más grande)
                            ultima_opcion = opciones[-1]
                            select.select_by_value(ultima_opcion.get_attribute("value"))
                            print(f"   ✓ Vista maximizada a: {ultima_opcion.text}")

                            # Esperar a que cargue
                            espera = random.uniform(2.0, 3.5)
                            time.sleep(espera)
                            break
                except:
                    continue
        except:
            pass

        print("   ✓ Extrayendo todas las filas...")

        # ===== PASO 2: Bucle de paginación =====
        pagina_numero = 1

        while True:
            print(f"   📄 Página {pagina_numero}:")

            try:
                # Esperar tabla
                table = wait.until(
                    EC.presence_of_element_located((By.TAG_NAME, "table"))
                )

                rows = table.find_elements(By.TAG_NAME, "tr")

                if len(rows) <= 1:
                    print(f"   ⚠ No hay resultados en esta página")
                    break

                # Extraer headers (solo primera página)
                if pagina_numero == 1:
                    header_row = rows[0]
                    header_cells = header_row.find_elements(By.TAG_NAME, "th")
                    if not header_cells:
                        header_cells = header_row.find_elements(By.TAG_NAME, "td")

                    headers = [cell.text.strip() for cell in header_cells]
                    print(f"      ✓ {len(headers)} columnas encontradas")

                # Extraer TODAS las filas de datos (sin límite)
                filas_pagina = 0
                for i in range(1, len(rows)):
                    try:
                        cells = rows[i].find_elements(By.TAG_NAME, "td")

                        if cells:
                            row_text = " ".join([cell.text.strip() for cell in cells])

                            # Saltar filas vacías
                            if not row_text or "No data available" in row_text or all(cell.text.strip() == "" for cell in cells):
                                continue

                            row_data = {}
                            for j, cell in enumerate(cells):
                                if j < len(headers):
                                    row_data[headers[j]] = cell.text.strip()

                            # Verificar que no sea duplicado
                            if row_data not in datos_totales:
                                datos_totales.append(row_data)
                                filas_pagina += 1
                    except:
                        continue

                print(f"      ✓ {filas_pagina} filas extraídas en página {pagina_numero}")

                # ===== FRENO DE MANO: Si no hay filas, detener paginación =====
                if filas_pagina == 0:
                    print("      ✓ 0 filas encontradas en esta página. Terminando paginación.")
                    break

                # ===== PASO 3: Buscar botón "Next" para paginación =====
                siguiente_boton = None

                # Intento 1: Buscar botón "Next" directo
                botones_next = driver.find_elements(By.XPATH, "//*[contains(text(), 'Next') or contains(text(), '→') or contains(text(), 'Siguiente')]")

                for boton in botones_next:
                    try:
                        if boton.is_displayed() and boton.is_enabled():
                            # Verificar que no esté deshabilitado
                            clase = boton.get_attribute("class") or ""
                            if "disabled" not in clase.lower():
                                siguiente_boton = boton
                                break
                    except:
                        pass

                # Intento 2: Si no encontró, buscar por aria-label
                if not siguiente_boton:
                    try:
                        siguiente_boton = driver.find_element(By.XPATH, "//*[@aria-label='Next' or @aria-label='Siguiente']")
                    except:
                        pass

                # Si encontró botón Next, clickear
                if siguiente_boton:
                    try:
                        driver.execute_script("arguments[0].click();", siguiente_boton)
                        print(f"      ⏳ Navegando a siguiente página...")

                        # Esperar aleatorio para parecer humano
                        espera = random.uniform(2.5, 4.0)
                        time.sleep(espera)

                        # Esperar tabla
                        wait.until(
                            EC.presence_of_element_located((By.TAG_NAME, "table"))
                        )

                        pagina_numero += 1

                        # Espera adicional
                        espera = random.uniform(1.0, 2.0)
                        time.sleep(espera)

                        continue
                    except:
                        print(f"      ✗ No se pudo hacer clic en 'Next'")
                        break
                else:
                    print(f"      ✓ No hay más páginas")
                    break

            except Exception as e:
                print(f"      ⚠ Error en página {pagina_numero}: {str(e)[:40]}")
                break

        print(f"   ✓ Total filas extraídas: {len(datos_totales)}")
        return datos_totales

    except Exception as e:
        print(f"   ⚠ Error extrayendo tabla: {str(e)[:50]}")
        return datos_totales


# ============================================================================
# FUNCIÓN: Guardar datos a CSV
# ============================================================================

def guardar_datos(datos, nombre_archivo=None):
    """
    Crea un DataFrame, limpia duplicados y guarda a CSV.

    Args:
        datos (list): Lista de diccionarios (filas).
        nombre_archivo (str, opcional): Nombre del archivo CSV.
                                        Si es None, genera uno con timestamp.

    Retorna:
        str: Nombre del archivo guardado, o None si falla.
    """
    print("\n" + "=" * 80)
    print("PASO 4: Procesando y guardando datos")
    print("=" * 80)
    print()

    if not datos:
        print("⚠ Sin datos para guardar")
        return None

    try:
        print(f"✓ Total registros: {len(datos)}")

        df = pd.DataFrame(datos)

        # Limpiar duplicados
        if 'Project #' in df.columns:
            original = len(df)
            df = df.drop_duplicates(subset=['Project #'], keep='first')
            print(f"✓ Duplicados removidos: {original - len(df)}")

        print(f"✓ Total único: {len(df)}")
        print(f"✓ Columnas en el CSV: {', '.join(df.columns.tolist())}")
        print()

        # Generar nombre de archivo
        if nombre_archivo is None:
            fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_archivo = f"TDLR_Leads_{fecha}.csv"

        # Guardar
        df.to_csv(nombre_archivo, index=False, encoding='utf-8')
        print(f"✓ Guardado: {nombre_archivo}")
        print()

        # Preview
        if len(df) > 0:
            print("📋 PREVIEW (Primeras 3 filas):")
            print(df.head(3).to_string())
            print()

        return nombre_archivo

    except Exception as e:
        print(f"✗ Error guardando datos: {e}")
        return None


# ============================================================================
# FUNCIÓN: Main - Orquestador principal
# ============================================================================

def main():
    """
    Función principal que orquesta todo el flujo de scraping.

    Flujo:
        1. Calcula fechas dinámicamente (últimos 2 días para optimización)
        2. Configura el driver
        3. Navega a TDLR
        4. Para cada ciudad: busca, extrae tabla, agrega coffee break
        5. Guarda datos finales
        6. Cierra navegador

    Retorna:
        int: 0 si éxito, 1 si falla.
    """

    # ===== Cálculos iniciales =====
    hoy = datetime.now()
    ayer = hoy - timedelta(days=1)

    fecha_inicio = ayer.strftime("%m/%d/%Y")
    fecha_fin = hoy.strftime("%m/%d/%Y")

    print("=" * 80)
    print("TDLR CONSTRUCTION PERMITS SCRAPER - VERSIÓN 7.1 (MODULAR SRP)")
    print("=" * 80)
    print()
    print("🔧 CONFIGURACIÓN:")
    print(f"   Ciudades: {', '.join(CIUDADES_OBJETIVO)}")
    print(f"   Rango de fechas: {fecha_inicio} a {fecha_fin} (Este mes)")
    print()

    # ===== Configurar driver =====
    driver = configurar_driver()
    if driver is None:
        print("✗ Inicialización fallida. Abortando.")
        return 1

    # ===== Navegar a TDLR =====
    if not navegar_a_tdlr(driver):
        driver.quit()
        print("✗ Navegación fallida. Abortando.")
        return 1

    # ===== Extraer datos por ciudad =====
    print("=" * 80)
    print("PASO 3: Extrayendo datos")
    print("=" * 80)
    print()

    datos_totales = []

    for idx, ciudad in enumerate(CIUDADES_OBJETIVO):
        # Buscar proyectos
        if buscar_proyectos_por_ciudad(driver, ciudad, fecha_inicio, fecha_fin):
            # Extraer tabla
            datos = extraer_tabla_resultados(driver)
            datos_totales.extend(datos)

        # Pausa entre búsquedas
        espera = random.uniform(2.0, 3.5)
        time.sleep(espera)

        # Coffee break (no después de la última ciudad)
        if idx < len(CIUDADES_OBJETIVO) - 1:
            coffee_break = random.uniform(12, 25)
            print(f"\n☕ Coffee Break: {coffee_break:.2f} segundos (descansando entre búsquedas)...")
            time.sleep(coffee_break)
            print()

    print()

    # ===== Guardar datos =====
    filename = guardar_datos(datos_totales)

    # ===== Finalizar =====
    print("=" * 80)
    print("Finalizando...")
    print("=" * 80)

    driver.quit()
    print("✓ Navegador cerrado")
    print()
    print("=" * 80)
    print("✅ SCRIPT COMPLETADO")
    print("=" * 80)
    print()
    print("📊 RESUMEN:")
    print(f"   • Ciudades procesadas: {len(CIUDADES_OBJETIVO)}")
    print(f"   • Total leads extraídos: {len(datos_totales)}")
    print(f"   • Archivo: {filename if filename else 'N/A'}")
    print()

    return 0


# ============================================================================
# BLOQUE: Ejecución principal
# ============================================================================

if __name__ == "__main__":
    """
    Script se ejecuta solo si es llamado directamente (no importado).
    """
    sys.exit(main())


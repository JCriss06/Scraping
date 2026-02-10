"""
Script de Diagnóstico - Para entender la estructura real de la página
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

print("=" * 80)
print("SCRIPT DE DIAGNÓSTICO - Analizando estructura de la página")
print("=" * 80)
print()

service = Service(ChromeDriverManager().install())
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")

driver = webdriver.Chrome(service=service, options=chrome_options)

try:
    url = "https://www.tdlr.texas.gov/TABS/Search"
    driver.get(url)
    print(f"✓ Página cargada: {url}")
    time.sleep(3)

    print("\n" + "=" * 80)
    print("ANALIZANDO ESTRUCTURA DE LA PÁGINA")
    print("=" * 80 + "\n")

    # Buscar todos los inputs
    print("📋 INPUTS encontrados:")
    inputs = driver.find_elements(By.TAG_NAME, "input")
    for i, inp in enumerate(inputs):
        name = inp.get_attribute("name")
        id_attr = inp.get_attribute("id")
        type_attr = inp.get_attribute("type")
        print(f"   {i+1}. name='{name}' | id='{id_attr}' | type='{type_attr}'")

    # Buscar todos los selects
    print("\n📋 SELECTS (Dropdowns) encontrados:")
    selects = driver.find_elements(By.TAG_NAME, "select")
    for i, sel in enumerate(selects):
        name = sel.get_attribute("name")
        id_attr = sel.get_attribute("id")
        print(f"   {i+1}. name='{name}' | id='{id_attr}'")

    # Buscar todos los botones
    print("\n📋 BOTONES encontrados:")
    buttons = driver.find_elements(By.TAG_NAME, "button")
    for i, btn in enumerate(buttons):
        text = btn.text.strip()
        id_attr = btn.get_attribute("id")
        name = btn.get_attribute("name")
        type_attr = btn.get_attribute("type")
        print(f"   {i+1}. text='{text}' | id='{id_attr}' | name='{name}' | type='{type_attr}'")

    # Buscar elemento de búsqueda específico
    print("\n📋 Buscando campo 'Search':")
    try:
        search_elem = driver.find_element(By.ID, "Search")
        print(f"   ✓ Encontrado elemento con id='Search'")
        print(f"     Tipo: {search_elem.tag_name}")
        print(f"     Texto: {search_elem.text}")
    except:
        print(f"   ✗ No encontrado elemento con id='Search'")

    # Buscar campo Location Address
    print("\n📋 Buscando campo 'Location Address':")
    try:
        location = driver.find_element(By.NAME, "Location Address")
        print(f"   ✓ Encontrado elemento con name='Location Address'")
    except:
        print(f"   ✗ No encontrado elemento con name='Location Address'")

    # Buscar por otros atributos comunes
    print("\n📋 Buscando por text content 'Search':")
    try:
        search_buttons = driver.find_elements(By.XPATH, "//button[contains(text(), 'Search')]")
        print(f"   ✓ Encontrados {len(search_buttons)} botones con texto 'Search'")
        for btn in search_buttons:
            print(f"     - {btn.get_attribute('id')} | {btn.get_attribute('class')}")
    except:
        print(f"   ✗ Error buscando botones")

    print("\n" + "=" * 80)
    print("Presiona Enter para cerrar el navegador...")
    print("=" * 80)
    input()

finally:
    driver.quit()
    print("\n✓ Navegador cerrado")

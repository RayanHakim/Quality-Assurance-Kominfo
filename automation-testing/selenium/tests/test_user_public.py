import pytest
import os
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException

# Path
BASE_SCREENSHOT_PATH = os.path.join("automation-testing", "selenium", "screenshots")

def test_search_functionality(driver):
    """Menguji fitur pencarian dengan menangani potensi interupsi klik"""
    driver.get("http://127.0.0.1:5000/")
    wait = WebDriverWait(driver, 15)
    
    #input pencarian
    search_input = wait.until(EC.presence_of_element_located((By.ID, "search-input")))
    search_query = "Berita"
    search_input.clear()
    search_input.send_keys(search_query)
    
    # Mencari tombol submit di samping input
    search_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Cari')]")
    
    try:
        search_button.click()
    except ElementClickInterceptedException:

        driver.execute_script("arguments[0].click();", search_button)
    
    # Tunggu hasil render 
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "main")))
    
    driver.save_screenshot(os.path.join(BASE_SCREENSHOT_PATH, "user_search_success.png"))
    assert search_query.lower() in driver.page_source.lower()

def test_accessibility_toggle_mode(driver):
    """Menguji perubahan mode (Default Dark -> Light)"""
    driver.get("http://127.0.0.1:5000/")
    wait = WebDriverWait(driver, 15)
    
    # 1. Buka Sidebar Aksesibilitas
    acc_btn = wait.until(EC.element_to_be_clickable((By.ID, "accessibility-button")))
    acc_btn.click()
    
    # 2. Klik Toggle Mode (ID: dark-mode-toggle)
    toggle_label = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "label[for='dark-mode-toggle']")))
    toggle_label.click()
    
    time.sleep(2) # Tunggu transisi script dark-mode.js
    
    body = driver.find_element(By.TAG_NAME, "body")
    classes = body.get_attribute("class")
    
    driver.save_screenshot(os.path.join(BASE_SCREENSHOT_PATH, "user_mode_toggle_check.png")) 
    print(f"Body classes after toggle: {classes}")
    assert "dark" not in classes or "light" in classes

def test_kanal_aduan_popup_interaction(driver):
    """Menguji popup kanal aduan dan interaksi di dalamnya"""
    driver.get("http://127.0.0.1:5000/")
    wait = WebDriverWait(driver, 15)
    
    # 1. Klik tombol kanal aduan (Icon chat)
    aduan_btn = wait.until(EC.element_to_be_clickable((By.ID, "kanalAduanButton")))
    driver.execute_script("arguments[0].scrollIntoView();", aduan_btn)
    aduan_btn.click()
    
    # 2. Tunggu Modal muncul dan pastikan terlihat
    popup_content = wait.until(EC.visibility_of_element_located((By.ID, "popupContent")))
    
    # 3. Tes klik salah satu link di dalam popup (Contoh: Lapor SPAN)

    link_lapor = wait.until(EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "Lapor SPAN")))
    assert link_lapor.is_displayed()
    
    # 4. Tutup popup menggunakan tombol '×' (ID: tutupPopup)
    close_btn = wait.until(EC.element_to_be_clickable((By.ID, "tutupPopup")))
    
    driver.execute_script("arguments[0].click();", close_btn)
    
    # 5. Verifikasi popup hilang
    wait.until(EC.invisibility_of_element_located((By.ID, "popupKanalAduan")))
    driver.save_screenshot(os.path.join(BASE_SCREENSHOT_PATH, "user_aduan_popup_closed.png"))
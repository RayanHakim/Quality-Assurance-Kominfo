import logging
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Setup path log & screenshot
LOG_PATH = "automation-testing/selenium/logs/test_log.txt"
SCREENSHOT_PATH = "automation-testing/selenium/screenshots/"
os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
os.makedirs(SCREENSHOT_PATH, exist_ok=True)

logging.basicConfig(filename=LOG_PATH, level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def test_login_success(driver):
    """Test login admin berhasil"""
    wait = WebDriverWait(driver, 10)
    
    try:
        # Buka halaman login
        driver.get("http://127.0.0.1:5000/admin/login")
        wait.until(EC.presence_of_element_located((By.ID, "username")))
        
        # Input kredensial
        driver.find_element(By.ID, "username").send_keys("admin")
        driver.find_element(By.ID, "password").send_keys("admin123")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Verifikasi redirect ke dashboard
        wait.until(EC.url_contains("/admin"))
        assert "/admin" in driver.current_url
        
        # Screenshot SUKSES 
        driver.save_screenshot(f"{SCREENSHOT_PATH}login_success.png")
        logging.info("✅ LOGIN SUKSES")
        
    except Exception as e:
        # Screenshot GAGAL 
        driver.save_screenshot(f"{SCREENSHOT_PATH}login_gagal.png")
        logging.error(f"❌ LOGIN GAGAL: {e}")
        raise

def test_login_failed(driver):
    """Test login dengan kredensial salah"""
    wait = WebDriverWait(driver, 10)
    
    try:
        # Buka halaman login
        driver.get("http://127.0.0.1:5000/admin/login")
        wait.until(EC.presence_of_element_located((By.ID, "username")))
        
        # Input kredensial salah
        driver.find_element(By.ID, "username").send_keys("salah")
        driver.find_element(By.ID, "password").send_keys("salah")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Verifikasi tetap di login page
        wait.until(EC.url_contains("/admin/login"))
        assert "/admin/login" in driver.current_url
        
        # Screenshot SUKSES test 
        driver.save_screenshot(f"{SCREENSHOT_PATH}login_failed_success.png")
        logging.info("✅ TEST LOGIN GAGAL SUKSES")
        
    except Exception as e:
        # Screenshot ERROR test 
        driver.save_screenshot(f"{SCREENSHOT_PATH}login_failed_error.png")
        logging.error(f"❌ TEST LOGIN GAGAL ERROR: {e}")
        raise
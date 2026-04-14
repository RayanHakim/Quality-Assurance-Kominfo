import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

SCREENSHOT_PATH = "automation-testing/selenium/screenshots/"

def test_add_new_news(driver):
    """Test tambah berita baru lengkap"""
    wait = WebDriverWait(driver, 15)
    
    try:
        # 1. LOGIN ADMIN
        driver.get("http://127.0.0.1:5000/admin/login")
        wait.until(EC.presence_of_element_located((By.ID, "username")))
        driver.find_element(By.ID, "username").send_keys("admin")
        driver.find_element(By.ID, "password").send_keys("admin123")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        wait.until(EC.url_contains("/admin"))
        
        # 2. KE HALAMAN BERITA
        driver.get("http://127.0.0.1:5000/admin/berita")
        
        # 3. KLIK TAMBAH BERITA
        tambah_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Tambahkan Berita')]")))
        tambah_btn.click()
        
        # 4. ISI FORM MODAL
        modal = wait.until(EC.visibility_of_element_located((By.ID, "modalTambah")))
        driver.execute_script("arguments[0].scrollTop = 0;", modal)
        
        # Judul
        judul = wait.until(EC.visibility_of_element_located((By.NAME, "judul")))
        judul.clear()
        judul.send_keys("Testing Selenium Berita")
        
        # TinyMCE konten
        iframe = wait.until(EC.frame_to_be_available_and_switch_to_it((By.CSS_SELECTOR, ".tox-edit-area__iframe")))
        body = wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        body.clear()
        body.send_keys("Ini isi berita automation test")
        driver.switch_to.default_content()
        
        # 5. SUBMIT
        submit_btn = wait.until(EC.presence_of_element_located((By.XPATH, "//button[@type='submit' and contains(@class, 'btn-danger')]")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        time.sleep(1)
        driver.execute_script("arguments[0].click();", submit_btn)
        
        # 6. HANDLE ALERT
        try:
            alert = wait.until(EC.alert_is_present())
            logging.info(f"Alert: {alert.text}")
            alert.accept()
        except TimeoutException:
            logging.info("Tidak ada alert")
        
        # 7. VERIFIKASI SUKSES
        wait.until(lambda driver: "/admin/berita" in driver.current_url)
        assert "berita" in driver.current_url.lower()
        
        # Screenshot SUKSES 
        driver.save_screenshot(f"{SCREENSHOT_PATH}berita_sukses.png")
        logging.info("✅ TAMBAH BERITA SUKSES")
        
    except Exception as e:
        # Screenshot GAGAL 
        driver.save_screenshot(f"{SCREENSHOT_PATH}berita_gagal.png")
        logging.error(f"❌ TAMBAH BERITA GAGAL: {e}")
        logging.error(f"URL saat ini: {driver.current_url}")
        raise
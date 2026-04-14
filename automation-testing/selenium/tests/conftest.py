import pytest
import os
import logging
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Buat folder logs & screenshots
BASE_DIR = "automation-testing/selenium"
LOG_DIR = os.path.join(BASE_DIR, "logs")
SCREENSHOT_DIR = os.path.join(BASE_DIR, "screenshots")
os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

# Setup log file dengan timestamp
log_file = os.path.join(LOG_DIR, f"test_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
logging.basicConfig(filename=log_file, level=logging.INFO, 
                   format="%(asctime)s - %(levelname)s - %(message)s", force=True)

# Fixture: Chrome driver sekali pakai
@pytest.fixture
def driver():
    """Setup Chrome driver"""
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")  # Buka full screen
    
    driver = webdriver.Chrome(service=service, options=options)
    yield driver  # Berikan ke test
    driver.quit()  # Tutup setelah test

# Hook: Log hasil test otomatis
def pytest_runtest_logreport(report):
    """Log PASS/FAIL ke file"""
    if report.when == "call":  # Hanya saat test dijalankan
        if report.passed:
            logging.info(f"✅ {report.nodeid} SUKSES")
        elif report.failed:
            logging.error(f"❌ {report.nodeid} GAGAL")
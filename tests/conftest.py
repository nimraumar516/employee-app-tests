import os
import uuid

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = os.environ.get("BASE_URL", "http://localhost:8200").rstrip("/")


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture
def driver():
    opts = webdriver.ChromeOptions()
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--window-size=1366,900")
    if os.environ.get("CHROME_BIN"):
        opts.binary_location = os.environ["CHROME_BIN"]
    service = Service(os.environ["CHROMEDRIVER_PATH"]) if os.environ.get("CHROMEDRIVER_PATH") else Service()
    drv = webdriver.Chrome(service=service, options=opts)
    drv.implicitly_wait(3)
    yield drv
    drv.quit()


def unique(prefix="Test"):
    return f"{prefix} {uuid.uuid4().hex[:8]}"


def wait_for(driver, by, value, timeout=10):
    return WebDriverWait(driver, timeout).until(EC.presence_of_element_located((by, value)))


def add_employee(driver, name, email=None, position="Tester", salary="50000"):
    """Fill and submit the Add Employee form."""
    email = email or f"{uuid.uuid4().hex[:10]}@example.com"
    driver.get(f"{BASE_URL}/add.php")
    for field, val in (("name", name), ("email", email), ("position", position), ("salary", salary)):
        el = driver.find_element(By.ID, field)
        el.clear()
        el.send_keys(val)
    driver.find_element(By.ID, "submit-btn").click()
    return email


def row_for(driver, name):
    """Return the table row whose name cell matches exactly, or None."""
    for row in driver.find_elements(By.CSS_SELECTOR, "#employee-table tbody tr"):
        if row.find_element(By.CSS_SELECTOR, "td.name").text == name:
            return row
    return None

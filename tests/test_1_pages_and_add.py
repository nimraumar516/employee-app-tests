"""Selenium test suite (part 1): pages, add employee, validation."""
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By

from conftest import BASE_URL, add_employee, row_for, unique, wait_for


# 1
def test_home_page_loads_with_title(driver):
    driver.get(f"{BASE_URL}/index.php")
    assert "Employee Manager" in driver.title
    assert driver.find_element(By.ID, "page-title").text == "Employee Records"


# 2
def test_navigation_bar_links_present(driver):
    driver.get(BASE_URL)
    assert driver.find_element(By.ID, "nav-home").is_displayed()
    assert driver.find_element(By.ID, "nav-add").text == "Add Employee"


# 3
def test_seed_data_loaded_from_database(driver):
    driver.get(BASE_URL)
    names = [c.text for c in driver.find_elements(By.CSS_SELECTOR, "#employee-table td.name")]
    assert "Ali Khan" in names


# 4
def test_table_has_expected_headers(driver):
    driver.get(BASE_URL)
    headers = [th.text for th in driver.find_elements(By.CSS_SELECTOR, "#employee-table th")]
    assert headers == ["ID", "Name", "Email", "Position", "Salary (Rs.)", "Actions"]


# 5
def test_add_page_opens_from_nav(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "nav-add").click()
    assert driver.find_element(By.ID, "page-title").text == "Add Employee"
    for field in ("name", "email", "position", "salary"):
        assert driver.find_element(By.ID, field).is_displayed()


# 6
def test_add_employee_success(driver):
    name = unique("Add")
    add_employee(driver, name, position="Developer", salary="75000")
    assert "added successfully" in wait_for(driver, By.ID, "flash").text
    row = row_for(driver, name)
    assert row is not None
    assert row.find_element(By.CSS_SELECTOR, "td.position").text == "Developer"
    assert row.find_element(By.CSS_SELECTOR, "td.salary").text == "75,000.00"


# 7
def test_add_employee_empty_form_shows_errors(driver):
    driver.get(f"{BASE_URL}/add.php")
    driver.find_element(By.ID, "submit-btn").click()
    errors = wait_for(driver, By.ID, "errors").text
    assert "Name is required" in errors
    assert "valid email" in errors
    assert "Position is required" in errors


# 8
def test_add_employee_invalid_email_rejected(driver):
    add_employee(driver, unique("BadEmail"), email="not-an-email")
    assert "valid email" in wait_for(driver, By.ID, "errors").text


# 9
def test_add_employee_negative_salary_rejected(driver):
    add_employee(driver, unique("NegSalary"), salary="-100")
    assert "Salary must be a non-negative number" in wait_for(driver, By.ID, "errors").text


# 10
def test_add_employee_non_numeric_salary_rejected(driver):
    add_employee(driver, unique("TextSalary"), salary="abc")
    assert "Salary must be a non-negative number" in wait_for(driver, By.ID, "errors").text


# 11
def test_duplicate_email_rejected(driver):
    email = add_employee(driver, unique("Dup1"))
    add_employee(driver, unique("Dup2"), email=email)
    assert "already exists" in wait_for(driver, By.ID, "errors").text

"""Selenium test suite (part 2): edit, delete, search, security, navigation."""
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By

from conftest import BASE_URL, add_employee, row_for, unique, wait_for


# 12
def test_form_keeps_values_after_validation_error(driver):
    name = unique("Sticky")
    add_employee(driver, name, email="bad")
    assert driver.find_element(By.ID, "name").get_attribute("value") == name


# 13
def test_edit_employee_updates_record(driver):
    name = unique("Edit")
    add_employee(driver, name, position="Intern")
    row_for(driver, name).find_element(By.CLASS_NAME, "edit-link").click()
    assert driver.find_element(By.ID, "page-title").text == "Edit Employee"
    pos = driver.find_element(By.ID, "position")
    pos.clear()
    pos.send_keys("Senior Engineer")
    driver.find_element(By.ID, "submit-btn").click()
    assert "updated successfully" in wait_for(driver, By.ID, "flash").text
    assert row_for(driver, name).find_element(By.CSS_SELECTOR, "td.position").text == "Senior Engineer"


# 14
def test_edit_nonexistent_employee_shows_not_found(driver):
    driver.get(f"{BASE_URL}/edit.php?id=999999")
    assert "not found" in driver.find_element(By.ID, "not-found").text


# 15
def test_delete_employee(driver):
    name = unique("Delete")
    add_employee(driver, name)
    row_for(driver, name).find_element(By.CLASS_NAME, "delete-btn").click()
    Alert(driver).accept()
    assert "deleted successfully" in wait_for(driver, By.ID, "flash").text
    assert row_for(driver, name) is None


# 16
def test_delete_cancel_keeps_record(driver):
    name = unique("KeepMe")
    add_employee(driver, name)
    row_for(driver, name).find_element(By.CLASS_NAME, "delete-btn").click()
    Alert(driver).dismiss()
    assert row_for(driver, name) is not None


# 17
def test_search_by_name(driver):
    name = unique("Searchable")
    add_employee(driver, name)
    driver.get(BASE_URL)
    box = driver.find_element(By.ID, "search")
    box.send_keys(name)
    driver.find_element(By.ID, "search-btn").click()
    names = [c.text for c in driver.find_elements(By.CSS_SELECTOR, "#employee-table td.name")]
    assert names == [name]
    assert driver.find_element(By.ID, "count").text.startswith("1 ")


# 18
def test_search_no_results(driver):
    driver.get(f"{BASE_URL}/index.php?q=zzz_no_such_employee_zzz")
    assert driver.find_element(By.ID, "no-records").text == "No records found."


# 19
def test_clear_search_restores_full_list(driver):
    driver.get(f"{BASE_URL}/index.php?q=Ali")
    driver.find_element(By.ID, "clear-search").click()
    assert driver.find_element(By.ID, "search").get_attribute("value") == ""
    assert len(driver.find_elements(By.CSS_SELECTOR, "#employee-table tbody tr")) >= 3


# 20
def test_xss_input_is_escaped(driver):
    name = "<b>x</b>" + unique("")[1:]
    add_employee(driver, name)
    row = row_for(driver, name)
    assert row is not None  # raw text shown, so the tag was escaped, not rendered
    assert not row.find_elements(By.CSS_SELECTOR, "td.name b")


# 21
def test_cancel_link_returns_home(driver):
    driver.get(f"{BASE_URL}/add.php")
    driver.find_element(By.ID, "cancel-link").click()
    assert driver.find_element(By.ID, "page-title").text == "Employee Records"

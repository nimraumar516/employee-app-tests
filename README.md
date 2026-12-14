# Employee Manager – Selenium Test Suite

CSC418 DevOps for Cloud Computing – Assignment 3
Nimra Umar (FA23-BCT-031)

21 automated Selenium test cases (Python + pytest) for the
[Employee Manager app](https://github.com/nimraumar516/employee-app), running in **headless Chrome**
inside a Docker container (Python + Chromium + ChromeDriver).

## Run

```bash
docker build -t empapp-selenium-tests .
docker run --rm --network empapp_net -e BASE_URL=http://web -v "$PWD/reports:/tests/reports" empapp-selenium-tests
```

Results: `reports/results.xml` (JUnit) and `reports/report.html`.

## Test cases

| # | Test | Checks |
|---|------|--------|
| 1 | test_home_page_loads_with_title | Home page title and heading |
| 2 | test_navigation_bar_links_present | Nav links visible |
| 3 | test_seed_data_loaded_from_database | Seed rows come from MySQL |
| 4 | test_table_has_expected_headers | Table columns |
| 5 | test_add_page_opens_from_nav | Add form opens with all fields |
| 6 | test_add_employee_success | Create record, shown in table |
| 7 | test_add_employee_empty_form_shows_errors | Required-field validation |
| 8 | test_add_employee_invalid_email_rejected | Email validation |
| 9 | test_add_employee_negative_salary_rejected | Salary ≥ 0 |
| 10 | test_add_employee_non_numeric_salary_rejected | Salary numeric |
| 11 | test_duplicate_email_rejected | DB unique constraint |
| 12 | test_form_keeps_values_after_validation_error | Sticky form values |
| 13 | test_edit_employee_updates_record | Update record |
| 14 | test_edit_nonexistent_employee_shows_not_found | 404 handling |
| 15 | test_delete_employee | Delete with confirm dialog |
| 16 | test_delete_cancel_keeps_record | Cancel delete |
| 17 | test_search_by_name | Search filter |
| 18 | test_search_no_results | Empty search result |
| 19 | test_clear_search_restores_full_list | Clear search |
| 20 | test_xss_input_is_escaped | HTML is escaped (no XSS) |
| 21 | test_cancel_link_returns_home | Cancel navigation |

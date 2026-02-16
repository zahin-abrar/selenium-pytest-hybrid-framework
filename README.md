
# Selenium Pytest Hybrid Automation Framework
Python | Selenium | Pytest | Allure | POM | Data-Driven

Production-style hybrid test automation framework demonstrating scalable architecture design.


---

## Overview

This project is a hybrid test automation framework built using Python, Selenium WebDriver, and Pytest.  
It demonstrates real-world automation architecture principles such as layered design, reusable components, centralized configuration, data-driven testing, and reporting integration.

The goal of this project is not only to automate tests but to design a scalable and maintainable automation framework similar to those used in production environments.

---

## Architecture Summary

The framework follows a layered architecture:

Tests → BaseTest → Fixtures → Page Objects → BasePage → Selenium → Browser

Each layer has a single responsibility, ensuring separation of concerns and easy maintainability.

---

## Key Features

- Page Object Model design pattern
- Centralized driver management using pytest fixtures
- Config-driven execution (browser + URL configurable)
- Excel-based data-driven testing
- Automatic screenshot capture on failure
- Allure reporting integration
- Reusable BasePage action layer
- Clean test logic separated from UI logic
- Scalable architecture design

---

## Tech Stack

- Language: Python
- Automation Tool: Selenium WebDriver
- Test Runner: Pytest
- Reporting: Allure
- Data Source: Excel (openpyxl)
- Configuration: ConfigParser

![Framework Architecture](framework_architecture.png)

---

## Folder Structure

```
project_root/
│
├── configurations/
│     └── config.ini
│
├── docs/
│     ├── PART_1_Foundations.md
│     ├── PART_2_Architecture.md
│     ├── PART_3_Data_Reporting.md
│     ├── PART_4_Design_Patterns.md
│     ├── PART_5_Interview_Engineering.md
│     └── PART_6_Roadmap.md
│
├── pages/
│     ├── BasePage.py
│     ├── HomePage.py
│     ├── LoginPage.py
│     ├── AccountPage.py
│     └── SearchPage.py
│
├── tests/
│     ├── BaseTest.py
│     ├── conftest.py
│     ├── test_Login.py
│     └── test_Search.py
│
├── utilities/
│     ├── ExcelUtils.py
│     └── ReadConfigurations.py
│
└── framework_architecture.png
```

---

## Execution Flow

1. Pytest discovers test files.
2. conftest.py loads fixtures.
3. Browser launches based on config.
4. Tests create page objects.
5. Page objects interact with UI.
6. Assertions validate behavior.
7. Screenshot captured if failure occurs.
8. Driver closes after execution.

---

## How to Run Tests

Install dependencies:

```
pip install selenium pytest openpyxl allure-pytest
```

Run tests:

```
pytest
```

Generate Allure report:

```
pytest --alluredir=reports
allure serve reports
```

---

## Data Driven Testing

Test data is stored externally in Excel files.

Advantages:
- reusable test logic
- easier maintenance
- supports multiple test inputs
- business users can edit test data

Each Excel row is executed as an independent test case.

---

## Design Decisions

Why Page Object Model?
→ Keeps tests readable and maintainable.

Why fixtures for driver?
→ Centralizes setup/teardown logic.

Why config file?
→ Allows environment switching without code edits.

Why BasePage?
→ Avoids repeating Selenium logic.

Why no driver in tests?
→ Ensures test isolation and scalability.

---

## Framework Strengths

This framework demonstrates understanding of:

- abstraction
- dependency injection
- modular design
- scalable architecture
- maintainable automation design

These are essential skills expected from automation engineers and SDETs.

---

## Improvement Roadmap

Future enhancements that can be added:

- logging system
- explicit wait wrappers
- parallel execution support
- CI/CD integration
- Docker execution
- cloud grid support
- retry logic
- environment profiles

---

## Interview Talking Points

This framework can be explained as:

"A hybrid automation framework built with Selenium and Pytest that uses Page Object Model for UI abstraction, fixtures for driver lifecycle management, Excel for data-driven testing, and Allure for reporting. It follows a layered architecture to ensure maintainability, reusability, and scalability."

---

## Learning Outcomes

Through this project, the following concepts were implemented and understood:

- automation framework design
- pytest lifecycle
- dependency injection
- test architecture
- reporting integration
- reusable design patterns

---

## Author

Created as a learning and portfolio project to demonstrate automation framework design skills.

---

END

# Shady Meadows B&B & Restful-Booker — End-to-End QA Audit

**Author:** Bathi Dileep Naidu  
**Target Applications:**  
- **Web UI:** `https://automationintesting.online/` (Shady Meadows B&B)  
- **REST API:** `https://restful-booker.herokuapp.com/` (Restful-Booker Platform)  

---

## Project Overview

This repository contains a complete multi-layer Quality Assurance audit covering:
1. **Exploratory UI & Responsiveness Testing:** Functional, boundary, booking conflict, and mobile viewport (`375 × 812`) defect discovery (`BUG-01` – `BUG-08`).
2. **REST API Testing & UI-vs-API Replay Verification:** 15-request chained CRUD, authentication, negative, and boundary test suite executed via Postman Collection Runner (`49/49` assertions passed).
3. **PostgreSQL Data Validation & Integrity Audit:** Schema constraint, orphan foreign-key, overlapping reservation, pricing calculation, and duplicate record queries executed on PostgreSQL v19.
4. **Automated End-to-End UI Testing:** 6 automated browser test cases built with Python 3, Playwright, and Pytest.

---

## Repository Structure

```text
SHADYMEADOWS_QA/
├── api/
│   ├── collections.json          # Exported Postman v2.1 API test collection (15 requests)
│   └── environment.json          # Postman environment variables (baseUrl, token, bookingId)
├── evidence/
│   ├── Data validation po.../    # PostgreSQL query & defect output screenshots
│   ├── E2E-01_PYTEST_R.../       # Playwright + Pytest terminal execution proof
│   ├── postman api testin.../    # Postman Runner & individual endpoint test screenshots
│   └── UI Responsiveness.../     # Exploratory UI, calendar conflict & mobile layout screenshots
├── report/
│   └── Report.pdf                # Full QA Audit & Test Execution Report with embedded screenshots
├── tests/
│   └── test_shady_meadows.py     # 6 automated Playwright + Pytest E2E UI tests
├── .gitignore
├── pytest.ini
└── README.md

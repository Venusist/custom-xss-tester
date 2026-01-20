# Custom Python XSS Tester (SOC-Oriented)

This project is a custom Python-based web vulnerability testing tool designed to detect
potential **Reflected XSS** vulnerabilities in web applications.

The tool sends multiple payloads via **POST requests** to a target form endpoint and
analyzes server responses to determine whether user input is:
- Reflected directly
- HTML-encoded
- Filtered or sanitized

---

## 🔍 Features

- POST-based form submission testing
- Multiple XSS payload testing
- Response analysis (reflection vs encoding vs filtering)
- SOC-oriented output and interpretation

---

## 🛠 Technologies Used

- Python 3
- requests library
- HTTP / Web Security fundamentals

---

## ⚠️ Ethical Notice

This tool is intended **for educational purposes only**.
Only test applications you own or have explicit permission to test.

---




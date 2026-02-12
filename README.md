# Key-Guard 🛡️

**Key-Guard** is a Python-based security scanner designed to prevent credential leaks. It scans your local environment for hardcoded API keys, tokens, and secrets before they reach production.

## 🚀 Features
- **Regex Detection:** Identifies GitHub, AWS, and generic API patterns.
- **Multiformat Support:** Scans `.py`, `.env`, `.json`, and `.txt` files.
- **Security-First:** Built to integrate into DevSecOps workflows.

## 🛠️ Usage
1. Place `guard.py` in your project root.
2. Run: `python3 guard.py`

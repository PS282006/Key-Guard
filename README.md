# Key-Guard 🔍

A lightweight pre-commit and local directory scanner that detects exposed API keys, access tokens, and cloud secrets before they are committed to version control.

## What It Does
Key-Guard recursively traverses directories and audits common source and configuration files (`.py`, `.env`, `.json`, `.txt`) against targeted regular expressions. It flags high-risk credential signatures including:
- GitHub Personal Access Tokens (`ghp_*`)
- AWS Access Key IDs (`AKIA*`)
- High-entropy generic API keys and bearer tokens

## Why I Built It
Leaked credentials remain one of the most common causes of initial access in security breaches. Third-party CI/CD scanner tools are often heavy or cloud-dependent. I built Key-Guard as a fast, local-first utility to catch leaks directly on developer machines before git staging or pushing to remote repositories.

## Tech Stack
- **Language:** Python 3.x
- **Core Modules:** `re` (Pattern matching), `os` (Recursive directory walking), `sys`
- **Dependencies:** None (Zero external dependencies)

## How to Run
1. Clone the repository into your project root:
   ```bash
   git clone https://github.com/PS282006/Key-Guard.git
   cd Key-Guard
   ```
2. Run the audit against the current directory:
   ```bash
   python3 guard.py
   ```
3. Key-Guard will output discovered file locations, matching line numbers, and the type of secret detected.

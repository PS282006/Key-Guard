import re
import os
import sys

# Professional-grade Regex patterns for secrets
PATTERNS = {
    "Generic API Key": r"(?:key|api|token).{0,10}=.{0,10}['\"]([a-zA-Z0-9]{20,})['\"]",
    "GitHub Token": r"ghp_[a-zA-Z0-9]{36}",
    "AWS Access Key": r"AKIA[0-9A-Z]{16}",
}

def scan_files():
    print("🔍 Key-Guard is scanning your directory for vulnerabilities...")
    found_issue = False
    
    for root, _, files in os.walk("."):
        for file in files:
            if file.endswith((".py", ".env", ".json", ".txt")):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r') as f:
                        content = f.read()
                        for key_type, pattern in PATTERNS.items():
                            if re.findall(pattern, content, re.IGNORECASE):
                                print(f"❌ [VULNERABILITY] {key_type} found in: {file_path}")
                                found_issue = True
                except:
                    continue
    
    if not found_issue:
        print("✅ No secrets detected. Your code looks secure!")

if __name__ == "__main__":
    scan_files()
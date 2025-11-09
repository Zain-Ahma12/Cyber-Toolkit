# 🛡️ Cyber Security Command-Line Toolkit (Python)

A **console-based Cyber Security toolkit** built in Python inside a **virtual environment (venv)**.  
This project demonstrates **hashing**, **encryption**, **password strength analysis**, and **file integrity verification** — all accessible through an interactive command-line menu.

---

## 🧠 Project Overview

This project combines core cybersecurity concepts implemented with modern Python libraries:
- **Symmetric Encryption (AES)**
- **Asymmetric Encryption (RSA)**
- **File Hashing and Integrity Verification**
- **Password Strength Checking**
- **Password Hashing and Verification**
It provides a simple command-line interface where users can perform encryption, hashing, and password analysis securely.

# 🧩 Example Functions
- def aes_encrypt_decrypt(message: str) -> tuple[str, str, str]:
- def rsa_encrypt_decrypt(message: str) -> tuple[str, str]:
- def hash_file(file_path: str) -> str:
- def verify_integraty(file1: str, file2: str) -> str:
- def check_password_strength(password: str) -> str:
- def hash_password(password: str) -> bytes:
- def verify_password(entered_password: str, hashed_password: bytes) -> str:



---

## 📁 Folder Structure
```
 MY_VIRTUAL_ENV/
│
├── module/                     # all custom Python modules
|
│   ├── __pycache__/            # auto-generated; can ignore in Git
│   ├── encryption.py           # AES + RSA encryption/decryption
│   ├── hash.py                 # file hashing & integrity
│   ├── password.py             # password strength + hashing
│   └── test.py                 # optional testing module
│
├── sample_files/               # test or demo files
│   ├── change_copy.jpeg
│   ├── original_file.jpeg
│   ├── original_file_copy.jpeg
│   └── test_file.txt
│
├── Scripts/                    # venv scripts (auto-created)
├── Include/                    # venv include (auto-created)
├── Lib/                        # venv libraries (auto-created)
│
├── main.py                     # main console program
├── requirements.txt            # all dependencies
├── .gitignore                  # files to ignore in Git
└── pyvenv.cfg                  # venv configuration file
```

# Librabies Used:
| Library               | Purpose                       |
| --------------------- | ----------------------------- |
| `zxcvbn`              | Check password strength       |
| `bcrypt`              | Hashing passwords             |
| `hashlib`             | File hashing (SHA256)         |
| `secrets`             | Generate secure random values |
| `cryptography.hazmat` | AES-GCM & RSA encryption      |

# Dependencies
```
pip install zxcvbn bcrypt cryptography
```

# How to run
1. Create virtual environment (if not already created):
  ```
  python -m venv MY_VIRTUAL_ENV
  ```

3. Activate it:
   
     - Windows (PowerShell)/ terminal:
     ```
     MY_VIRTUAL_ENV\Scripts\activate
     ```
    - macOS / Linux:
     ```
     source MY_VIRTUAL_ENV/bin/activate
     ```
4. Install dependencies (see above).
  Run the CLI:

5. python main.py
   
  Follow the on-screen menu (choose 1–6) to run hashing, encryption or password tools.

---
# 🧑‍💻 Author

**Ahmad Zain**

**Cybersecurity Enthusiast | Python Developer**


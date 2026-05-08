# AI Changelog Writer

AI Changelog Writer is a simple Python project that automatically analyzes git-style commit logs and generates a clean, readable changelog.

The application categorizes commits into:

* Features
* Bug Fixes
* Updates

This project is beginner-friendly and useful for learning automation, text processing, and basic AI-style classification logic.

---

# Features

* Analyze commit logs automatically
* Generate formatted changelog
* Detect feature-related commits
* Detect bug-fix commits
* Lightweight and easy to use
* Beginner-friendly project

---

# Project Structure

```bash id="v1t8fy"
ai-changelog-writer/
│
├── main.py
├── sample_git_log.txt
├── requirements.txt
└── README.md
```

---

# Technologies Used

* Python
* File Handling
* Text Processing

---

# Installation

Install the required dependencies:

```bash id="s37dzd"
pip install -r requirements.txt
```

---

# Run the Project

```bash id="vif7xa"
python main.py
```

---

# Input File

The application reads commit logs from:

```bash id="u9y3t2"
sample_git_log.txt
```

Example:

```txt id="1uxo0d"
Added login authentication
Fixed payment gateway bug
Updated dashboard UI
Added export report feature
Fixed mobile responsive issue
Improved API performance
```

---

# How It Works

1. Reads commit logs from a text file
2. Analyzes each commit message
3. Detects keywords like:

   * Added
   * Feature
   * Fixed
   * Bug
4. Categorizes commits automatically
5. Generates a formatted changelog

---

# Example Output

```txt id="b52j0x"
========== CHANGELOG ==========

✨ Features
- Added login authentication
- Added export report feature

🐞 Bug Fixes
- Fixed payment gateway bug
- Fixed mobile responsive issue

🔧 Updates
- Updated dashboard UI
- Improved API performance

========== END ==========
```

---

# Future Improvements

* Real Git integration
* AI-generated release summaries
* Markdown export support
* OpenAI API integration
* Web dashboard support

---

# Author

Developed by Summy


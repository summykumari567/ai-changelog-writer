import os

# Read git log file
with open("sample_git_log.txt", "r") as file:
    git_logs = file.readlines()

print("\nAI Changelog Writer\n")

features = []
fixes = []
updates = []

# Simple AI-style classification
for log in git_logs:
    text = log.strip().lower()

    if "add" in text or "feature" in text:
        features.append(log.strip())

    elif "fix" in text or "bug" in text:
        fixes.append(log.strip())

    else:
        updates.append(log.strip())

# Generate changelog
print("========== CHANGELOG ==========\n")

if features:
    print("✨ Features")
    for item in features:
        print(f"- {item}")
    print()

if fixes:
    print("🐞 Bug Fixes")
    for item in fixes:
        print(f"- {item}")
    print()

if updates:
    print("🔧 Updates")
    for item in updates:
        print(f"- {item}")
    print()

print("========== END ==========")
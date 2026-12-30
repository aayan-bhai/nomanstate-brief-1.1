# Nomanstate Brief 1.1
## Environment Zero-to-One Setup

### Overview

This repository contains the environment setup and verification implementation for the Nomanstate AI-Native Builder, Week 1, Brief 1.1.

The objective is to establish a reproducible development environment and verify the availability of Python 3, Git, and FrankenReview.

### Toolchain

The development environment uses:

- Ubuntu on Windows Subsystem for Linux 2 (WSL2)
- Python 3
- Git
- FrankenReview (version >=12 and <13)
- An AI-assisted coding agent

### Setup Instructions

#### 1. Clone the repository

git clone https://github.com/aayan-bhai/nomanstate-brief-1.1.git
cd nomanstate-brief-1.1


#### 2. Create a Python virtual environment


python3 -m venv .venv
source .venv/bin/activate

#### 3. Install FrankenReview


python -m pip install --upgrade pip
python -m pip install "frankenreview>=12,<13"


#### 4. Run environment verification


python setup_verify.py

### Verification

The `setup_verify.py` script checks:

1. Python 3 availability.
2. Git installation and execution.
3. FrankenReview CLI availability.
4. FrankenReview version compatibility with the required >=12,<13 range.

**Actual detected versions:**

- Python: [INSERT ACTUAL VERSION]
- Git: [INSERT ACTUAL VERSION]
- FrankenReview: [INSERT ACTUAL VERSION]

**Verification script outcome:** [INSERT ACTUAL RESULT]

The script reports individual PASS/FAIL results and returns an appropriate process exit code.

### Repository Structure

nomanstate-brief-1.1/
├── .gitignore
├── .nomanstate/
│   └── task-proof.txt
├── README.md
└── setup_verify.py

### Assignment Information

- Programme: Nomanstate AI-Native Builder
- Week: 1
- Brief: 1.1
- Task: Environment Zero-to-One Setup
# Python Virtual Environments (`venv`) Implementation Guide

## What is a Virtual Environment?
A **Virtual Environment** is a self-contained directory that contains a Python installation for a particular version of Python, plus a number of additional packages.

**Why use it?** It prevents conflicts between project dependencies (e.g., Project A needs `numpy v1` and Project B needs `numpy v2`).

## Quick cheatsheet

### 1. Create a Virtual Environment
Run this in your project root directory:
```bash
# Mac/Linux
python3 -m venv venv
```
*This creates a folder named `venv` in your directory.*

### 2. Activate the Environment
You must activate it to use it.
```bash
# Mac/Linux
source venv/bin/activate
```
*Your terminal prompt should now show `(venv)`.*

### 3. Install Packages
Once activated, any install commands go into the virtual environment, not your global system.
```bash
pip install numpy pandas
```

### 4. Save Your Dependencies
It's best practice to save a list of your installed packages so others can recreate your environment.
```bash
pip freeze > requirements.txt
```

### 5. Install from Requirements
To install packages from a `requirements.txt` file (e.g., when cloning a repo):
```bash
pip install -r requirements.txt
```

### 6. Deactivate
When you are done working:
```bash
deactivate
```

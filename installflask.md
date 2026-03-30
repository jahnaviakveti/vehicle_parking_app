
# Installing SQLite on Linux

 Update Package Index
Make sure your system’s package list is up to date.
```bash
sudo apt update

🛠️ Step 2: Install SQLite
Install the SQLite command-line utility.
sudo apt install sqlite3 -y
Step 3: Verify Installation
Check the installed version of SQLite to ensure it’s installed properly.

sqlite3 --version


#  Python Flask Environment Setup (Ubuntu/Debian)

## 1. Install Python & pip
```bash
sudo apt install python3 python3-pip -y
```
Installs Python 3 and the `pip` package manager.

## 2. Install Virtual Environment Support
```bash
sudo apt install python3-venv -y
```
Installs the `venv` module used for creating isolated environments.

## 3. Create and Activate a Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```
Creates and activates a virtual environment named `venv`.

## 4. Install Flask
```bash
pip install flask
python3 -m flask --version
```
Installs Flask and verifies the installation.

## 5. Install Required Flask Extensions
```bash
pip install Flask Flask-Login Flask-SQLAlchemy Flask-WTF Flask-Session Werkzeug WTForms
```
Installs common libraries used in Flask apps:
- **Flask-Login** – User authentication
- **Flask-SQLAlchemy** – ORM/database layer
- **Flask-WTF** – Form handling
- **Flask-Session** – Server-side sessions
- **Werkzeug** – Utilities for secure password handling
- **WTForms** – Form validation and rendering

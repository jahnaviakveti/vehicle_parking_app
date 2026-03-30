# Vehicle Parking App - Setup and Run Instructions

Follow these steps to set up and run the **Vehicle Parking App (v11)**.

---

## 1. Navigate to the Project Directory

Use the `cd` command to move into the folder where your project is located:

```bash
cd /home/jahna/vehicle_parking_app_v11
```

**Explanation:**  
- `cd` (change directory) is used to navigate to your project folder.  
- Make sure this path exists and contains your `app.py` file.

---

## 2. Create a Virtual Environment

Create an isolated Python environment for your project:

```bash
python3 -m venv venv
```

**Explanation:**  
- `python3 -m venv venv`  
  - `python3` → Runs Python 3.  
  - `-m venv` → Uses the **venv module** to create a virtual environment.  
  - `venv` → Name of the virtual environment folder.  

This ensures all dependencies are installed locally and do not affect your system Python.

---

## 3. Activate the Virtual Environment

Activate the virtual environment so your terminal uses the isolated environment:

```bash
source venv/bin/activate
```

**Explanation:**  
- On **Linux/macOS**: Use `source venv/bin/activate`.  
- On **Windows (PowerShell)**: Use `venv\Scripts\Activate`.  
- After activation, your terminal prompt will change, usually showing `(venv)`.

---

## 4. Run the Application

Finally, start your Flask application:

```bash
python3 app.py
```

**Explanation:**  
- `python3 app.py` runs the Flask app defined in `app.py`.  
- If the app is correctly set up, you will see an output like:  

```
 * Running on http://127.0.0.1:5000/
 * Press CTRL+C to quit
```

---

## ✅ Notes

- Install dependencies before running if needed:  

```bash
pip install -r requirements.txt
```

- To **deactivate** the virtual environment, simply run:  

```bash
deactivate
```

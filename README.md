
# 🚗 Vehicle Parking App – Flask Technical and API Documentation

## 🗂️ Database Schema (SQLite - `parking.db`)
**Instance**  
```
instance/
└── parking.db
```

**Tables in `parking.db`:**  
- Users  
- Parking Lots  
- Parking Spots  
- Reservations  

---
---

## 🧾 Database Table Definitions

### Table: `parking_lots`
Stores information about parking lot locations.

| Column         | Data Type     | Constraints                    | Description                      |
|----------------|---------------|--------------------------------|----------------------------------|
| id             | INTEGER       | PRIMARY KEY, NOT NULL          | Unique identifier for the lot    |
| name           | VARCHAR(100)  | NOT NULL                       | Name of the parking lot          |
| address        | VARCHAR(200)  | NOT NULL                       | Street address                   |
| pin_code       | VARCHAR(10)   | NOT NULL                       | Area pin/zip code                |
| price_per_hour | FLOAT         | NOT NULL                       | Hourly parking fee               |
| max_spots      | INTEGER       | NOT NULL                       | Total parking spots available    |

---

### Table: `parking_spots`
Defines individual parking spots within a parking lot.

| Column | Data Type    | Constraints                           | Description                         |
|--------|--------------|---------------------------------------|-------------------------------------|
| id     | INTEGER      | PRIMARY KEY, NOT NULL                 | Unique identifier for the spot      |
| lot_id | INTEGER      | FOREIGN KEY → parking_lots(id)        | The lot this spot belongs to        |
| status | VARCHAR(1)   |                                       | Spot status (A = Available, O = Occupied, etc.) |

---

### Table: `reservations`
Logs each reservation made by users for specific parking spots.

| Column          | Data Type    | Constraints                          | Description                         |
|-----------------|--------------|--------------------------------------|-------------------------------------|
| id              | INTEGER      | PRIMARY KEY, NOT NULL                | Unique reservation ID               |
| user_id         | INTEGER      | FOREIGN KEY → users(id)              | User who made the reservation       |
| spot_id         | INTEGER      | FOREIGN KEY → parking_spots(id)      | Reserved spot                       |
| start_time      | DATETIME     |                                      | Start of reservation                |
| end_time        | DATETIME     |                                      | End of reservation                  |
| cost            | FLOAT        |                                      | Total cost of reservation           |
| vehicle_number  | VARCHAR(20)  | NOT NULL                             | Vehicle's registration number       |

---

### Table: `users`
Contains information about registered users of the system.

| Column   | Data Type     | Constraints             | Description                         |
|----------|---------------|-------------------------|-------------------------------------|
| id       | INTEGER       | PRIMARY KEY, NOT NULL   | Unique identifier for each user     |
| username | VARCHAR(80)   | NOT NULL, UNIQUE        | Chosen login name                   |
| email    | VARCHAR(120)  | NOT NULL, UNIQUE        | Email address                       |
| password | VARCHAR(200)  | NOT NULL                | Encrypted user password             |
| role     | VARCHAR(20)   |                         | User role (admin, user)             |

---

## 🔄 API Endpoint Summary

| Endpoint                           | HTTP Method | Description                        |
|------------------------------------|-------------|------------------------------------|
| `/auth/login`                      | GET         | Show login form                    |
| `/auth/register`                   | GET, POST   | Register a new user                |
| `/auth/logout`                     | GET         | Log out user                       |
| `/admin/dashboard`                 | GET         | Admin dashboard                    |
| `/admin/lot/add`                   | GET, POST   | Add a parking lot                  |
| `/admin/lot/edit/<lot_id>`        | GET, POST   | Edit a parking lot                 |
| `/admin/lot/<lot_id>/spots`       | GET         | View spots in a parking lot        |
| `/admin/lot/delete/<lot_id>`      | POST        | Delete a parking lot               |
| `/user/main`                       | GET         | Main user view                     |
| `/user/booking`                   | GET, POST   | View or create a booking           |


## 📁 Flask Code Structure

### 📦 Blueprints Controllers
```
controllers/
├── admin.py
├── auth.py
└── user.py
```

### 🧩 SQLAlchemy Models
```
models/
├── parking_lot.py
├── parking_spot.py
├── reservation.py
└── user.py
```

### 🖼️ Templates Directory (Jinja2)
```
templates/
├── admin/
│   ├── add_lot.html
│   ├── dashboard.html
│   ├── edit_lot.html
│   └── parking_spots.html
├── auth/
│   ├── login.html
│   └── register.html
├── base.html
└── user/
    ├── booking.html
    └── main.html
```

---

## 📘 API Documentation

### 🔐 Auth Services

#### **Login**
- `GET /auth/login`  
  *Serves login page.*  
  **Query Parameters:**  
  `next` (optional): redirect URL  
  **Sample:** `/auth/login?next=/user/main`

- `POST /auth/login`  
  *Authenticates user.*  
  **Sample Body:**
  ```json
  {
    "username": "testuser",
    "password": "testuser"
  }
  ```

**Controller:** `auth.py`  
**Route:** `@auth_bp.route('/login', methods=['GET', 'POST'])`  
**Tools:** Flask-Login, Werkzeug, SQLAlchemy  
**Template:** `login.html`  
**Model:** `user.py`

---

#### **Register**
- `GET /auth/register`  
  *Serves registration page.*

- `POST /auth/register`  
  *Registers new user.*  
  **Sample Body:**
  ```json
  {
    "username": "testuser",
    "email": "test@gmail.com",
    "password": "testuser",
    "confirm_password": "testuser"
  }
  ```

**Controller:** `auth.py`  
**Route:** `@auth_bp.route('/register', methods=['GET', 'POST'])`  
**Template:** `register.html`  
**Model:** `user.py`

---

#### **Logout**
- `GET /auth/logout`  
  *Logs out user.*  

**Controller:** `auth.py`  
**Route:** `@auth_bp.route('/logout')`  
**Template:** None (Redirect)  
**Model:** `user.py`

---

### 🛠️ Admin Services

#### **Dashboard**
- `GET /admin/dashboard`  
  *Admin dashboard overview.*

**Controller:** `admin.py`  
**Route:** `@admin_bp.route('/dashboard')`  
**Template:** `dashboard.html`  
**Model:** `parking_lot.py`, `user.py`

---

#### **Add Parking Lot**
- `GET /admin/lot/add`  
  *Form to add lot.*

- `POST /admin/lot/add`  
  *Submits new lot details.*  
  **Sample Body:**
  ```json
  {
    "name": "testlot",
    "address": "1st Street",
    "pin_code": "5600645",
    "price_per_hour": "12",
    "max_spots": "12"
  }
  ```

**Controller:** `admin.py`  
**Route:** `@admin_bp.route('/lot/add', methods=['GET', 'POST'])`  
**Template:** `add_lot.html`  
**Model:** `parking_lot.py`

---

#### **Edit Parking Lot**
- `GET /admin/lot/edit/<lot_id>`  
- `POST /admin/lot/edit/<lot_id>`  
*Edits parking lot details.*  
**Sample:** `/admin/lot/edit/1`

**Controller:** `admin.py`  
**Route:** `@admin_bp.route('/lot/edit/<int:lot_id>', methods=['GET', 'POST'])`  
**Template:** `edit_lot.html`  
**Model:** `parking_lot.py`

---

#### **View Lot Spots**
- `GET /admin/lot/<lot_id>/spots`  
*Lists all spots for a lot.*  
**Sample:** `/admin/lot/1/spots`

**Controller:** `admin.py`  
**Route:** `@admin_bp.route('/lot/<int:lot_id>/spots')`  
**Template:** `parking_spots.html`  
**Model:** `parking_spot.py`

---

#### **Delete Parking Lot**
- `POST /admin/lot/delete/<lot_id>`  
*Deletes the selected parking lot.*  
**Sample:** `/admin/lot/delete/7`

**Controller:** `admin.py`  
**Route:** `@admin_bp.route('/lot/delete/<int:lot_id>', methods=['POST'])`  
**Template:** None (Redirect or JSON)  
**Model:** `parking_lot.py`

---

### 👤 User Services

#### **Main Dashboard**
- `GET /user/main`  
*Shows user dashboard with availability.*

**Controller:** `user.py`  
**Route:** `@user_bp.route('/main')`  
**Template:** `main.html`  
**Model:** `user.py`, `reservation.py`

---

#### **Booking**
- `GET /user/booking`  
*Shows user bookings.*

- `POST /user/booking`  
*Books a parking spot.*  
**Sample Body:**
```json
{
  "lot_id": "2",
  "vehicle_number": "KA018901"
}
```

**Controller:** `user.py`  
**Route:** `@user_bp.route('/booking', methods=['GET', 'POST'])`  
**Template:** `booking.html`  
**Model:** `reservation.py`, `parking_spot.py`

---

#### **Release Spot**
- `POST /user/release/<booking_id>`  
*Releases the booked spot.*  
**Sample:** `/user/release/9`

**Controller:** `user.py`  
**Route:** `@user_bp.route('/release/<int:reservation_id>', methods=['POST'])`  
**Template:** None (JSON or Redirect)  
**Model:** `reservation.py`, `parking_spot.py`

---

## 📚 References

### Flask Framework
- [Flask Documentation](https://flask.palletsprojects.com/en/latest/)
- [Routing](https://flask.palletsprojects.com/en/latest/quickstart/#routing)
- [Request.form](https://flask.palletsprojects.com/en/latest/api/#flask.Request.form)
- [Jinja2 Templates](https://flask.palletsprojects.com/en/latest/templating/)

### SQLAlchemy ORM
- [SQLAlchemy Docs](https://docs.sqlalchemy.org/)
- [ORM Basics](https://docs.sqlalchemy.org/en/20/orm/quickstart.html)
- [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/)

### Jinja2
- [Jinja2 Docs](https://jinja.palletsprojects.com/)
- [Control Structures](https://jinja.palletsprojects.com/en/latest/templates/#list-of-control-structures)

### Werkzeug
- [Werkzeug Request & Response](https://werkzeug.palletsprojects.com/en/latest/wrappers/)

### Chart.js (Admin Dashboard)
- [Chart.js Documentation](https://www.chartjs.org/docs/latest/)

---

## 🛠 Tools for Architecture & ER Diagrams
- [Draw.io (Diagrams.net)](https://app.diagrams.net/)
- [DBDiagram.io](https://dbdiagram.io/)


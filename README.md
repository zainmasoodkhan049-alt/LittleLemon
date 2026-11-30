# Little Lemon Web Application

A full-stack restaurant web application developed with **Django**, **MySQL**, and **JavaScript** as part of the **Meta Back-End Developer Professional Certificate** Capstone project.

---

## 📋 Features

1. **Table Reservation System (`/book/`)**:
   - Dynamic date selection with instant availability check.
   - Real-time display of bookings for the selected date (`Bookings For YYYY-MM-DD`).
   - Interactive reservation form submitting via Fetch API to `/bookings`.
   - **Duplicate Booking Prevention**: Existing reservation slots are disabled (`disabled` attribute) and rendered grey in the dropdown, preventing conflicting bookings.

2. **All Reservations (`/reservations/`)**:
   - Displays all database reservations serialized in JSON format alongside the Little Lemon Chicago restaurant location map.

3. **Menu & Item Details (`/menu/`, `/menu_item/<id>/`)**:
   - Dynamic catalog of seasonal Mediterranean dishes with descriptions, pricing, and imagery.

4. **Home & About Pages (`/`, `/about/`)**:
   - Modern layout with Little Lemon branding, story of Mario and Adrian, and weekly specials.

---

## 🛠️ Tech Stack & Requirements

- **Python 3.10+**
- **Django 4.2+**
- **pipenv** for virtual environment and dependency management
- **MySQL** as the primary relational database
- **HTML5 / CSS3 / JavaScript (Fetch API)** for responsive client-side UI

---

## 🚀 Setup & Installation Instructions

### Step 1: Clone or Extract the Project
Extract the zipped project folder to your local working directory and navigate into it:
```bash
cd littlelemon
```

### Step 2: Set Up Virtual Environment with Pipenv

Install the dependencies using `pipenv`:
```bash
pipenv install
```

Activate the virtual environment:
```bash
pipenv shell
```

*(Alternative using standard `venv` and `pip`):*
```bash
python -m venv env
# Windows:
.\env\Scripts\activate
# macOS/Linux:
source env/bin/activate

pip install -r requirements.txt
```

---

## 🗄️ Database Configuration

The project defaults to SQLite so it can run immediately in local development without a MySQL service. If you want to use MySQL instead, set the environment variable `LITTLELEMON_USE_MYSQL=1` and configure the credentials with `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_HOST`, and `MYSQL_PORT` as needed.

If you are using MySQL locally, ensure your server is running on `127.0.0.1:3306` and create the database:
```sql
CREATE DATABASE IF NOT EXISTS littlelemon;
```

Example MySQL configuration:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'littlelemon',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': '127.0.0.1',
        'PORT': '3306',
        'OPTIONS': {
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        }
    }
}
```

---

## ⚙️ Migrations & Initial Data

1. Run the database migrations:
   ```bash
   python manage.py migrate
   ```

2. (Optional) Load sample seed data for bookings and menu items:
   ```bash
   python manage.py loaddata restaurant/fixtures/bookings.json
   python manage.py loaddata restaurant/fixtures/menu.json
   ```

3. (Optional) Create a superuser for Django Admin:
   ```bash
   python manage.py createsuperuser
   ```

---

## 🌐 Running the Server

Start the Django local development server:
```bash
python manage.py runserver
```

Open your browser and navigate to:
- **Home**: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **About**: [http://127.0.0.1:8000/about/](http://127.0.0.1:8000/about/)
- **Menu**: [http://127.0.0.1:8000/menu/](http://127.0.0.1:8000/menu/)
- **Book a Table**: [http://127.0.0.1:8000/book/](http://127.0.0.1:8000/book/)
- **All Reservations (JSON)**: [http://127.0.0.1:8000/reservations/](http://127.0.0.1:8000/reservations/)
- **Admin**: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## 🧪 Peer-Review Checklist

- [x] Project directory is named **`littlelemon`** and app is named **`restaurant`**.
- [x] Dependencies managed via **`Pipfile`** and **`Pipfile.lock`** with `pipenv`.
- [x] Backend powered by **Django** connected to **MySQL**.
- [x] Dynamic booking form powered by **JavaScript** (`fetch`).
- [x] Duplicate bookings are prevented; booked time slots appear disabled/grey in the dropdown.
- [x] All reservations are accessible as serialized **JSON data** on `/reservations/`.
- [x] Ready to submit in a zipped folder (`littlelemon.zip`).

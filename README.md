# Online Job Portal — Django + MySQL

College project starter with Applicant, Employer and Admin workflows.

## Features
- Applicant and employer registration/login
- Applicant dashboard and job search
- Employer dashboard and job posting/editing/deletion
- Applicants can apply to open jobs once
- Employers can review applications and update status
- Django admin panel

Use fictional data for your college demonstration. This is an educational project, not a production recruitment platform.

## Requirements
- Python 3.10+
- MySQL Server 8+
- VS Code

## 1. Create the MySQL database
In MySQL Workbench, run:

```sql
CREATE DATABASE jobportal_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'jobportal_user'@'localhost' IDENTIFIED BY 'ChangeThisPassword123!';
GRANT ALL PRIVILEGES ON jobportal_db.* TO 'jobportal_user'@'localhost';
FLUSH PRIVILEGES;
```

Update the database username/password in `jobportal_project/settings.py` if yours are different.

## 2. Open the project
Extract the ZIP and open the `online_job_portal` folder in VS Code.

Create and activate a virtual environment:

Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## 3. Create tables and start
```bash
python manage.py makemigrations portal
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`

Admin panel: `http://127.0.0.1:8000/admin/`

## 4. Demo workflow
1. Register one account as Employer.
2. Log out and register another account as Applicant.
3. Log in as Employer and post a job.
4. Log in as Applicant, search for the job and apply.
5. Log back in as Employer and review the application.

## Database settings
The project uses MySQL via `mysqlclient`. On some Windows systems, installing `mysqlclient` may require the MySQL/MariaDB development components. If installation fails, install the MySQL Connector/C development package or use a compatible Python/MySQL setup before retrying.

## Security note
This project is for learning and demonstration. Before any public deployment, configure environment-based secrets, HTTPS, secure cookies, stronger validation, rate limits, privacy controls, backups and a production-grade database. Do not collect real identity documents or sensitive personal information in this college demo.

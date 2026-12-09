# Healthcare Backend API

A RESTful healthcare management backend built with **Django**, **Django REST Framework (DRF)**, **PostgreSQL**, and **JWT Authentication (`djangorestframework-simplejwt`)**. Authenticated users can register, log in, manage patient and doctor records, and assign doctors to patients.

## Tech Stack
- **Backend:** Python 3.13, Django 6.1, Django REST Framework
- **Authentication:** JSON Web Tokens (`djangorestframework-simplejwt`)
- **Database:** PostgreSQL (`psycopg2-binary`)
- **Configuration:** `python-dotenv`

## Project Structure
```text
healthcare-backend/
├── config/          # Project settings, database config, JWT settings, root URLs
├── accounts/        # Custom email-based User model, registration & JWT login APIs
├── healthcare/      # Patient, Doctor, and Patient-Doctor mapping models, views & tests
├── screenshots/     # Thunder Client API verification screenshots
├── .env.example     # Environment variable template
├── manage.py
└── requirements.txt
```

## Local Setup Instructions

1. **Clone the repository and create a virtual environment:**
   ```bash
   git clone [https://github.com/RAKSHITHA9990/healthcare-backend.git](https://github.com/RAKSHITHA9990/healthcare-backend.git)
   cd healthcare-backend
   python -m venv venv
   # Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables:**
   Create a PostgreSQL database named `healthcare_db`, copy `.env.example` to `.env`, and fill in your credentials:
   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   DB_NAME=healthcare_db
   DB_USER=postgres
   DB_PASSWORD=your-postgres-password
   DB_HOST=127.0.0.1
   DB_PORT=5433
   ```

4. **Apply database migrations and run the server:**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

5. **Run the automated test suite:**
   ```bash
   python manage.py test
   ```

## API Endpoints

Include `Authorization: Bearer <access_token>` in the headers for all endpoints under `/api/patients/`, `/api/doctors/`, and `/api/mappings/`.

### 1. Authentication
| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/auth/register/` | Register a new user (`name`, `email`, `password`) | No |
| `POST` | `/api/auth/login/` | Authenticate user and return `access` & `refresh` JWTs | No |

### 2. Patient Management
| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/patients/` | Add a new patient linked to the authenticated user | Yes |
| `GET` | `/api/patients/` | Retrieve all patients created by the authenticated user | Yes |
| `GET` | `/api/patients/<id>/` | Retrieve details of a specific patient | Yes |
| `PUT` | `/api/patients/<id>/` | Update patient details | Yes |
| `DELETE` | `/api/patients/<id>/` | Delete a patient record | Yes |

### 3. Doctor Management
| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/doctors/` | Add a new doctor | Yes |
| `GET` | `/api/doctors/` | Retrieve all doctors | Yes |
| `GET` | `/api/doctors/<id>/` | Retrieve details of a specific doctor | Yes |
| `PUT` | `/api/doctors/<id>/` | Update doctor details | Yes |
| `DELETE` | `/api/doctors/<id>/` | Delete a doctor record | Yes |

### 4. Patient-Doctor Mappings
| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/mappings/` | Assign a doctor to a patient (`patient`, `doctor`, `notes`) | Yes |
| `GET` | `/api/mappings/` | Retrieve all patient-doctor mappings | Yes |
| `GET` | `/api/mappings/<patient_id>/` | Retrieve all doctors assigned to a specific patient | Yes |
| `DELETE` | `/api/mappings/<id>/` | Remove a doctor from a patient by mapping ID | Yes |

---

## API Testing Verification (Thunder Client)

### 1. User Registration (`POST /api/auth/register/`)
![User Registration](screenshots/01_register.jpeg)

### 2. JWT Login (`POST /api/auth/login/`)
![JWT Login](screenshots/02_jwt_login.png)

### 3. Create Patient (`POST /api/patients/`)
![Create Patient](screenshots/03_create_patient.png)

### 4. Create Doctor (`POST /api/doctors/`)
![Create Doctor](screenshots/04_doctor.png)

### 5. Assign Doctor to Patient (`POST /api/mappings/`)
![Assign Doctor to Patient](screenshots/05_patient_doctor_mapping.png)

### 6. Get Assigned Doctors for a Patient (`GET /api/mappings/1/`)
![Get Patient Mappings](screenshots/06_patient_doctor_mapping.png)

### 7. PostgreSQL Database Records (pgAdmin 4)
![PostgreSQL Database](screenshots/07_postgres_db.jpeg)

### 7. PostgreSQL Database Records (pgAdmin 4)
![PostgreSQL Database](screenshots/07_postgres_db.jpeg)

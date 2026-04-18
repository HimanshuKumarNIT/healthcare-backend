# Healthcare Backend API

This project is a Healthcare Backend System built using Django and Django REST Framework.

## Features

- JWT Authentication
- Patient Management
- Doctor Management
- Patient-Doctor Mapping
- RESTful APIs
- Secure authentication
- Django ORM database management

## Technologies Used

- Python
- Django
- Django REST Framework
- JWT Authentication
- PostgreSQL / SQLite
- Thunder Client / Postman

## Installation

Clone the repository:

git clone https://github.com/HimanshuKumarNIT/healthcare-backend.git

Install dependencies:

pip install -r requirements.txt

Run migrations:

python manage.py migrate

Start server:

python manage.py runserver

## API Endpoints

Authentication:

POST /api/auth/register/
POST /api/auth/login/

Patients:

POST /api/patients/
GET /api/patients/

Doctors:

POST /api/doctors/
GET /api/doctors/

Mappings:

POST /api/mappings/
GET /api/mappings/
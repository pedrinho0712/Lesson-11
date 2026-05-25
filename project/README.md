# Django Testing Project

This project is a Django student dashboard application with automated tests.

The application includes Python unit tests, Django model tests, and Django client/view tests. The tests verify that the application works correctly, that database relationships function properly, and that HTTP responses return the expected content and status codes.

The project also includes a GitHub Actions workflow that automatically runs the test suite every time code is pushed to the repository.

Features tested:
- Python helper functions
- Django models
- ForeignKey relationships
- API responses
- HTTP status codes
- Redirects
- Page content

## Running the Project

1. Install Django:

python -m pip install django

2. Run migrations:

python manage.py migrate

3. Start the server:

python manage.py runserver

4. Run tests:

python manage.py test
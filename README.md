Task Management REST API

Overview

This project is a simple Task Management REST API built with Python and FastAPI. It provides endpoints to manage tasks, including creating new tasks, viewing existing tasks, updating task details, deleting tasks, and filtering tasks based on their status and priority.

The application uses an in-memory Python list to store task data.

Technologies Used

Python

FastAPI

Pydantic

Uvicorn

Project Setup

1. Clone the repository

git clone https://github.com/vishakha-shrivastava/task-management-api.git

2. Move into the project directory

cd task_management_api

3. Create a virtual environment

python -m venv .venv

4. Activate the environment (Windows)

.venv\Scripts\activate

5. Install the required packages

pip install -r requirements.txt

Running the Application

Start the development server using:

uvicorn main:app --reload

Once the server is running, the API will be available at:

http://127.0.0.1:8000

API Documentation and Testing

FastAPI provides interactive API documentation through Swagger UI.

Open the following URL in your browser:

http://127.0.0.1:8000/docs

All available endpoints can be tested directly through the Swagger interface.

Data Storage and Limitations

Task data is maintained in a Python list during application runtime. No external database is used.

Since the data is stored in memory, all tasks are cleared when the server restarts. Database integration and authentication are outside the scope of this assignment.

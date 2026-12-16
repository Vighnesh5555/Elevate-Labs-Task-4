
# Task 4: Build a REST API with Flask

## Project Overview
This project is part of the Elevate Labs Python Developer Internship.

## Objective
Create a REST API using Flask to manage user data.

## Technologies Used
- Python
- Flask
- Postman

## Features
- GET: Retrieve all users.
- POST: Add a new user.
- PUT: Update an existing user.
- DELETE: Delete a user.

## Implementation
User details are stored in an in-memory Python list.

The API accepts and returns JSON data.

## API Endpoint
Base URL: `http://127.0.0.1:5000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/users` | Retrieve all users |
| POST | `/users` | Add a new user |
| PUT | `/users/<user_id>` | Update a user |
| DELETE | `/users/<user_id>` | Delete a user |

## How to Run

1. Install Flask:
   `pip install flask`
2. Run the application:
   `python app.py`
3. Test the endpoints using Postman.

## Testing
All four HTTP methods were tested successfully using Postman.

## Conclusion
This project helped me understand REST APIs, Flask routes, HTTP methods, JSON data, and API testing.


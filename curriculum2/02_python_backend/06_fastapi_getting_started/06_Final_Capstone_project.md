### Objective
This is your chance to build a real-world, production-ready backend project. You’ll apply everything you’ve learned to develop a complete backend application with authentication, database, file upload, and deployment.

You are expected to build a fully functional backend API that could power a real application.

***Core Requirements***

Your project should include the following features:

- Full CRUD (Create, Read, Update, Delete) operations on at least one resource (e.g., blog posts, notes, products)

- User Authentication using JWT or OAuth2 (e.g., registration, login, secure routes)

- Database integration using SQLite (for development) and optionally PostgreSQL (for deployment)

- File upload functionality (e.g., upload profile images or documents)

- Deployment to Render, Railway, or Docker

You must also:

- Include at least 3 test cases for any of your endpoints (e.g., using pytest, unittest, or similar)

- Write a README.md file with setup instructions and API documentation

#### Recommended Project Structure
Here's an example folder structure you should follow:

```
capstone_project/
├── app/
│   ├── main.py
│   ├── models/
│   │   └── user.py
│   ├── routes/
│   │   ├── auth.py
│   │   └── items.py
│   ├── schemas/
│   │   ├── user.py
│   │   └── item.py
│   ├── services/
│   │   └── auth_service.py
│   ├── database.py
│   └── config.py
├── tests/
│   └── test_items.py
├── .env.template
├── requirements.txt or pyproject.toml
├── Dockerfile (optional)
├── README.md
```
This structure keeps your code organized and scalable.

#### Submission Guidelines
1. **GitHub Repository**

   Your repository should include:
- Complete source code

- requirements.txt or pyproject.toml

2. **Screenshot Submission:**
- If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.
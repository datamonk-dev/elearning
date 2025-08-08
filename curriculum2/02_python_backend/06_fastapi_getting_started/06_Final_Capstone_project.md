### Your FastAPI Project 

You're about to build a real-world backend API using FastAPI — with authentication, file uploads, database models, and cloud deployment.

To keep things organized, here's how your project should be structured.

### Project Structure

```
skillshare-api/
│
├── app/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   ├── auth.py
│   ├── crud.py
│   ├── routes/
│   │   ├── auth_routes.py
│   │   └── skill_routes.py
│   └── utils/
│       └── jwt_handler.py
│
├── uploads/
├── requirements.txt
├── .env
└── README.md
```

Let's break it down section-by-section

#### app/main.py – Your App Entry Point

This is where FastAPI starts running.

You'll initialize the FastAPI app here.

Include routers for your different routes (auth, skills, etc.).

Think of it like the "central switchboard" for all your endpoints.

Endpoints connected here:
- `/auth/...`
- `/skills/...`

#### app/models.py – Database Models

This file defines the structure of your database tables.

You'll include:
- A User model (with fields like username, email, password)
- A Skill model (with fields like name, level, user_id)
- Optional: add timestamp fields like created_at, updated_at

This connects your Python app to the database structure.

#### app/schemas.py – Pydantic Models

This file holds your data validation and response schemas.

You'll define:
- UserCreate, UserLogin, UserOut
- SkillCreate, SkillOut

This is what shapes your request and response bodies — ensuring clean, validated data.

#### app/database.py – DB Connection & Session

Handles:
- Creating a database engine (e.g. SQLite for local, PostgreSQL for deployment)
- Creating and closing DB sessions
- Creating tables using SQLAlchemy

This lets your app talk to the database.

#### app/auth.py – User Registration & Login Logic

This file is where you write the core authentication logic.

You'll handle:
- Password hashing
- JWT token creation
- Token decoding
- Verifying current user from token

#### app/crud.py – Business Logic

CRUD = Create, Read, Update, Delete

You'll place functions that interact with the database here.

For example:
- `create_user()`
- `create_skill()`
- `get_skills_by_user()`
- `delete_skill()`

Keeps your logic reusable and clean — no DB queries in your routes directly.

#### app/routes/ – API Endpoints

This folder holds your actual route definitions.

#### auth_routes.py

Handles endpoints like:
- `POST /auth/register` – Create a new user
- `POST /auth/login` – Login and get JWT
- Optional: `GET /auth/me` – Get current user details from token

#### skill_routes.py

Handles endpoints like:
- `POST /skills/` – Create a skill (for logged-in user)
- `GET /skills/` – List user's skills
- `PUT /skills/{id}` – Update a skill
- `DELETE /skills/{id}` – Delete a skill
- Optional: `POST /skills/upload/` – Upload file for skill (e.g. badge/certificate)

Each route will use Pydantic schemas for data and CRUD logic under the hood.

#### app/utils/jwt_handler.py – JWT Helper Functions

All your helper functions related to JWT live here.

Includes:
- Create token
- Decode token
- Get user info from token

This file keeps auth logic separate and reusable across your app.

#### uploads/ – File Uploads Folder

This is where you'll store uploaded images or certificates locally.

Students can later integrate cloud storage like Cloudinary or AWS S3.

Make sure this folder is writable and included in .gitignore if storing user files.

#### requirements.txt – Dependency List

This file lists all Python packages you're using.

For example:
- fastapi
- uvicorn
- sqlalchemy
- python-jose / pyjwt
- passlib
- python-multipart

Your deployment platform reads this to install everything automatically.

### .env – Secret Configs

Used to store environment variables like:
- DATABASE_URL
- SECRET_KEY
- Any cloud storage keys

Keeps sensitive info out of your codebase. Don't forget to add this to .gitignore.

### README.md – Your Project Manual

This file explains your project to the world

Include:
- Project description
- Tech stack
- Setup instructions
- API endpoints summary
- Deployment URL (Render/Railway)
- Example usage or screenshots

### What You Must Build (Minimum Features)

#### User Registration & Login
- Store hashed passwords
- Return JWT on login

#### Authenticated Skill Management
- User can create, read, update, delete their own skills

#### File Upload
- Allow users to upload a certificate or skill badge

#### Database Integration
- Use SQLite locally, PostgreSQL for deployment

#### Live Deployment
- Use Render or Railway for deploying your app
- Set environment variables correctly



### Submission Guidelines
1. **GitHub Repository**

   Your repository should include:
   - Complete source code

   - Please capture and submit a screenshot that displays all the routes you’ve built, along with their corresponding input/output.

2. **Screenshot Submission:**
   - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.
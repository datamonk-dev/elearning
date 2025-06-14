# Security in FastAPI

Welcome to one of the most essential and practical parts of building real-world APIs — **security**. Whether you’re building a small app or a large-scale system, security helps ensure that only the right users can access the right data.

In this module, we’ll walk through what security really means in web development, explore common security standards like OAuth2 and JWT, and implement user authentication step-by-step using FastAPI.


##  What Is Security in Web APIs?

Security in APIs revolves around protecting data and ensuring that:

- Users are **who they say they are** (authentication).
- They’re **allowed to do** what they’re trying to do (authorization).

Think of it like a secure office:

- Authentication is the ID badge you show to get inside.
- Authorization determines which rooms your badge gives you access to.

### Why Do You Need API Security?

Without proper security:

- Anyone can access or manipulate sensitive data.
- APIs are vulnerable to misuse or attacks (e.g., impersonation).
- Your users' trust and your system's integrity are at risk.

That’s where standards like **OAuth2** and **JWT** come in.

<br>

##  Understanding [OAuth2 (The Big Picture)](https://fastapi.tiangolo.com/tutorial/security/simple-oauth2/)

**OAuth2** is a widely-used specification that defines how systems can securely delegate access. You’ve probably used it when logging in via "Sign in with Google" or "Continue with GitHub".

But OAuth2 isn’t just for third-party logins — it also defines a **password flow** used to authenticate users directly within your own system.

**OAuth2 Flows**:

- **Password flow**: For direct login using a username/password.
- **Authorization code flow**: For login via third parties.
- **Client credentials**: For server-to-server communication.

> For our use case, we’ll implement the **password flow**, then secure it further using JWT tokens.

<br>

##  Password Flow: Step-by-Step in FastAPI

Let’s build a simple login system using OAuth2’s password flow. We'll start by accepting a username and password, verifying the password securely, and returning a token.

### 1. Install PassLib for password hashing

We use PassLib to hash passwords before storing them (so that even if someone steals your database, they can't read passwords).

```bash
pip install passlib[bcrypt]
```

### 2.  Hash and verify passwords

Here we define utility functions to hash passwords when saving a user, and verify them when they log in.

```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)
```

### 3.  Simulate a user database

Let’s create a fake user database with a single user and a hashed password.

```python
fake_users_db = {
    "alice": {
        "username": "alice",
        "full_name": "Alice Wonderland",
        "hashed_password": hash_password("secret123")
    }
}
```

### 5.  Setup OAuth2PasswordBearer and login route

Now we define a `/token` route to handle user login. FastAPI provides a helpful class `OAuth2PasswordRequestForm` that extracts the form fields for us.

```python
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")

@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = fake_users_db.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    return {"access_token": user["username"], "token_type": "bearer"}
```

### 6. Protect a route

Now let’s secure a route. Anyone calling `/me` must include the token returned by `/token`.

```python
@app.get("/me")
def get_me(token: str = Depends(oauth2_scheme)):
    user = fake_users_db.get(token)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")
    return user
```

 You now have a working login system using username and password!


##  [JWT Tokens: Stronger, Safer Tokens](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/)

Right now, our token is just the username — not very secure or flexible. So let’s upgrade it by using JWTs (JSON Web Tokens).

JWTs allow us to securely sign and encode user information. This way, the token itself contains all the data we need to identify the user — and it can’t be easily forged.

### 1. Install JWT library

We'll use `python-jose` to generate and verify JWTs.

```bash
pip install python-jose[cryptography]
```

### 2.  Create and verify JWTs Create and verify JWTs

Here’s how to generate JWTs with an expiration time.

```python
from jose import jwt, JWTError
from datetime import datetime, timedelta

SECRET_KEY = "supersecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
```

### 3.  Return a JWT in the login route

Let’s update our `/token` route to return a real JWT instead of just the username.

```python
@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = fake_users_db.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    token = create_access_token({"sub": user["username"]})
    return {"access_token": token, "token_type": "bearer"}
```

### 4.  Decode JWT to get the user

We now write a function to decode and validate the JWT on every protected request.

```python
from pydantic import BaseModel

class User(BaseModel):
    username: str
    full_name: str

def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None or username not in fake_users_db:
            raise HTTPException(status_code=401, detail="Invalid token")
        return User(**fake_users_db[username])
    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate token")
```

### 5. Final protected route

Finally, we apply our new authentication method to a route. This route is now protected with JWT-based auth.

```python
@app.get("/me")
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user
```

 And that’s it! You now have secure JWT-based authentication.

<br>

## Try This Out!

Here are a few beginner-friendly exercises:

1. Use Postman or curl to send credentials to `/token`.
2. Copy the JWT from the response and decode it at [jwt.io](https://jwt.io).
3. Try accessing `/me` with an invalid or expired token.
4. Add a new protected route `/profile`.
5. Add expiry of 60 seconds to test auto-expiring tokens.

<br>

## Great Job!

You now understand how to:

- Secure your API with OAuth2 password flow
- Hash and verify passwords securely
- Use JWTs for robust, secure authentication

Security might feel scary at first — but look at what you’ve just built! Keep going, keep experimenting, and you’ll be building secure APIs like a pro in no time.


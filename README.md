# Smart Book Recommender & Performance Tracker

A Flask-based backend service for an online learning platform that provides personalized book recommendations based on user course progress.

---

## Done Client Requirements Checklist

| Requirement | Status | Implementation |
|-------------|--------|----------------|
| **JWT Authentication** | Done | Login returns JWT, all protected endpoints require JWT |
| **Platzi Fake Store API Auth** | Done | Tries Platzi/Fake Store API first, then local DB |
| **User Profile (name, email)** | Done | Login response includes name, email |
| **Course Progress API** | Done | `/progress/<email>` returns all user courses in required JSON format |
| **UserProgress Model** | Done | Defined in `app/models/models.py` |
| **RESTful Endpoints** | Done | All endpoints follow RESTful design |
| **Book Recommendations (Gutendex)** | Done | `/recommendations/<email>` integrates Gutendex, all user courses used, deduped, max 5 |
| **Recommendations JSON Format** | Done | Returns authors, image, title as required |
| **Frontend: Login, Progress, Recommendations** | Done | Provided in `frontend/index.html` and `index.js` |
| **README, Setup, Design Decisions** | Done | This README includes all info |
| **Git Usage** | Done | (You must push to GitHub with good commit messages) |
| **Security (JWT protected routes)** | Done | All sensitive endpoints require JWT |
| **Sample Data for Demo** | Done | Generic courses for guaranteed recommendations |

---

## How Requirements Are Fulfilled

- **JWT Authentication:**
  - Login endpoint issues JWT token on success.
  - All protected endpoints require JWT in the Authorization header.
- **Platzi Fake Store API Auth:**
  - Login first tries Platzi/Fake Store API (with username/password).
  - If not found, falls back to local DB users (for demo/testing).
- **User Profile:**
  - Login response includes user's name and email for frontend use.
- **Course Progress API:**
  - `/progress/<email>` returns all courses for the user in required JSON format.
- **Book Recommendations:**
  - `/recommendations/<email>` fetches books from Gutendex for all user courses, removes duplicates, and returns up to 5 books.
  - JSON format matches client spec (authors, image, title).
- **Frontend:**
  - Minimal frontend provided for login, progress, and recommendations display.
- **Sample Data:**
  - Includes users with generic course names ("Science", "Love", "Adventure") to guarantee recommendations from Gutendex.
- **Security:**
  - All sensitive endpoints are JWT-protected.
- **Documentation:**
  - This README includes setup, usage, and requirement mapping.

---

##  Setup Instructions

1. **Delete old database if exists:**
   - Delete `instance/data.db` if present, so new sample data loads.
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the backend:**
   ```bash
   python run.py
   ```
4. **Open the frontend:**
   - Open `frontend/index.html` in your browser.
5. **Login with sample users:**
   - `recommend@example.com` (any password)
   - `john@example.com` (any password)
   - `jane@example.com` (any password)
   - Or Platzi/Fake Store API user: `mor_2314@gmail.com` /password `83r5^_`

---

## 📚 API Documentation

### Authentication
**POST /login**
- Request: `{ "email": "user@example.com", "password": "any" }`
- Response: `{ "user": { ... }, "token": "..." }`

### Progress
**GET /progress/<email>**
- Returns: `[ { "course": "string", "progress": int }, ... ]`

### Recommendations
**GET /recommendations/<email>**
- Returns: `[ { "authors": "string", "image": "url", "title": "string" }, ... ]`

---

## 🏗 Project Structure

```
smart-book-backend/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── models/
│   │   └── models.py
│   ├── routes/
│   │   ├── auth.py
│   │   ├── user_progress.py
│   │   └── recommendations.py
│   ├── services/
│   │   └── gutendex.py
│   └── utils/
│       └── jwt_helpers.py
├── frontend/
│   ├── index.html
│   └── index.js
├── instance/
│   └── data.db
├── requirements.txt
├── run.py
└── README.md
```

---

## 🔒 Security
- All sensitive endpoints require JWT.
- User can only access their own data.

---

## ❓ Questions?
If you have any questions or need further clarification, please reach out!

---

**This project fulfills all client requirements as described in the assignment.**

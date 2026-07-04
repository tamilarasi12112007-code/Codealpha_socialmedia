# ConnectHub — Mini Social Media Platform

A mini social media web application built with **Django** (backend) and **HTML/CSS/JavaScript** (frontend), created as a Full Stack Development internship task.

## Features

- 👤 User profiles with bio and avatar
- 📝 Create posts (text + optional image URL)
- 💬 Comments on posts
- ❤️ Like/unlike posts (instant, no page reload — via AJAX)
- ➕ Follow/unfollow other users (instant, via AJAX)
- 🏠 Personalized feed showing your own posts + posts from people you follow
- 🔎 Discover page to find and follow other users
- 🗄️ SQLite database storing users, posts, comments, likes, and followers

## Tech Stack

- **Backend:** Django (Python)
- **Frontend:** HTML, CSS, JavaScript (Django templates + Fetch API for AJAX)
- **Database:** SQLite (default, no extra setup needed)

## Project Structure

```
social_media/
├── social_media/        # Project settings, URLs
├── social/               # Main app
│   ├── models.py         # Profile, Post, Comment, Like, Follow
│   ├── views.py          # Business logic + AJAX endpoints
│   ├── urls.py
│   ├── forms.py
│   ├── signals.py        # Auto-creates a Profile when a User registers
│   ├── admin.py
│   ├── templates/social/ # HTML templates
│   └── static/social/    # CSS & JS
├── manage.py
└── requirements.txt
```

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd social_media
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations** (creates the SQLite database)
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create an admin (superuser) account**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Open the app**
   - App: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

8. **Try it out**
   - Register a couple of test accounts (open one in a private/incognito window).
   - Visit **Discover** to follow another account.
   - Create posts, like them, and leave comments.

## How It Works

- When a user registers, a `Profile` is automatically created via a Django **signal**.
- The **feed** shows posts from the logged-in user and everyone they follow.
- **Like** and **Follow** buttons use JavaScript's `fetch()` to call Django views that return JSON, so the count updates instantly without reloading the page.
- **Comments** are submitted as a normal form post and re-render the page with the new comment.

## Notes

- `db.sqlite3` and `__pycache__/` are excluded from Git via `.gitignore` — each developer generates their own local database via migrations.
- Before deploying to production, change `SECRET_KEY` and set `DEBUG = False` in `settings.py`.

## Author

Built as part of a Full Stack Development internship task.

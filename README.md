# Compliance2Compliance BD (C2C) — Website

A Django website for C2C generated from the content you provided, covering:
Home, About, Services (5 sub-pages), Training, Natural Fiber, and Contact
(with a working form that saves messages to the database).

## Run it locally in VS Code

1. Open this folder in VS Code.
2. Create and activate a virtual environment:
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
   - Mac/Linux: `python3 -m venv venv` then `source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Apply database migrations: `python manage.py migrate`
5. Run the server: `python manage.py runserver`
6. Open http://127.0.0.1:8000/ in your browser.

## Where things live

- `core/views.py` — every page's content (service lists, benefits, etc.)
  lives here as plain Python data. Edit this file to change wording.
- `core/models.py` — the `ContactMessage` model (stores form submissions).
- `templates/` — HTML files. `base.html` is the shared layout (navbar/footer);
  every other template extends it.
- `static/css/style.css` — all custom styling (colors, fonts, layout).
- `static/images/` — put your real fiber photos here (jute.jpg, pineapple.jpg,
  banana.jpg) and swap them into `templates/fiber.html`.

## View submitted contact messages

Create an admin account, then log in at /admin/:
```
python manage.py createsuperuser
```

## Before going live

- In `c2c_project/settings.py`: set `DEBUG = False`, add your domain to
  `ALLOWED_HOSTS`, and generate a new `SECRET_KEY`.
- Switch `EMAIL_BACKEND` to a real SMTP provider so contact form emails
  actually get delivered.
- Switch `DATABASES` to PostgreSQL for production (SQLite is fine for
  development).

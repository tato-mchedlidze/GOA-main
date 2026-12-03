PROJECT2 - COMBINED DJANGO SOCIAL MEDIA PROJECT

This package combines the corrected application code with the media uploads from your latest Project2.zip.
It intentionally does NOT include db.sqlite3 or .env:
- Keep your own database backup. The uploaded database did not match the model/migration state needed for avatar, age, phone, and chat.
- Create your own .env only if you want to use Gmail SMTP. Do not share email credentials.

SETUP (PowerShell, from the social folder containing manage.py):
1. python -m venv venv
2. .\venv\Scripts\Activate.ps1
3. python -m pip install -r requirements.txt
4. python manage.py makemigrations accounts chat
5. python manage.py migrate
6. python manage.py check
7. python manage.py runserver

Without EMAIL_HOST_USER and EMAIL_HOST_PASSWORD, verification emails are printed in the terminal (console email backend).
With both values set in a .env file beside manage.py, Gmail SMTP is used.

The chat refreshes every 5 seconds; it is not WebSocket real-time chat.
This is a development project, not production-hardened.

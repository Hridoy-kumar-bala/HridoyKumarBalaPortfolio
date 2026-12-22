# Hridoy Kumar Bala — Django Portfolio

A responsive personal portfolio website built with Django.

## Features

- Portfolio sections for About, Skills, Projects, Research, Education, Certifications, Activities, and Contact.
- Contact form messages are stored in the SQLite database.
- Contact messages can be searched, filtered, reviewed, marked New/Read/Replied, and deleted in Django Admin.
- Optional Gmail email notification when a visitor submits the contact form.

## 1. Run locally (Windows CMD)

Open CMD in the project folder, then run:

```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## 2. Create an admin account

In the same activated CMD window:

```cmd
python manage.py createsuperuser
```

Follow the prompts, then open http://127.0.0.1:8000/admin/ and sign in. Contact submissions appear under **Contact messages**.

## 3. Enable Gmail notifications (optional)

The contact form saves messages even when Gmail is not configured. To receive an email alert at `hridoykumarbala@gmail.com`, configure Gmail SMTP credentials as environment variables in your own Windows CMD session before starting the server.

1. Turn on 2-Step Verification for the Gmail account that will send notifications.
2. Create a Google App Password for that sending account. Do not use your normal Gmail password.
3. In CMD, replace the example sender address and app password with your own values:

```cmd
set EMAIL_HOST_USER=your-sending-gmail@gmail.com
set EMAIL_HOST_PASSWORD=your-16-character-app-password
set DEFAULT_FROM_EMAIL=your-sending-gmail@gmail.com
set CONTACT_EMAIL=hridoykumarbala@gmail.com
python manage.py runserver
```

These `set` values apply only to the current CMD window. Do not share your App Password or commit it to GitHub. If the sending Gmail account is the same as the notification address, use `hridoykumarbala@gmail.com` for `EMAIL_HOST_USER` too.

If Gmail is not configured, the website still stores every valid message in the database and shows a confirmation that email notification is not configured.

## 4. Add your profile photo

Place your portrait image at:

`static/images/profile.jpg`

The site displays a placeholder until you add that file.

## 5. Before deployment

- Set `DEBUG = False`.
- Set a strong, private `SECRET_KEY` using an environment variable.
- Configure `ALLOWED_HOSTS` for your domain.
- Use HTTPS and a production-ready database/hosting setup.
- Configure email environment variables on the hosting provider's private environment settings.
- Replace the sample GitHub, LinkedIn, and Google Scholar links in `portfolio/templates/portfolio/home.html` with your real profile URLs.

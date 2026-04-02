# 🔐 Django Authentication System

A complete authentication system built with Django, implementing core user management features such as registration, login, logout, and password reset via email.

---

## 🚀 Features

* User Registration using Django's built-in User model
* Secure Login & Logout system
* Password Reset via Email (SMTP integration)
* Form validation using Django forms
* Session-based authentication
* Clean and simple UI templates

---

## 🛠️ Tech Stack

* Backend: Python, Django
* Database: SQLite (default)
* Authentication: Django Built-in Auth System
* Email Service: SMTP (Gmail / Console backend)
* Frontend: HTML, CSS

---

## 📂 Project Structure

```
project/
│
├── accounts/
│   ├── templates/accounts/
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│
├── static/
├── templates/
├── manage.py
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Create virtual environment

```
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Apply migrations

```
python manage.py migrate
```

### 5. Run the server

```
python manage.py runserver
```

---

## 📧 Email Configuration (Password Reset)

For development (console backend):

```
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

For production (SMTP):

```
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your_email@gmail.com'
EMAIL_HOST_PASSWORD = 'your_app_password'
```

---

## 🔐 Authentication Flow

1. User registers an account
2. User logs in using credentials
3. Session is created
4. User can logout anytime
5. If password is forgotten:

   * User enters email
   * Reset link is sent
   * User sets new password

---

## 📌 Key Concepts Learned

* Django User Model
* Authentication system (login, logout, sessions)
* Form handling & validation
* Password hashing & security
* Email integration using SMTP
* Template rendering

---

## 🧪 Future Improvements

* Custom User Model
* Email Verification System
* JWT Authentication (for APIs)
* UI improvements (Bootstrap/Tailwind)
* Deployment (Render / AWS)

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

---

# 🏋️ Gym Management System

A Django web application for managing gym memberships, packages, bookings, and payments — with QR code support for net banking.

---

## 📋 Features

- **Package Browsing** — View all gym packages on the homepage (Weight Loss, Muscle Gain, Calisthenics, etc.)
- **User Registration & Login** — Custom auth with session management
- **Package Booking** — Book any package with payment details
- **Payment Options** — Cash or Net Banking (QR code generated on the fly)
- **Booking History** — Full history with payment status per booking
- **Profile Dashboard** — View current bookings, payment info, admin approval status
- **Change Password** — Secure in-app password change
- **Admin Panel** — Manage Categories, Packages, Bookings, and Payments

---

## 🛠️ Tech Stack

| Layer     | Technology                       |
|-----------|----------------------------------|
| Backend   | Django 4.2, Python 3.x           |
| Database  | SQLite (development)             |
| Frontend  | Bootstrap 5.3 (CDN)              |
| Images    | Pillow                           |
| QR Codes  | qrcode library                   |

---

## 🚀 Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/gym-management.git
cd gym-management
```

### 2. Create a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Migrations

```bash
python manage.py migrate
```

### 5. Create a Superuser

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Visit: [http://127.0.0.1:8000](http://127.0.0.1:8000)  
Admin: [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin)

---

## 📁 Project Structure

```
gym-management/
├── gym_project/            # Django project config
│   ├── settings.py         # Settings (env-variable ready)
│   ├── urls.py             # Root URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── gymapp/                 # Main application
│   ├── models.py           # Category, Package, Booking, Payment
│   ├── views.py            # All view logic
│   ├── urls.py             # App URL patterns
│   ├── admin.py            # Admin registrations
│   ├── static/
│   │   └── css/style.css   # Custom styles
│   └── templates/
│       ├── base.html
│       ├── home.html
│       ├── login.html
│       ├── register.html
│       ├── profile.html
│       ├── book_package.html
│       ├── booking_history.html
│       ├── package_detail.html
│       ├── net_qr_payment.html
│       ├── change_password.html
│       ├── about.html
│       └── contact.html
├── media/                  # User-uploaded images (git-ignored)
│   └── packages/           # Package photos
├── .env.example            # Environment variable template
├── requirements.txt
└── manage.py
```

---

## 🗄️ Data Models

### Category
Organises packages into groups (e.g. Weight Loss, Muscle Gain).

### Package
A gym membership option with title, type, duration, price, description, and optional photo.

### Booking
Links a User to a Package with a timestamp and admin approval flag.

### Payment
Tracks payment for a booking: type (Cash/Net Banking), status (Full/Partial), amount paid, and `is_paid` flag.

---

## 🔑 Key URLs

| URL | Description |
|-----|-------------|
| `/` | Homepage — all packages |
| `/register/` | User registration |
| `/login/` | User login |
| `/profile/` | User profile & bookings |
| `/book/<id>/` | Book a package |
| `/booking-history/` | Full booking history |
| `/change-password/` | Change password |
| `/admin/` | Django admin panel |

---

## 💳 Payment Flow

1. User selects a package → clicks **Book Now**
2. Fills in amount, payment method (Cash / Net Banking), and status (Full / Partial)
3. **Cash** → booking saved → redirected to profile
4. **Net Banking** → QR code generated showing UPI payment data → user confirms manually

---

## ⚙️ Environment Variables

| Variable | Default | Description |
|---|---|---|
| `DJANGO_SECRET_KEY` | Insecure dev key | Django secret key |
| `DJANGO_DEBUG` | `True` | Debug mode |
| `DJANGO_ALLOWED_HOSTS` | `127.0.0.1,localhost` | Comma-separated allowed hosts |

Copy `.env.example` to `.env` and update values before running.

---

## 📝 License

This project is for educational and portfolio purposes.

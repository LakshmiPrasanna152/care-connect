# 🏥 MedSync AI — Healthcare Management System

> An AI-powered healthcare web application built with Python Flask, SQLite, and Vanilla JavaScript. Patients can consult an AI chatbot for symptoms, get doctor recommendations, and book appointments — all in one platform.

---

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [Default Login Credentials](#default-login-credentials)
- [API Endpoints](#api-endpoints)
- [Database Schema](#database-schema)


---

✨ Features

- AI Chatbot — Patients describe symptoms and receive AI-powered health guidance (via OpenRouter API with local fallback)
- Doctor Recommendations — AI automatically maps symptoms to specializations and suggests relevant doctors
- Appointment Booking — Patients browse doctor availability and book time slots
- OTP Verification — Appointments are confirmed via a 6-digit OTP at the time of consultation
- Role-based Access — Separate dashboards for Patients, Doctors, and Admins
- Notifications — In-app alerts for booking confirmations, cancellations, and rescheduling
- Admin Panel — Full control over doctors, patients, and platform statistics
- Offline AI Fallback — App works without an API key using a built-in rule-based response engine

---

## 🛠 Tech Stack

| Layer | Technology |
| Backend | Python 3.x · Flask · Blueprint architecture |
| Database | SQLite (via Python's built-in `sqlite3`) |
| Frontend | HTML5 · CSS3 · Vanilla JavaScript |
| AI Integration | OpenRouter API (Mistral-7B / Llama-3-8B) |
| Auth | Flask Sessions · Werkzeug password hashing |
| OTP | Random 6-digit code with expiry timestamp |

---

## 📁 Project Structure

```
healthcare/
├── app.py                          # Flask app factory — entry point
├── requirements.txt                # Python dependencies
├── seed_data.py                    # Seed 12 doctors + 46 disease mappings
├── .env                            # Environment variables (not committed)
│
├── backend/
│   ├── config.py                   # Dev/Prod config from .env
│   ├── schema.sql                  # All 9 database table definitions
│   │
│   ├── utils/
│   │   ├── database.py             # get_db · query_db · execute_db · init_db
│   │   └── helpers.py              # Role decorators · JSON response helpers
│   │
│   ├── blueprints/
│   │   ├── auth.py                 # /api/auth/* — login, register, session
│   │   ├── doctors.py              # /api/doctors/* — search, profile
│   │   ├── appointments.py         # /api/appointments/* — slots, booking, OTP
│   │   ├── chatbot.py              # /api/chatbot/* — AI messages, history
│   │   └── admin.py                # /api/admin/* — dashboard, manage users
│   │
│   └── services/
│       ├── auth_service.py         # Register, login, password hashing
│       ├── doctor_service.py       # Search by name, specialization, disease
│       ├── appointment_service.py  # Slot CRUD, booking, cancel, reschedule
│       ├── chatbot_service.py      # OpenRouter API calls, session management
│       ├── local_ai_fallback.py    # Offline rule-based AI responses
│       ├── otp_service.py          # Generate, store, verify OTP
│       ├── notification_service.py # Create, fetch, mark-read notifications
│       └── admin_service.py        # Stats, doctor/patient management
│
├── frontend/
│   ├── pages/
│   │   ├── index.html              # Landing page
│   │   ├── login.html              # Patient login
│   │   ├── register.html           # Patient registration
│   │   ├── patient_dashboard.html  # Patient home
│   │   ├── patient_appointments.html
│   │   ├── chatbot.html            # AI chat interface
│   │   ├── browse_doctors.html     # Doctor search
│   │   ├── doctor_login.html
│   │   ├── doctor_register.html
│   │   ├── doctor_dashboard.html
│   │   ├── admin_login.html
│   │   └── admin_dashboard.html
│   ├── css/
│   │   └── style.css               # Global stylesheet
│   └── js/
│       └── app.js                  # Shared JS utilities
│
└── debug/                          # Developer utility scripts
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip

### 1. Clone the repository

```bash
git clone https://github.com/your-username/medsync-ai.git
cd medsync-ai
```
 2. Install dependencies

```bash
pip install -r requirements.txt
```
 3. Set up environment variables

Create a `.env` file in the root directory (see [Environment Variables](#environment-variables) below).

4. Run the application

```bash
python app.py
```

The app will automatically:
- Create the SQLite database (`medsync.db`) from `schema.sql`
- Create a default admin account (`admin / admin123`)
-  5. Seed sample data (optional but recommended)

```bash
python seed_data.py
```

This populates the database with:
- 12 doctors across specializations (Cardiology, Neurology, Dermatology, etc.)
- 46 disease-to-specialization mappings for the AI chatbot
- 1 test patient account

 6. Open the app

Visit `http://localhost:5000` in your browser.

---

 🔧 Environment Variables

Create a `.env` file in the root directory:

```env
# Flask
SECRET_KEY=your-secret-key-change-this-in-production
FLASK_ENV=development
FLASK_DEBUG=1

# Database
DATABASE_PATH=medsync.db

# OpenRouter AI (get your key at https://openrouter.ai)
OPENROUTER_API_KEY=your-openrouter-api-key-here
OPENROUTER_MODEL=mistralai/mistral-7b-instruct
OPENROUTER_FALLBACK_MODEL=meta-llama/llama-3-8b-instruct
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
```

> Note: If `OPENROUTER_API_KEY` is left blank, the chatbot automatically switches to the built-in offline AI fallback. The app works fully without an API key.

---
 🔑 Default Login Credentials

After running the app for the first time:

| Role | Username / Email | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Test Patient | `patient@test.com` | `test123` |
| Doctors | Created via registration | Set during sign-up |

> **Security:** Change the admin password immediately in a production environment.

---

  API Endpoints
Authentication — `/api/auth`

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/patient` | Register a new patient |
| POST | `/api/auth/login/patient` | Patient login |
| POST | `/api/auth/register/doctor` | Register a new doctor |
| POST | `/api/auth/login/doctor` | Doctor login |
| POST | `/api/auth/login/admin` | Admin login |
| GET | `/api/auth/session` | Check current session |
| POST | `/api/auth/logout` | Logout |

### Doctors — `/api/doctors`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/doctors/search` | Search by name, specialization, or disease |
| GET | `/api/doctors/recommend` | Get doctors by specialization (used by chatbot) |
| GET | `/api/doctors/profile` | Get doctor's own profile |
| PUT | `/api/doctors/profile` | Update doctor profile |

### Appointments — `/api/appointments`

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/appointments/slots` | Doctor creates a time slot |
| GET | `/api/appointments/slots/available` | Get available slots for a doctor |
| POST | `/api/appointments/book` | Patient books a slot |
| GET | `/api/appointments/my` | Get current user's appointments |
| POST | `/api/appointments/otp/request` | Doctor requests OTP for consultation |
| POST | `/api/appointments/otp/verify` | Patient submits OTP to confirm visit |
| PUT | `/api/appointments/cancel` | Cancel an appointment |
| PUT | `/api/appointments/reschedule` | Reschedule an appointment |

### Chatbot — `/api/chatbot`

| Method | Endpoint | Description |-
| POST | `/api/chatbot/message` | Send a message, receive AI reply + doctor recommendations |
| GET | `/api/chatbot/history` | Get chat history for current session |
| DELETE | `/api/chatbot/clear` | Clear chat session |

### Admin — `/api/admin`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/admin/dashboard` | Stats overview |
| GET | `/api/admin/doctors` | List all doctors |
| PUT | `/api/admin/doctors/verify` | Verify a doctor account |
| DELETE | `/api/admin/doctors/:id` | Remove a doctor |
| GET | `/api/admin/patients` | List all patients |

---

## 🗄 Database Schema

The app uses **9 tables**:

| Table | Description |
|---|---|
| `users` | Patient accounts with unique `PAT-XXXXXXXX` IDs |
| `doctors` | Doctor profiles with specialization and verification status |
| `admins` | Admin accounts (max 2, enforced in code) |
| `slots` | Doctor availability (date + start/end time) |
| `appointments` | Bookings linking patient → doctor → slot |
| `chat_history` | All chatbot messages per user per session |
| `notifications` | In-app alerts for patients and doctors |
| `otp_verification` | Time-limited OTP codes for appointment completion |
| `disease_specialization_mapping` | Maps symptom keywords to specializations |

 Appointment Status  Flow -
```
scheduled → otp_pending → completed
          ↘ cancelled
          ↘ emergency_cancelled
          ↘ rescheduled



 Known Limitations

- SQLite is used for simplicity — not suitable for high-concurrency production environments
- Session-based authentication uses cookies — stateless JWT would be more scalable at scale
- OTP is delivered in-app (no SMS or email integration)

---

## 🔮 Future Improvements

- [ ] Migrate database to PostgreSQL for production
- [ ] Add SMS / email OTP delivery
- [ ] Real-time notifications via WebSockets
- [ ] Mobile app (React Native)
- [ ] Doctor rating and review system
- [ ] Prescription and medical record management

---

## 📦 Installation Summary

```bash
git clone https://github.com/your-username/medsync-ai.git
cd medsync-ai
pip install -r requirements.txt
# create your .env file
python app.py
python seed_data.py   # optional: add sample doctors
```

Then open `http://localhost:5000`

---


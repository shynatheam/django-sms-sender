# 📱 Django SMS Sender

\<p align="center">   \*\*A simple and user-friendly SMS sending web application powered by Django and the SimGate API.\*\* \</p>

\<p align="center">   ![Python]\([https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white))   ![Django]\([https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white](https://img.shields.io/badge/Django-092E20?style=for-the-badge\&logo=django\&logoColor=white))   ![Bootstrap]\([https://img.shields.io/badge/Bootstrap-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white](https://img.shields.io/badge/Bootstrap-7952B3?style=for-the-badge\&logo=bootstrap\&logoColor=white))   ![SQLite]\([https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge\&logo=sqlite\&logoColor=white)) \</p>

---

## ✨ About the Project

**Django SMS Sender** is a web-based application developed for the IT 120 course assignment. It allows users to send SMS messages through the SimGate API using a simple web interface.

The system provides phone number validation, message input, SMS status notifications, and a history of previously submitted messages.

## 🚀 Features

| Feature                      | Description                                    |
| ---------------------------- | ---------------------------------------------- |
| 📩 SMS Sending               | Send SMS messages through SimGate API.         |
| 📱 Phone Validation          | Validates Philippine mobile numbers.           |
| 📝 Message Input             | Supports messages up to 480 characters.        |
| 📊 Dashboard Statistics      | Displays SMS activity statistics.              |
| 📜 SMS History               | View recent SMS sending records.               |
| 🗑️ Clear History            | Remove saved SMS history records.              |
| 🔔 Notifications             | Displays success and error feedback.           |
| 🔐 Environment Configuration | Keeps API credentials outside the source code. |

## 🛠️ Built With

- **Python** – Main programming language
- **Django** – Backend web framework
- **HTML & CSS** – Frontend structure and styling
- **Bootstrap** – Responsive interface components
- **SQLite** – Database
- **SimGate API** – SMS service integration
- **Requests** – HTTP API communication
- **Python-dotenv** – Environment variable management

## 📂 Project Structure

```text
django-sms-sender/
│
├── sms_app/
│   ├── migrations/
│   ├── templates/
│   │   └── sms_app/
│   │       └── home.html
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── services.py
│   ├── urls.py
│   └── views.py
│
├── sms_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shynatheam/django-sms-sender.git
cd django-sms-sender
```

### 2. Create a Virtual Environment

```bash
py -m venv venv
```

### 3. Activate the Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create your local `.env` file using the example:

```powershell
Copy-Item .env.example .env
```

Open `.env` and configure your credentials:

```env
DJANGO_SECRET_KEY=your-django-secret-key
SIMGATE_API_KEY=your-simgate-api-key
SIMGATE_DEVICE_ID=your-simgate-device-id
```

**Important:** Never upload your actual `.env` file or expose your API credentials.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open your browser:

[**http://127.0.0.1:8000/**](http://127.0.0.1:8000/)

## 📲 How to Use

1. Open the SMS Sender application.
2. Enter a valid Philippine mobile number.
3. Type your SMS message.
4. Submit the form to send the message.
5. View the response notification.
6. Check Recent SMS History to review previous attempts.
7. Use Clear History to remove saved history records.

## 🔌 SMS API Integration

This project integrates with the **SimGate SMS API** to process SMS requests.

- API Provider: [SimGate](https://www.simgate.app/)
- Method: `POST`
- Endpoint: `https://api.simgate.app/v1/sms/send`
- Authentication: API key
- Phone format: `+639XXXXXXXXX`

**Note:** An accepted or queued response indicates that the request was accepted for processing. It does not guarantee successful delivery to the recipient.

## 🔒 Security

- API credentials are stored in environment variables.
- `.env` is excluded from Git tracking.
- Database files are excluded from Git tracking.
- Django CSRF protection is used for form submissions.
- `.env.example` provides configuration placeholders without exposing credentials.

## 👥 Group Members

| Member     | Responsibility            |
| ---------- | ------------------------- |
| [Member 1] | [Assigned responsibility] |
| [Member 2] | [Assigned responsibility] |
| [Member 3] | [Assigned responsibility] |

## 🎓 Academic Information

**Course:** IT 120
**Project:** SMS Sender Web Application
**Framework:** Django
**Academic Year:** 2026–2027

---

\<p align="center">   \*\*Developed with ❤️ using Python and Django\*\* \</p>

\<p align="center">   © 2026 Django SMS Sender — IT 120 Group Project \</p>

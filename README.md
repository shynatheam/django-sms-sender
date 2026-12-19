Django SMS Sender
An SMS Sender web application developed using Django for the IT 120 assignment.
Features
- Send SMS messages using the SimGate API.
- Validate Philippine mobile numbers.
- Validate message input (maximum 480 characters).
- Display success and error notifications.
- Handle API and connection errors.
- View recent SMS history.
- Clear SMS history.
- Display SMS statistics.
Technologies Used
- Python
- Django
- HTML, CSS, Bootstrap
- SimGate SMS API
- SQLite
Installation
1. Clone this repository.
2. Create a virtual environment:
   py -m venv venv
3. Activate it:
   .\venv\Scripts\Activate.ps1
4. Install dependencies:
   python -m pip install -r requirements.txt
5. Copy .env.example to .env.
6. Add your own SimGate credentials to .env.
7. Run database migrations:
   python manage.py migrate
8. Start the server:
   python manage.py runserver
9. Visit http://127.0.0.1:8000/.
Security
- API credentials are stored in environment variables.
- .env and database files are excluded from Git.
- Never upload your actual API credentials.
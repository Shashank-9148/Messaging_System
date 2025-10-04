# Messaging System with RabbitMQ, Celery, Nginx, and Python

This project demonstrates asynchronous task processing using **Celery** and **RabbitMQ**, with a Python web backend served through **Nginx**. It exposes endpoints to:

- Send emails asynchronously using SMTP
- Log the current time to a file

A public HTTPS endpoint is provided via **ngrok** for external testing.

--Project Structure
Messaging_System/
├── app/
│   ├── __init__.py
│   ├── celery_worker.py
│   ├── tasks.py
│   └── app.log
├── main.py
├── requirements.txt
├── nginx.conf
└── README.md


---

## Table of Contents

- [ Objective](#-objective)
- [ System Architecture](#-system-architecture)
- [ Technologies Used](#-technologies-used)
- [ Setup & Installation](#-setup--installation)
- [ Usage](#-usage)
- [ Testing via Ngrok](#-testing-via-ngrok)
- [ Project Structure](#-project-structure)
- [ Deliverables](#-deliverables)
- [ Conclusion](#-conclusion)

---

##  Objective

To create a minimal messaging system that showcases:

- Asynchronous task queuing using Celery and RabbitMQ
- Email sending via SMTP
- Time logging via background tasks
- Web application served with Gunicorn and proxied through Nginx
- External access using ngrok

---

##  System Architecture
Client ↔︎ Nginx ↔︎ Gunicorn ↔︎ Flask App ↔︎ Celery ↔︎ RabbitMQ
 SMTP
 Logging

##  Technologies Used

- RabbitMQ (Message Broker)
- Celery (Task Queue)
- Python 3.9+
- Flask (Web Framework)
- Gunicorn (WSGI Server)
- Nginx (Reverse Proxy)
- SMTP (Email sending)
- Ngrok (Public exposure)

Create virtual environment and activate
python3 -m venv venv
source venv/bin/activate

--Install dependencies
  pip install -r requirements.txt

--Start RabbitMQ (locally)

--Ensure RabbitMQ is installed and running on default port (5672)
  sudo service rabbitmq-server start

--Configure environment variables
  Create a .env file or export in terminal:

  export SMTP_SENDER="your_email@gmail.com"
  export SMTP_PASSWORD="your_email_password"
  export SMTP_SERVER="smtp.gmail.com"
  export SMTP_PORT=587

--Start Celery worker
  celery -A app.tasks worker --loglevel=info

--Start Flask app with Gunicorn
  gunicorn -b 127.0.0.1:8000 main:app


from flask import Flask, request
from app.tasks import send_email_task, log_time_task

app = Flask(__name__)

@app.route("/action")
def action():
    if 'sendmail' in request.args:
        email = request.args.get('sendmail')
        send_email_task.delay(email)
        return f"Email sending to {email} has been queued."
    
    if 'talktome' in request.args:
        log_time_task.apply_async()
        return "Time logging task has been queued."
    
    return "No action specified."

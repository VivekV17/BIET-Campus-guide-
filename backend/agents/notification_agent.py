import os
import sib_api_v3_sdk
from sib_api_v3_sdk.rest import ApiException
from sqlalchemy.orm import Session
import models

# --- 1. Configure Brevo API ---
configuration = sib_api_v3_sdk.Configuration()
configuration.api_key['api-key'] = os.environ.get('BREVO_API_KEY')
api_instance = sib_api_v3_sdk.TransactionalEmailsApi(sib_api_v3_sdk.ApiClient(configuration))

# --- 2. Set Your Sender Info ---
# This MUST be the email you used to sign up for Brevo
SENDER_EMAIL = "your-brevo-signup-email@gmail.com"
SENDER_NAME = "BIET Campus Guide"
sender = {"email": SENDER_EMAIL, "name": SENDER_NAME}


def send_notification_email(user_email: str, user_name: str, subject: str, html_content: str):
    """
    Uses Brevo (Sendinblue) to send a single email.
    """
    print(f"Attempting to send email to {user_email}...")
    
    # Create the email object
    to = [{"email": user_email, "name": user_name}]
    send_smtp_email = sib_api_v3_sdk.SendSmtpEmail(
        to=to,
        sender=sender,
        subject=subject,
        html_content=html_content
    )

    try:
        # Send the email
        api_response = api_instance.send_transac_email(send_smtp_email)
        print(f"Email sent to {user_email}, Response: {api_response}")
    except ApiException as e:
        print(f"Error sending email to {user_email}: {e}")

def notify_all_users_of_new_event(db: Session, event: models.Event):
    """
    Finds all users who want notifications and sends them an email
    about a newly created event.
    """
    print(f"Notifying users of new event: {event.title}")
    
    users_to_notify = db.query(models.User).filter(
        models.User.receives_notifications == True
    ).all()
    
    subject = f"New Campus Event: {event.title}"
    
    for user in users_to_notify:
        html_content = f"""
        <p>Hi {user.name},</p>
        <p>A new event has just been posted to the campus guide!</p>
        <p><strong>{event.title}</strong> is scheduled for <strong>{event.event_date}</strong>.</p>
        <p>{event.description}</p>
        <p>Log in to the Campus Guide for more details.</p>
        """
        send_notification_email(user.email, user.name, subject, html_content)

def notify_users_of_todays_events(db: Session, events: list[models.Event]):
    """
    Sends a "daily digest" email to users about all events happening today.
    """
    print(f"Notifying users of {len(events)} events happening today.")
    
    users_to_notify = db.query(models.User).filter(
        models.User.receives_notifications == True
    ).all()

    subject = "Campus Events Happening Today!"

    for user in users_to_notify:
        html_content = f"<p>Hi {user.name},</p><p>Here are the events happening on campus today:</p><ul>"
        for event in events:
            html_content += f"<li><strong>{event.title}:</strong> {event.description}</li>"
        html_content += "</ul><p>Have a great day!</p>"
        
        send_notification_email(user.email, user.name, subject, html_content)
def log_in_app_notification(db: Session, user_id: int, subject: str):
    """
    Logs a simple in-app notification (like 'Welcome') to the history.
    Does NOT send an email.
    """
    try:
        new_log = models.NotificationHistory(
            user_id=user_id,
            subject=subject,
            is_read=False # Mark as unread by default
        )
        db.add(new_log)
        db.commit()
        print(f"Logged in-app notification for user {user_id}: {subject}")
    except Exception as e:
        db.rollback()
        print(f"Error logging in-app notification: {e}")        
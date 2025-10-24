from celery import shared_task
from django.core.mail import send_mail, get_connection
import ssl 

@shared_task
def send_created_note_email(note_title):
    try:
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False 
        ssl_context.verify_mode = ssl.CERT_NONE

        connection =  get_connection()
        connection.ssl_context = ssl_context

        send_mail(
            subject='New Created Note',
            message=f'A new note titled "{note_title}" has been created.',
            from_email="eldar6251@gmail.com",
            recipient_list=["liyev7773@gmail.com"],
            fail_silently=False,
            connection=connection,
        )

    except Exception as e:
        print(f"Failed to send email: {e}")
        raise e
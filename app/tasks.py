from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

@shared_task
def send_reminder_email():
    try:
        # Email credentials চেক করুন
        if not settings.EMAIL_HOST_USER or not settings.EMAIL_HOST_PASSWORD:
            logger.error("Email credentials not configured")
            return "Error: Email credentials not configured"
        
        # Email পাঠান
        result = send_mail(
            subject="Hi from Celery!",
            message="This is a background task email.",
            from_email=settings.EMAIL_HOST_USER,  # থেকে explicit email
            recipient_list=["mdmamun340921@gmail.com"],
            fail_silently=False,  # Error দেখানোর জন্য False রাখুন
        )
        
        if result:
            logger.info("Email sent successfully")
            return "Email sent successfully"
        else:
            logger.error("Email sending failed")
            return "Email sending failed"
            
    except Exception as e:
        logger.error(f"Email task failed: {str(e)}")
        return f"Error: {str(e)}"
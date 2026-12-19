
from Email_Service import EmailService
from SMS_Service import SMSService


class NotificationService:
    
    def __init__(self):
        
        self.email = EmailService()
        self.sms = SMSService()
        
    def notify_by_email(self, message):
        self.email.send_email(message)
        
    def notify_by_sms(self, message):
        self.sms.send_sms(message)
    
        
ns = NotificationService()

ns.notify_by_email("Hii")

ns.notify_by_sms("Hello")
        
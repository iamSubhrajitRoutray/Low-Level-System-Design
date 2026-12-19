from Notification_Service import NotificationService
from Email_Service import EmailService
from SMS_Service import SMSService


sms = SMSService()

email = EmailService()

ns = NotificationService(sms)

nse = NotificationService(email)

ns.notify("Hello")

nse.notify("Heyy")
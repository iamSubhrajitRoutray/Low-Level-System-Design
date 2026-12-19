from Notification_Channel import NotificationChannel


class SMSService(NotificationChannel):

    def send(self, message):
        print(f"\nSending SMS: {message}\n")
        
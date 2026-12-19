from Notification_Channel import NotificationChannel

class EmailService(NotificationChannel):
    
    def send(self, message):
        print(f"\nSending Email: {message}\n")
    

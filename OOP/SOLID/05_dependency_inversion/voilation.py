class EmailSender:

    def send(self, message):
        print(f"Email: {message}")


class NotificationService:

    def __init__(self):
        self.sender = EmailSender()

    def notify(self, message):
        self.sender.send(message)


service = NotificationService()
service.notify("Welcome Sohel")
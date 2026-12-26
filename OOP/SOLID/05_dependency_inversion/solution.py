from abc import ABC, abstractmethod


class MessageSender(ABC):
    @abstractmethod
    def send(self, message: str) -> None:
        pass


class EmailSender(MessageSender):
    def send(self, message: str) -> None:
        print(f"Email: {message}")


class SMSSender(MessageSender):
    def send(self, message: str) -> None:
        print(f"SMS : {message}")


class NotificationService:
    def __init__(self, sender: MessageSender):
        self.sender = sender

    def notify(self, message: str) -> None:
        self.sender.send(message)


email_service = NotificationService(EmailSender())
email_service.notify("Welcome Sohel")

sms_service = NotificationService(SMSSender())
sms_service.notify("Welcome Sohel")
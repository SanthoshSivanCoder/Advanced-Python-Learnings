class LoggerMixin:
    def log(self, message):
        print(f"[LOG]: {message}")

class DatabaseSaveMixin:
    def save(self, message):
        print(f"save the mixins")

class ProcessSystem(LoggerMixin, DatabaseSaveMixin):
    pass
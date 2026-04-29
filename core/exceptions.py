class PermanentJobError(Exception):
    """Ошибка, при которой повторное выполнение задачи бессмысленно."""
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)
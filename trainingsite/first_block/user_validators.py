from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible


@deconstructible
class RussianValidator:
    ALLOWED_CHARS = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯабвгдеёжзийклмнопрстуфхцчшщбыъэюя0123456789- "
    code = 'russian'
    def __init__(self,message=None):
        self.message = message if message else 'Строка должна содержать только русские символы или цифры'
    def __call__(self, value):
        if not set(value)<=set(self.ALLOWED_CHARS):
            raise ValidationError(self.message,code=self.code,params={'value':value})
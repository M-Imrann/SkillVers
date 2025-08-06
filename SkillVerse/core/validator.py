import re
from django.core.exceptions import ValidationError


def contact(number):
    if not re.match(r"^\+?[1-9]\d{0,3}[-\s]?\d{6,14}$", number):
        raise ValidationError(f"{number} is not a valid number.")

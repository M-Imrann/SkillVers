from django.db import models
from .validator import contact


class PHONENUMBERFIELD(models.CharField):
    def __init__(self, *args, **kwargs):
        kwargs['max_length'] = 16
        kwargs['validators'] = [contact]
        super().__init__(*args, **kwargs)

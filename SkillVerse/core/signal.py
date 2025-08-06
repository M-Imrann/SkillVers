from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Job, Application
from .utils import log_activity


@receiver(post_save, sender=Job)
def log_job_created(sender, instance, created, **kwargs):
    if created:
        log_activity(instance.client, "Created a Job", instance)


@receiver(post_save, sender=Application)
def log_application_created(sender, instance, created, **kwargs):
    if created:
        log_activity(instance.freelancer.user, "Applied to a Job", instance)

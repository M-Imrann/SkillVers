from django.core.management.base import BaseCommand
from core.models import Application


class Command(BaseCommand):
    help = "Notify freelancers of recent jobs."

    def handle(self, *args, **kwargs):
        applications = Application.objects.filter(job__budget__gte=100)
        for app in applications:
            self.stdout.write(f"Notify {app.freelancer.user.email} for job {app.job.title}")

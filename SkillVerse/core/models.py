from django.db import models
from django.contrib.auth.models import User
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from django.core.validators import MinValueValidator
from .custom_field import PHONENUMBERFIELD


# Custom Vlaidator
def validate_title(value):
    if len(value) < 5:
        raise ValueError("Title must be atleast 5 characters.")


class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    phone_number = PHONENUMBERFIELD(max_length=16)
    skills = models.ManyToManyField(Skill, related_name='users')

    def __str__(self):
        return f"{self.user.username} Profile"


class Job(models.Model):
    client = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100, validators=[validate_title])
    description = models.TextField()
    budget = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(10)]
        )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Application(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    freelancer = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    cover_letter = models.TextField()
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['job', 'freelancer']

    def __str__(self):
        return f"{self.freelancer.user.username}  ---  {self.job.title}"


class HighBudgetJob(Job):
    class Meta:
        proxy = True
        verbose_name = "High Budget Job"
        verbose_name_plural = "High Budget Jobs"

    @staticmethod
    def get_high_budget():
        return Job.objects.filter(budget__gte=500)


class ActivityLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=100)

    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveBigIntegerField()
    target = GenericForeignKey('content_type', 'object_id')

    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"""
            {self.user.username}
            {self.action}
            {self.content_type}
            {self.object_id}
            """

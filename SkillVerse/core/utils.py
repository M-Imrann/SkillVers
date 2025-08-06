from django.contrib.contenttypes.models import ContentType
from .models import ActivityLog


def log_activity(user, action, instance):
    try:
        content_type = ContentType.objects.get_for_model(instance.__class__)
        ActivityLog.objects.create(
            user=user,
            action=action,
            content_type=content_type,
            object_id=instance.id
        )
        print("Activity logged!")  # Check this appears
    except Exception as e:
        print("Error logging activity:", e)

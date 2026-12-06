from django.db.models.signals import post_save
from .models import User, TrainerProfile, StudentProfile


def create_user_profiles(sender, instance, created, **kwargs):
    if not created or instance.is_superuser:
        return

    if instance.role == 'trainer':
        TrainerProfile.objects.get_or_create(user=instance)
    elif instance.role == 'student':
        StudentProfile.objects.get_or_create(user=instance)


post_save.connect(create_user_profiles, sender=User)
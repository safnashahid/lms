from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

# Register your models here.
from .models import User, TrainerProfile,StudentProfile

admin.site.register(User,UserAdmin)
admin.site.register(TrainerProfile)
admin.site.register(StudentProfile)

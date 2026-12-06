from django.urls import path
from .views import  TrainerRegisterView,StudentRegisterView


urlpatterns=[

    path('register/trainer/', TrainerRegisterView.as_view()),
    path('register/student/', StudentRegisterView.as_view()),
]


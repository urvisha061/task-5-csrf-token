from django.urls import path
from .views import form_page, save_student

urlpatterns = [
    path('', form_page),
    path('save/', save_student),
]

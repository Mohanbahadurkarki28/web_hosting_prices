from django.urls import path
from .views import home, provider_detail

urlpatterns = [
    path('', home, name='home'),
    path('provider/<int:pk>/', provider_detail, name='provider_detail'),
]

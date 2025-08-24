from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    # path('provider/<slug:slug>/', views.provider_detail, name='provider_detail'),
]
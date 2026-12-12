from django.urls import path, include

from . import views

app_name = 'accounts'

urlpatterns = [
    # Include Django's authentication URLs.
    path('', include('django.contrib.auth.urls')),

    # Registration page.
    path('register/', views.register, name='register'),
]
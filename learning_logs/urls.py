from django.urls import path

from . import views

app_name = "learning_logs"

urlpatterns = [
    path("", views.index, name="index"),
    path("about/", views.about, name="about"),
]
from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^agenda/(?P<data>\d{4}-\d{2}-\d{2})/$', views.agenda),
]

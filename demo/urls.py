from django.urls import path
from . import views

# UrlConfiguration pour l'application demo
# Creation des URL pour l'application demo
urlpatterns = [
    path('index/', views.index , name='index'),
]
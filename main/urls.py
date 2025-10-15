from django.urls import path
from . import views

urlpatterns = [
    path('',views.length),
    path('length/',views.length),
    path('weight/',views.weight),
    path('temp/',views.temp),
]
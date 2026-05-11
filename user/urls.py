from django.urls import path
from .views import take, take2, take3

urlpatterns = [
    path('take/', take, name='take'),
    path('take2/', take2, name='take2'),
    path('take3/', take3, name='take3'),
]
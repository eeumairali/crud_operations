from django.urls import path
from .views import index

urlpatterns = [
    path('main/', index, name='index'),
]

# we will search website.com/todo_app/main to see this page
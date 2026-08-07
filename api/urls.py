from django.urls import path
from .views import StudentList
from .views import StudentCreate

urlpatterns = [

    path('publicapi/', StudentList.as_view()),

    path('private/', StudentCreate.as_view()),

]
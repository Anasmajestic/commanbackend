from django.urls import path
from .views import StudentList, home

urlpatterns = [
    path('students/', StudentList.as_view(), name='student-list-create'),
    path('home/', home),
]
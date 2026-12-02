from django.urls import path
from .views import StudentList, home, ClientList

urlpatterns = [
    path('students/', StudentList.as_view(), name='student-list-create'),
    path('clients/', ClientList.as_view(), name='client-list-create'),
    path('home/', home),
]
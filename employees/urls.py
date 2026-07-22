from django.urls import path

from .views import EmployeeDetailView, EmployeeListCreateView, healthz

urlpatterns = [
    path("healthz/", healthz),
    path("employees/", EmployeeListCreateView.as_view()),
    path("employees/<int:pk>/", EmployeeDetailView.as_view()),
]

from django.contrib import admin
from django.urls import include, path

from employees.views import index

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("employees.urls")),
    path("", index),
]

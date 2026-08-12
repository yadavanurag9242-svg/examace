from django.contrib import admin
from django.urls import path, include
from dashboard import views

urlpatterns = [
    path("admin/", admin.site.urls),

    # Home Page
    path("", views.home, name="home"),
    path("home/", views.home, name="home"),

    # Accounts
    path("accounts/", include("accounts.urls")),
    
    path("dashboard/", include("dashboard.urls")),
]
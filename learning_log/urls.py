
"""Main URL configuration for the Learning Log project."""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django administration.
    path('admin/', admin.site.urls),

    # User account URLs.
    path('accounts/', include('accounts.urls')),

    # Learning Log application URLs.
    path('', include('learning_logs.urls')),
]

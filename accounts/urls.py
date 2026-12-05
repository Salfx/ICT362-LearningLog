
"""URL patterns for user accounts."""

from django.urls import path, include

from . import views

app_name = 'accounts'

urlpatterns = [
    # Django's built-in login and logout URLs.
    path('', include('django.contrib.auth.urls')),

    # Page for registering a new user.
    path('register/', views.register, name='register'),
]

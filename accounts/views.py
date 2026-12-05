
"""View functions for user accounts."""

from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect


def register(request):
    """Register a new user."""

    if request.method != 'POST':
        # Display a blank registration form.
        form = UserCreationForm()
    else:
        # Process the completed registration form.
        form = UserCreationForm(data=request.POST)

        if form.is_valid():
            # Save the new user account.
            new_user = form.save()

            # Log in the newly registered user.
            login(request, new_user)

            # Redirect to the Topics page.
            return redirect('learning_logs:topics')

    context = {'form': form}
    return render(request, 'registration/register.html', context)

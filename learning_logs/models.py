
"""Models for the Learning Log application."""

from django.db import models
from django.conf import settings


class Topic(models.Model):
    """A topic the user is learning about."""

    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    # The user who owns this topic.
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    def __str__(self):
        """Return the topic name."""
        return self.text


class Entry(models.Model):
    """Something learned about a specific topic."""

    topic = models.ForeignKey(
        Topic,
        on_delete=models.CASCADE
    )
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        """Return a short preview of the entry."""
        return f"{self.text[:50]}..."

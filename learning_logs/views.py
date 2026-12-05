
"""View functions for the Learning Log application."""

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Topic, Entry
from .forms import TopicForm, EntryForm


def index(request):
    """Display the Learning Log home page."""
    return render(request, 'learning_logs/index.html')


@login_required
def topics(request):
    """Display only the topics owned by the logged-in user."""
    topics_list = Topic.objects.filter(
        owner=request.user
    ).order_by('date_added')

    context = {'topics': topics_list}

    return render(request, 'learning_logs/topics.html', context)


@login_required
def topic_detail(request, topic_id):
    """Display a topic and its entries for the owner only."""
    topic = get_object_or_404(
        Topic,
        id=topic_id,
        owner=request.user
    )

    entries = topic.entry_set.order_by('-date_added')

    context = {
        'topic': topic,
        'entries': entries,
    }

    return render(request, 'learning_logs/topic_detail.html', context)


@login_required
def new_topic(request):
    """Add a new topic for the logged-in user."""

    if request.method != 'POST':
        # Display a blank form.
        form = TopicForm()

    else:
        # Process the submitted form.
        form = TopicForm(data=request.POST)

        if form.is_valid():
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()

            return redirect('learning_logs:topics')

    context = {'form': form}

    return render(request, 'learning_logs/new_topic.html', context)


@login_required
def new_entry(request, topic_id):
    """Add an entry to a topic owned by the logged-in user."""
    topic = get_object_or_404(
        Topic,
        id=topic_id,
        owner=request.user
    )

    if request.method != 'POST':
        # Display a blank form.
        form = EntryForm()

    else:
        # Process the submitted form.
        form = EntryForm(data=request.POST)

        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()

            return redirect(
                'learning_logs:topic_detail',
                topic_id=topic.id
            )

    context = {
        'topic': topic,
        'form': form,
    }

    return render(request, 'learning_logs/new_entry.html', context)


@login_required
def edit_entry(request, entry_id):
    """Edit an entry only if it belongs to the logged-in user."""
    entry = get_object_or_404(
        Entry,
        id=entry_id,
        topic__owner=request.user
    )

    topic = entry.topic

    if request.method != 'POST':
        # Display the existing entry.
        form = EntryForm(instance=entry)

    else:
        # Process the edited entry.
        form = EntryForm(
            instance=entry,
            data=request.POST
        )

        if form.is_valid():
            form.save()

            return redirect(
                'learning_logs:topic_detail',
                topic_id=topic.id
            )

    context = {
        'entry': entry,
        'topic': topic,
        'form': form,
    }

    return render(request, 'learning_logs/edit_entry.html', context)

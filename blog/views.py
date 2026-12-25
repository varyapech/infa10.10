from django.shortcuts import render
from django.utils import timezone
from .models import Post


def index(request):
    return render(request, 'blog/index.html')


def places(request):
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
    return render(request, 'blog/places.html', {'posts': posts})


def contacts(request):
    return render(request, 'blog/contacts.html')
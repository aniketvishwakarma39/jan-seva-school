
from django.shortcuts import render


def home(request):
    context = {
        'teachers': [],
        'toppers': [],
        'achievements': [],
        'notices': [],
        'gallery_images': [],
    }
    return render(request, 'public/home.html', context)


def about(request):
    return render(request, 'public/about.html')


def achievements(request):
    context = {
        'toppers': [],
        'achievements': [],
    }
    return render(request, 'public/achievements.html', context)


def teachers(request):
    return render(request, 'public/teachers.html', {
        'teachers': [],
    })


def gallery(request):
    return render(request, 'public/gallery.html', {
        'gallery_images': [],
    })


def notices(request):
    return render(request, 'public/notices.html', {
        'notices': [],
    })


def contact(request):
    return render(request, 'public/contact.html')


def developer(request):
    return render(request, 'public/developer.html')

def contact(request):
    return render(request, 'public/contact.html')
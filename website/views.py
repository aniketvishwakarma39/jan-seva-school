
from django.shortcuts import render
from .models import (
    Teacher,
    StudentTopper,
    SchoolAchievement,
    SchoolNotice,
    GalleryImage,
)


def home(request):
    context = {
        'teachers': Teacher.objects.filter(is_active=True)[:4],
        'toppers': StudentTopper.objects.filter(is_active=True)[:5],
        'achievements': SchoolAchievement.objects.filter(is_active=True)[:3],
        'notices': SchoolNotice.objects.filter(is_active=True)[:4],
        'gallery_images': GalleryImage.objects.filter(is_active=True)[:4],
    }
    return render(request, 'public/home.html', context)


def about(request):
    return render(request, 'public/about.html')


def achievements(request):
    context = {
        'toppers': StudentTopper.objects.filter(is_active=True),
        'achievements': SchoolAchievement.objects.filter(is_active=True),
    }
    return render(request, 'public/achievements.html', context)


def teachers(request):
    context = {
        'teachers': Teacher.objects.filter(is_active=True),
    }
    return render(request, 'public/teachers.html', context)


def gallery(request):
    context = {
        'gallery_images': GalleryImage.objects.filter(is_active=True),
    }
    return render(request, 'public/gallery.html', context)


def notices(request):
    context = {
        'notices': SchoolNotice.objects.filter(is_active=True),
    }
    return render(request, 'public/notices.html', context)


def contact(request):
    return render(request, 'public/contact.html')


def developer(request):
    return render(request, 'public/developer.html')

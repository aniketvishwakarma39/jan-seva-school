
from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q

from .models import (
    Teacher,
    StudentTopper,
    SchoolAchievement,
    SchoolNotice,
    GalleryImage,
)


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


from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q
from django.db import OperationalError, DatabaseError

from .models import SchoolNotice


def notices(request):
    category = request.GET.get('category', '').strip()
    search = request.GET.get('q', '').strip()

    try:
        notice_list = SchoolNotice.objects.filter(is_active=True)

        if category in dict(SchoolNotice.CATEGORY_CHOICES):
            notice_list = notice_list.filter(category=category)

        if search:
            notice_list = notice_list.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search)
            )

        paginator = Paginator(notice_list, 9)
        page_obj = paginator.get_page(request.GET.get('page'))

    except (OperationalError, DatabaseError):
        page_obj = Paginator([], 9).get_page(1)

    context = {
        'page_obj': page_obj,
        'categories': SchoolNotice.CATEGORY_CHOICES,
        'selected_category': category,
        'search_query': search,
    }

    return render(request, 'public/notices.html', context)

def contact(request):
    return render(request, 'public/contact.html')


def developer(request):
    return render(request, 'public/developer.html')

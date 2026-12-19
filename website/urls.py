
from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('achievements/', views.achievements, name='achievements'),
    path('teachers/', views.teachers, name='teachers'),
    path('gallery/', views.gallery, name='gallery'),
    path('notices/', views.notices, name='notices'),
    path('contact/', views.contact, name='contact'),
    path('developer/', views.developer, name='developer'),
]


from django.contrib import admin
from .models import (
    Teacher,
    StudentTopper,
    SchoolAchievement,
    SchoolNotice,
    GalleryImage,
)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'subject',
        'qualification',
        'is_principal',
        'is_active'
    )
    list_filter = ('is_principal', 'is_active', 'subject')
    search_fields = ('name', 'subject', 'qualification')
    list_editable = ('is_active',)


@admin.register(StudentTopper)
class StudentTopperAdmin(admin.ModelAdmin):
    list_display = (
        'student_name',
        'academic_year',
        'class_name',
        'rank',
        'marks_obtained',
        'total_marks',
        'percentage',
        'is_active'
    )
    list_filter = ('academic_year', 'class_name', 'is_active')
    search_fields = ('student_name', 'academic_year')
    list_editable = ('is_active',)
    ordering = ('-academic_year', 'class_name', 'rank')


@admin.register(SchoolAchievement)
class SchoolAchievementAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'achievement_date',
        'is_active'
    )
    list_filter = ('category', 'is_active')
    search_fields = ('title', 'description')
    list_editable = ('is_active',)


@admin.register(SchoolNotice)
class SchoolNoticeAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'published_date',
        'is_important',
        'is_active'
    )
    list_filter = (
        'category',
        'is_important',
        'is_active',
        'published_date'
    )
    search_fields = ('title', 'description')
    list_editable = ('is_important', 'is_active')
    date_hierarchy = 'published_date'


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'uploaded_at',
        'is_active'
    )
    list_filter = ('category', 'is_active')
    search_fields = ('title', 'category')
    list_editable = ('is_active',)

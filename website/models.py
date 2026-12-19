
from django.db import models
from django.core.validators import FileExtensionValidator
from django.utils import timezone


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    qualification = models.CharField(max_length=150, blank=True)
    experience = models.CharField(max_length=100, blank=True)
    photo = models.ImageField(upload_to='teachers/', blank=True, null=True)
    description = models.TextField(blank=True)
    is_principal = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_principal', 'name']

    def __str__(self):
        return self.name


class StudentTopper(models.Model):
    academic_year = models.CharField(
        max_length=9,
        help_text="Example: 2025-26"
    )
    student_name = models.CharField(max_length=100)
    class_name = models.CharField(max_length=20)
    marks_obtained = models.DecimalField(max_digits=7, decimal_places=2)
    total_marks = models.DecimalField(max_digits=7, decimal_places=2)
    percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        blank=True,
        null=True
    )
    rank = models.PositiveIntegerField(default=1)
    photo = models.ImageField(upload_to='toppers/', blank=True, null=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-academic_year', 'class_name', 'rank']

    def save(self, *args, **kwargs):
        if self.total_marks:
            self.percentage = (
                self.marks_obtained / self.total_marks
            ) * 100
        super().save(*args, **kwargs)

    def __str__(self):
        return (
            f"{self.student_name} - Class {self.class_name} "
            f"({self.academic_year})"
        )


class SchoolAchievement(models.Model):
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    achievement_date = models.DateField(blank=True, null=True)
    image = models.ImageField(
        upload_to='achievements/',
        blank=True,
        null=True
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-achievement_date', '-id']

    def __str__(self):
        return self.title


class SchoolNotice(models.Model):

    CATEGORY_CHOICES = [
        ('Admission', 'Admission'),
        ('Examination', 'Examination'),
        ('Holiday', 'Holiday'),
        ('Event', 'Events & Activities'),
        ('Parent', 'Parent Notice'),
        ('General', 'General'),
    ]

    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default='General'
    )

    description = models.TextField()

    published_date = models.DateField(
        default=timezone.localdate
    )

    document = models.FileField(
        upload_to='notices/',
        blank=True,
        null=True,
        validators=[FileExtensionValidator(['pdf'])]
    )

    is_important = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_important', '-published_date', '-created_at']
        verbose_name = 'School Notice'
        verbose_name_plural = 'School Notices'

    def __str__(self):
        return self.title


class GalleryImage(models.Model):
    title = models.CharField(max_length=150)
    image = models.ImageField(upload_to='gallery/')
    category = models.CharField(max_length=100, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return self.title

from django.contrib import admin

from .models import Course, Enrollment, Module, Lesson, Progress, Rating

# Register your models here.

admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Module)
admin.site.register(Lesson)
admin.site.register(Progress)
admin.site.register(Rating)

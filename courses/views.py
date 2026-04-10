from django.shortcuts import render
from .models import Course, Enrollment, Lesson, Progress, Rating
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.utils import timezone
from django.shortcuts import render, redirect, get_object_or_404

from django.db.models import Avg







# Create your views here.




def home(request):
    courses = Course.objects.all()
    
    
    return render(request, 'courses/home.html', {'courses': courses})






# def course_detail(request, id):
#     course = Course.objects.get(id=id)
#     return render(request, 'courses/course_detail.html', {'course': course})



def course_detail(request, id):
    course = Course.objects.get(id=id)

    avg_rating = Rating.objects.filter(course=course).aggregate(Avg('rating'))['rating__avg']

    return render(request, 'courses/course_detail.html', {
        'course': course,
        'avg_rating': avg_rating
    })








# @login_required
def enroll_course(request, id):
    course = Course.objects.get(id=id)

    Enrollment.objects.get_or_create(
        user=request.user,
        course=course
    )

    return redirect('course_detail', id=id)














# @login_required
def lesson_view(request, id):
    # 🔹 Lesson safely fetch करो
    lesson = get_object_or_404(Lesson, id=id)

    # 🔹 Enrollment check (IMPORTANT)
    is_enrolled = Enrollment.objects.filter(
        user=request.user,
        course=lesson.module.course
    ).exists()

    if not is_enrolled:
        return redirect('course_list')   # ✅ हमेशा return

    # 🔹 Progress get or create
    progress, created = Progress.objects.get_or_create(
        user=request.user,
        lesson=lesson
    )

    # 🔹 Mark complete only first time
    if not progress.is_completed:
        progress.is_completed = True
        progress.completed_at = timezone.now()
        progress.save()

    # 🔹 FINAL RETURN (MOST IMPORTANT)
    return render(request, 'courses/lesson.html', {
        'lesson': lesson
    })

   










def get_progress(user, course):
    total_lessons = Lesson.objects.filter(module__course=course).count()

    completed = Progress.objects.filter(
        user=user,
        lesson__module__course=course,
        is_completed=True
    ).count()

    if total_lessons == 0:
        return 0

    return (completed / total_lessons) * 100




















def my_courses(request):
    enrollments = Enrollment.objects.filter(user=request.user)

    course_data = []

    for enroll in enrollments:
        course = enroll.course

        total = Lesson.objects.filter(module__course=course).count()

        completed = Progress.objects.filter(
            user=request.user,
            lesson__module__course=course,
            is_completed=True
        ).count()

        percent = (completed / total * 100) if total > 0 else 0

        course_data.append({
            'course': course,
            'progress': percent
        })

    return render(request, 'courses/my_courses.html', {'course_data': course_data})














# @login_required
def add_rating(request, course_id):
    course = Course.objects.get(id=course_id)

    value = int(request.POST.get('rating'))

    Rating.objects.update_or_create(
        user=request.user,
        course=course,
        defaults={'rating': value}
    )

    return redirect('course_detail', id=course_id)










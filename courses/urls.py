from django.urls import path
from .import views


urlpatterns = [
    
    path('', views.home, name=''),
    
    
    
    
    
    
    
    
    path('course/<int:id>/', views.course_detail, name='course_detail'),
    path('enroll/<int:id>/', views.enroll_course, name='enroll_course'),
    path('lesson/<int:id>/', views.lesson_view, name='lesson_view'),
    path('my-courses/', views.my_courses, name='my_courses'),
    # path('add_rating/', views.add_rating, name='add_rating'),
    # courses/urls.py

    path('rate/<int:course_id>/', views.add_rating, name='add_rating'),
    
    # path('<int:id>/', views.course_detail, name='course_detail'),
    # path('enroll/<int:id>/', views.enroll_course, name='enroll_course'),
    # path('lesson/<int:id>/', views.lesson_view, name='lesson_view'),
]




# courses/urls.py



# urlpatterns = [
#     path('', views.course_list, name='course_list'),
    
# ]
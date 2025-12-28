"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
import course.views as c_views
import lesson.views as l_views
import accounts.views as a_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('login/', LogoutView.as_view(next_page='login', http_method_names=['get', 'post']), name='logout_a'),
    path('signup/', a_views.signup_view, name='signup'),

    path('profile/<int:pk>/', a_views.profile, name='profile'),
    path('search/', c_views.search_view, name='search_page'),

    path('', c_views.home, name='home'),
    path('courses/<int:course_pk>/', c_views.course, name='course'),
    path('courses/<int:course_pk>/enroll/', c_views.enroll_course, name='enroll_course'),
    path('courses/<int:course_pk>/unenroll/', c_views.unenroll_course, name='unenroll_course'),
    path('courses/create/', c_views.create_course, name='course_create'),
    path('courses/<int:course_pk>/edit/', c_views.update_course, name='course_update'),

    path('courses/<int:course_pk>/lessons/', l_views.lessons, name='list_lessons'),
    path('courses/<int:course_pk>/lessons/<int:lesson_pk>/', l_views.lesson, name='lesson'),
    path('courses/<int:course_pk>/lessons/create/', l_views.create_lesson, name='lesson_create'),
    path('courses/<int:course_pk>/lessons/<int:lesson_pk>/edit/', l_views.update_lesson, name='lesson_update'),
    path('courses/<int:course_pk>/lessons/<int:lesson_pk>/delete/', l_views.delete_lesson, name='lesson_delete'),
]

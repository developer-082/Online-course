from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import LessonForm
from .models import Lesson
from course.models import Course
from accounts.models import CustomUser

# Create your views here.
@login_required
def create_lesson(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk)
    if request.user != course.owner:
        return redirect('home')
    if request.method == 'POST':
        form = LessonForm(request.POST, request.FILES)
        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.course = course
            lesson.owner = request.user
            lesson.save()
            return redirect('list_lessons', course_pk=course.pk)
    else:
        form = LessonForm()
    return render(request, 'create_lesson.html', {'form': form, 'course': course})

@login_required
def update_lesson(request, course_pk, lesson_pk):
    course = get_object_or_404(Course, pk=course_pk)
    if course.owner != request.user:
        return redirect('home')
    lesson = get_object_or_404(Lesson, pk=lesson_pk)
    if request.method == 'POST':
        form = LessonForm(request.POST, request.FILES, instance=lesson)
        if form.is_valid():
            form.save()
            return redirect('lesson', course_pk=course.pk, lesson_pk=lesson.pk)
    else:
        form = LessonForm(instance=lesson)
    return render(request, 'create_lesson.html', {'form': form, 'course': course, 'lesson': lesson})

@login_required
def lessons(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk)
    if request.user != course.owner and request.user.role == CustomUser.Role.TEACHER:
        return redirect('home')
    lessons = Lesson.objects.filter(course=course)
    return render(request, 'course_lessons.html', {'lessons': lessons, 'course': course})

@login_required
def lesson(request, course_pk, lesson_pk):
    course = get_object_or_404(Course, pk=course_pk)
    lesson = get_object_or_404(Lesson, pk=lesson_pk)
    if request.user != course.owner and request.user not in course.students.all():
        return redirect('home')
    return render(request, 'lesson.html', {'lesson': lesson, 'course': course})

@login_required
def delete_lesson(request, course_pk, lesson_pk):
    course = get_object_or_404(Course, pk=course_pk)
    lesson = get_object_or_404(Lesson, pk=lesson_pk)
    if request.user.role != CustomUser.Role.TEACHER or request.user != course.owner:
        return redirect('home')
    lesson.delete()
    return redirect('list_lessons', course_pk)

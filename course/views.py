from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from accounts.models import CustomUser
from .models import Course, Enrollment
from .forms import CourseForm
from lesson.models import Lesson

# Create your views here.
@login_required
def create_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit = False)
            course.owner = request.user
            course.save()
            return redirect('home')
    else:
        form = CourseForm()
    return render(request, 'add_course.html', {'form': form})

@login_required
def home(request):
    if request.user.role == CustomUser.Role.TEACHER:
        courses = Course.objects.filter(owner=request.user)
        return render(request, 'home.html', {'courses': courses})
    else:
        enrolled_courses = Course.objects.filter(enrollment__student=request.user)
        available_courses = Course.objects.filter(is_active=True).exclude(enrollment__student=request.user)
        return render(request, 'home.html', {'enrolled_courses': enrolled_courses, 'available_courses': available_courses})

@login_required
def update_course(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk)
    
    if course.owner != request.user:
        return redirect('home')
    
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES, instance=course)
        if form.is_valid():
            form.save()
            return redirect('course', course_pk=course.pk)
    else:
        form = CourseForm(instance=course)
    return render(request, "add_course.html", {'form': form, 'course': course})

@login_required
def course(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk)
    if request.user.role == CustomUser.Role.TEACHER:
        if request.user != course.owner:
            return redirect('home')
    return render(request, 'course.html', {'course': course})
@login_required
def enroll_course(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk)

    if request.user.role == CustomUser.Role.TEACHER:
        return redirect('home')

    if request.user in course.students.all():
        return redirect('course', course_pk=course.pk)

    Enrollment.objects.get_or_create(student=request.user, course=course)
    return redirect('course', course_pk=course.pk)

@login_required
def unenroll_course(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk)

    if request.user.role == CustomUser.Role.TEACHER:
        return redirect('home')

    Enrollment.objects.filter(student=request.user, course=course).delete()
    return redirect('home')

@login_required
def search_view(request):
    query = request.GET.get('q', '')
    accounts = []
    courses = []
    lessons = []
    
    if query:
        accounts = CustomUser.objects.filter(Q(first_name__icontains=query) | Q(last_name__icontains=query) | Q(username__icontains=query))[:10]
        courses = Course.objects.filter(Q(title__icontains=query) | Q(description__icontains=query))[:10]
        lessons = Lesson.objects.filter(Q(title__icontains=query) | Q(description__icontains=query))[:10]
    
    return render(request, 'search.html', {
        'accounts': accounts,
        'courses': courses,
        'lessons': lessons,
        'query': query
    })

# @login_required
# def search_account(request):
#     query = request.GET.get('q', '')
#     accounts = []
    
#     if query:
#         accounts = CustomUser.objects.filter(Q(first_name__icontains=query) | Q(last_name__icontains=query) | Q(username__icontains=query))[:10]
    
#     return render(request, 'search.html', {
#         'accounts': accounts,
#         'query': query
#     })

# @login_required
# def search_course(request):
#     query = request.GET.get('q', '')
#     courses = []
    
#     if query:
#         courses = Course.objects.filter(Q(title__icontains=query) | Q(description__icontains=query))[:10]
    
#     return render(request, 'search.html', {
#         'courses': courses,
#         'query': query
#     })

# @login_required
# def search_lesson(request):
#     query = request.GET.get('q', '')
#     lessons = []
    
#     if query:
#         lessons = Lesson.objects.filter(Q(title__icontains=query) | Q(description__icontains=query))[:10]
    
#     return render(request, 'search.html', {
#         'lessons': lessons,
#         'query': query
#     })

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.views import LogoutView
from .forms import CustomUserCreationForm
from django.conf import settings
from .models import CustomUser
from course.models import Course

# Create your views here
class MyLogoutView(LogoutView):
    http_method_names = ['get', 'post', 'options']
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        logout(request)
        return redirect(settings.LOGOUT_REDIRECT_URL or 'login')

def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

def profile(request, pk):
    user = get_object_or_404(CustomUser, pk=pk)
    if user.role == CustomUser.Role.TEACHER:
        courses = Course.objects.filter(owner=user)
    else:
        courses = Course.objects.filter(enrollment__student=user)
    return render(request, "profile.html", {'user':user, 'courses':courses})

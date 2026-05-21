from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, PasswordChangeView
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, UpdateView, TemplateView
from django.core.mail.backends.console import EmailBackend

from trainingsite import settings
from users.forms import LoginUserForm, RegisterUserForm, ProfileUserForm, UserPasswordChangeForm


# Create your views here.
class LoginUser(LoginView):
    form_class = LoginUserForm
    template_name = 'users/login.html'
    extra_context = {'title':'Авторизация'}
    #def get_success_url(self):
    #   return reverse_lazy('home')

def logout_user(request):
    logout(request)
    return HttpResponseRedirect(reverse('users:login')) # использование namespace, так как в проекте есть два html с названием login


class RegisterUser(CreateView):#Реализация через класс вышла в 2 раза меньше функции(базовые возможности)
    form_class = RegisterUserForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('users:login')
    extra_context = {'title':"Регистрация"}


def register(request):
    form = RegisterUserForm()
    if request.method == 'POST':
        form = RegisterUserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return render(request, 'users/register_done.html', {'form':form})
    elif request.method == 'GET':
        form = RegisterUserForm()
    return render(request,'users/register.html',{'form':form})

class UserProfile(LoginRequiredMixin, UpdateView):
    model = get_user_model()
    form_class = ProfileUserForm
    template_name = 'users/profile.html'
    extra_context = {'title': "Профиль пользователя", 'default_image': settings.DEFAULT_USER_IMAGE}
    def get_success_url(self):
        return reverse_lazy('users:profile')
    def get_object(self, *args, **kwargs):
        return self.request.user

class UserPasswordChange(LoginRequiredMixin,PasswordChangeView):
    form_class = UserPasswordChangeForm
    template_name = 'users/password_change.html'
    success_url = reverse_lazy("users:password_change_done")
    extra_context = {'title':'Смена пароля'}

class SocialAuthOptions(TemplateView):
    template_name = 'users/social_auth_options.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['backend'] = self.kwargs.get('backend')
        return context

    def post(self, request, *args, **kwargs):
        action = request.POST.get('action')
        backend = self.kwargs.get('backend')

        match action:
            case 'register':
                return redirect(reverse('users:registration'))
            case 'login':
                return redirect(reverse('users:login'))

        return super().post(request, *args, **kwargs)
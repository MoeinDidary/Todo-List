from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.utils.decorators import method_decorator, sync_and_async_middleware
from django.views import View
from account_module.forms import RegisterForm, LoginForm
from account_module.models import User

# Create your views here.

class RegisterFormView(View):
    def get(self, request):
        register_form = RegisterForm()
        context = {
            'register_form': register_form
        }
        return render(request, 'account_module/register.html', context)

    def post(self, request):
        register_form = RegisterForm(request.POST)
        if register_form.is_valid():
            username = register_form.cleaned_data.get("username")
            user_email = register_form.cleaned_data.get('email')
            user_password = register_form.cleaned_data.get('password')
            if User.objects.filter(username__iexact=username).exists():
                register_form.add_error('username', 'The Username Entered Is A Duplicate.')
            elif User.objects.filter(email__iexact=user_email).exists():
                register_form.add_error('email', 'The Email Entered Is A Duplicate.')
            else:
                new_user = User(username=username, email=user_email, is_active=True)
                new_user.set_password(user_password)
                new_user.save()

            context = {
                "register_form": register_form
            }
            return render(request, 'account_module/register.html', context)


class LoginFormView(View):
    def get(self, request):
        login_form = LoginForm()
        context = {
            'login_form': login_form
        }
        return render(request, 'account_module/login.html', context)

    def post(self, request):
        login_form = LoginForm(request.POST)
        if login_form.is_valid():
            user_email = login_form.cleaned_data.get('email')
            user_password = login_form.cleaned_data.get('password')
            user: User = User.objects.filter(email__iexact=user_email).first()
            if user is not None:
                if user.check_password(user_password):
                    login(request, user)
                    return redirect('show_home')
                else:
                    login_form.add_error('password', 'The Password Entered Is Incorrect.')
            else:
                login_form.add_error('email', 'No Email With These Details Was Found.')

            context = {
                'login_form': login_form
            }
            return render(request, 'account_module/login.html', context)


@method_decorator(login_required, name='dispatch')
class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('show_login')

    def post(self, request):
        logout(request)
        return redirect('show_login')

from django.db.models.fields import return_None
from django.shortcuts import render, redirect
from django.views.generic import View

from django.contrib.auth.models import User
from django.contrib.auth import authenticate , login , logout


class RegisterView(View):
    def get(self , request):
        return render(request , 'register.html')

    def post(self , request):
        if not request.POST.get('username') or not request.POST.get('password'):
            context = {'error' : 'Foydalanuvchi nomi va parolni kiriting!'}
            return render(request, 'register.html' , context)
        elif request.POST.get('password') != request.POST.get('repassword'):
            context = {'error' : 'Parollar mos emas!'}
            return render(request, 'register.html', context)
        elif request.POST.get('password') == request.POST.get('repassword'):

            user = authenticate(
                username = request.POST.get('username') ,
                password = request.POST.get('password')
            )

            if user is None:
                User.objects.create_user(
                    username=request.POST.get('username') ,
                    password=request.POST.get('password')
                )
            return redirect('login')

        return redirect('register')

class LoginView(View):
    def get(self , request):
        return render(request , 'login.html')

    def post(self , request):
        user = authenticate(
            username = request.POST.get('username') ,
            password = request.POST.get('password')
        )
        if user is not None:
            login(request, user)
            return redirect('home')
        elif not user:
            context = {'error': 'Foydalanuvchi nomi yoki parol xato!'}
            return render(request , 'login.html' , context)
        return redirect('register')

def logout_view(request):
    logout(request)
    return redirect('login')











































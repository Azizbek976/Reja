from idlelib.rpc import request_queue

from django.shortcuts import get_object_or_404, redirect , render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.base import View
from .models import *


class HomeView(LoginRequiredMixin , View):
    login_url = 'login'
    def get(self, request):
        if request.user.is_authenticated:
            tasks = Task.objects.filter(user=request.user).order_by('-created_at')

            context = {'tasks': tasks}

            return render(request, 'index.html', context)
        return redirect('register')

    def post(self, request):
        Task.objects.create(
            title=request.POST.get('title'),
            details=request.POST.get('details'),
            status=request.POST.get('status'),
            deadline=request.POST.get('deadline') if request.POST.get('deadline') else None ,
            user=request.user
        )
        return self.get(request)


class EditView(LoginRequiredMixin , View):
    def get(self, request, id):
        task = get_object_or_404(Task, id=id , user=request.user)

        context = {'task': task}
        return render(request, 'edit.html', context)

    def post(self, request, id):
        task = get_object_or_404(Task, id=id , user=request.user)

        task.title = request.POST.get('title')
        deadline = request.POST.get('deadline')
        if deadline:
            task.deadline = deadline
        else:
            task.deadline = None
        # task.deadline = request.POST.get('deadline')
        task.details = request.POST.get('details')
        task.status = request.POST.get('status')
        task.save()

        return redirect('home')


class DeleteView(View):
    def get(self, request, id):
        task = get_object_or_404(Task, id=id , user=request.user)
        task.delete()
        return redirect('home')


class DeleteConfirmView(View):
    def get(self, request, id):
        task = get_object_or_404(Task, id=id)
        context = {'task': task}
        return render(request, 'delete-confirm.html', context)





















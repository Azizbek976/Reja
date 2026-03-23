from django.contrib import admin
from main.models import *

class TaskAdmin(admin.ModelAdmin):
    list_display = ('id' , 'user' , 'title' , 'deadline' , 'status' , 'details' , 'created_at')
    list_editable = ('user' , 'title' , 'deadline' , 'status' , 'details')
    list_filter = ('user' , 'status')


admin.site.register(Task , TaskAdmin)
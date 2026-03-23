from django.urls import include , path
from django.contrib import admin
from django.conf.urls.static import static
from django.conf import settings

from main.views import HomeView, EditView, DeleteConfirmView, DeleteView

urlpatterns = [
    path('admin/', admin.site.urls),
    path(''  , HomeView.as_view() , name='home') ,
    path('edit/<int:id>/' , EditView.as_view() , name='edit') ,
    path('delete/<int:id>/confirm/', DeleteConfirmView.as_view(), name='delete-confirm'),
    path('delete/<int:id>/' , DeleteView.as_view() , name='delete') ,
    path('auth/' , include('users.urls')) ,
]
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('', views.todoapp, name='todoapp'),
    path('about/', views.aboutapp, name='about'),
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
    path('toggle/<int:task_id>/', views.toggle_task_status, name='toggle_status'),

] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT) 
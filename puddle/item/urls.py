from django.contrib import admin
from django.urls import path
from .import views

app_name = 'item'

urlpatterns = [
    #path("admin/", admin.site.urls),
    path('', views.items, name='items'),
    path('<int:pk>/', views.detail, name='detail'),
    path('<int:pk>/delete/', views.delete, name='delete'),
    path('new/', views.new, name='new'),
    path('<int:pk>/edit/', views.edit, name='edit'),
]
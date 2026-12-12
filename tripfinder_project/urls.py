from django.contrib import admin
from django.urls import path
from tours import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),        # <-- добавили name='index'
    path('info/', views.info, name='info'),     # <-- добавили name='info'
]


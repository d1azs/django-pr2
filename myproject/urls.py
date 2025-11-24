from django.contrib import admin
from django.urls import path
from mainapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('hello/<str:name>/<int:year>/', views.hello_path, name='hello_path'),

    path('hello2/', views.hello_get, name='hello_get'),

    path('hello3/', views.hello_post, name='hello_post'),

    path('comp/', views.compress_view, name='compress'),
    path('decomp/', views.decompress_view, name='decompress'),
]
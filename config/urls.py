from django.contrib import admin
from django.urls import path
from blog.views import hello_world

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', hello_world), # This makes the hello_world view the homepage
]

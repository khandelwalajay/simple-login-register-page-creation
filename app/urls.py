from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # root
    path('register/', views.register_view, name='register'),  # ✅ make sure names match
    path('login/', views.login_view, name='login'),
    path('home/', views.home_view, name='home_page'),  # Optional if using templates
]
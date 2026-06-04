from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='diets/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('profile/', views.profile, name='profile'),
    path('generate-diet/', views.generate_diet, name='generate_diet'),
    # YENİ EKLENEN: Diyet seçme linki
    path('select-diet/<int:diet_id>/', views.select_diet, name='select_diet'),
    
]
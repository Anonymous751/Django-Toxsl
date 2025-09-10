
from django.urls import path
from myapp import views
from django.contrib.auth import views as auth_views
from .forms import EmailLoginForm

urlpatterns = [
    path('', views.HomeView, name='home'),
    path('about/', views.AboutView, name='about'),
    path('contact/', views.ContactView, name='contact'),
    path('register/', views.RegisterView, name='register'),
   
    path('login/', auth_views.LoginView.as_view(
        template_name='myapp/login.html',
        authentication_form=EmailLoginForm
    ), name='login'),
   path('logout/', auth_views.LogoutView.as_view(
        next_page='home'  # redirects to home after logout
    ), name='logout'),
   path("profile/", views.ProfileView, name="profile"), 

]

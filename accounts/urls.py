from django.urls import path
from . import views

urlpatterns = [
    # 1. Signup Route (POST request ke liye)
    path('signup/', views.signup_user, name='signup'),

    # # 2. Network/Level Route (GET request ke liye)
    # # <str:username> dynamic part hai, yahan user ka naam aayega
    path('network/<str:username>/', views.get_user_level_data, name='user_network'),
    path('network/<str:username>/', views.get_data, name='user_network'),



]
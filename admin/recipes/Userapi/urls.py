from django.urls import path
from . import views

urlpatterns = [
    
    path('signup/', views.Signup, name='signup_api'),
    path('login/', views.login, name='login_api'),
    path('home/', views.home, name='home_api'),
    path('my_recipes/', views.my_recipes, name='my_recipes_api'),
    path('add_recipe/', views.add_recipe, name='add_recipe_api'),
    path('profile/', views.profile, name='profile_api'),
    path('view_recipe/<int:recipe_id>/', views.view_recipe, name='view_recipe_api'),
    path('edit_password/', views.edit_password, name='edit_password_api'),
    path('edit_recipe/<int:recipe_id>/', views.edit_recipe, name='edit_recipe_api'),
    path('edit_profile/<int:user_id>/', views.edit_profile, name='edit_profile_api'),
    path('delete_recipe/<int:recipe_id>/', views.delete_recipe, name='delete_recipe_api'),

    
    
]
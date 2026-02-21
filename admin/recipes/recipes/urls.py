from django.urls import path,include
from admin_app import views
from django.conf import settings

from django.conf.urls.static import static

urlpatterns = [
    
    path('', views.admin_login, name='admin_login'),
    path('home/', views.Home, name='home'),
    path('most_view/', views.most_view, name='most_view'),
    path('user_list/', views.user_list, name='user_list'),
    path('user_profile/<int:user_id>/', views.user_profile, name='user_profile'),
    path('recipe_list/', views.recipe_list, name='recipe_list'),
    path('view_recipe/<int:recipe_id>/', views.viewRecipe, name='view_recipe'),

    path('userapi/', include('Userapi.urls')),

]

urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
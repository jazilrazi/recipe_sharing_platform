from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK, HTTP_400_BAD_REQUEST, HTTP_404_NOT_FOUND, HTTP_401_UNAUTHORIZED
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.http import JsonResponse
from admin_app.models import User, recipe
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect




def admin_login(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        print("admin login email",email,"password",password)
       
        user = authenticate(request,   email=  email, password=password)

        if user is not None and user.is_admin:
            login(request, user)
            return redirect('/home/')
    return render(request, 'login.html')


@login_required(login_url='/login/')
def Home(request):
    
    recipe_list=recipe.objects.all()
    return render(request,'home.html',{'recipe_list':recipe_list})
  

def viewRecipe(request, recipe_id):
    recipe_obj = recipe.objects.get(id=recipe_id)
    return render(request, 'view_recipe.html', {'recipe': recipe_obj})


def most_view(request):
    recipes = recipe.objects.all().order_by('-views')  # 👈 descending
    
    return render(request, 'most_view.html', {'context': recipes})



def user_list(request):

    user_list=User.objects.all()
    return render(request,'user_list.html',{'user_list':user_list})

    



def user_profile(request,user_id):
    user_list=User.objects.get(id=user_id)
    recipe_list=recipe.objects.filter(created_by=user_id)

    return render(request, 'user_profile.html', {'user_list': user_list, 'recipe_list': recipe_list})

def recipe_list(request):
    return render(request, 'recipes_list.html')




from django.contrib.auth import authenticate
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK, HTTP_400_BAD_REQUEST, HTTP_404_NOT_FOUND, HTTP_401_UNAUTHORIZED
from rest_framework.authtoken.models import Token
from django.http import JsonResponse
from admin_app.models import User, recipe
from rest_framework.permissions import IsAuthenticated
from .serializers import RecipeSerializer




@api_view(['POST'])
@permission_classes((AllowAny,))

def Signup(request):
        email  = request.data.get("email")
        password = request.data.get("password")
        name = request.data.get("name")

        if not name or not email or not password:
            return Response({'message':'All fields are required'})
        if User.objects.filter(email=email).exists():
            return  JsonResponse({'message':'Email already exist'})
        user = User.objects.create_user(email=email,password=password)
        user.name = name
        user.save()
        return JsonResponse({'message':'user created successsfully'} ,status = 200)


@csrf_exempt
@api_view(["POST"])
@permission_classes((AllowAny,))
def login(request):
    email = request.data.get("email")
    password = request.data.get("password")
    if email is None or password is None:
        return Response({'error': 'Please provide both email and password'},
                        status=HTTP_400_BAD_REQUEST)
    user = authenticate(email=email, password=password)
    if not user:
        return Response({'error': 'Invalid Credentials'},
                        status=HTTP_404_NOT_FOUND)
    token, _ = Token.objects.get_or_create(user=user)
    return Response({'token': token.key},status=HTTP_200_OK)


@api_view(['POST'])
@permission_classes((IsAuthenticated,))
def add_recipe(request):
     recipe_name = request.data.get("recipe_name")
     cook_time = request.data.get("cook_time")
     image = request.data.get("image")
     descreption = request.data.get("description")
     ingredients = request.data.get("ingredients")
     prepreation = request.data.get("instructions")
     difficalty_level = request.data.get("difficalty_level")
     creted_by = request.user
     print(recipe_name,cook_time,image,descreption,ingredients,prepreation)

     if not recipe_name or not cook_time or not image or not descreption or not ingredients or not prepreation:
          return Response({'message':'All fields are required'})
     recipes = recipe.objects.create(recipe_name=recipe_name,cook_time=cook_time,images=image,description=descreption,ingredients=ingredients,instructions=prepreation,difficulty_level=difficalty_level,created_by=creted_by)
     recipes.save()
     return JsonResponse({'message':'recipe created successsfully'} ,status = 200)






@api_view(['GET'])
@permission_classes((IsAuthenticated,))
def my_recipes(request):
     user = request.user
     recipes = recipe.objects.filter(created_by=user)
     serializer=RecipeSerializer(recipes, many=True)
     return JsonResponse({'recipe': serializer.data}  , status=200)
   




@api_view(['GET'])
@permission_classes((IsAuthenticated,))
def profile(request):
     user = request.user
     data = {
          'name': user.name,
          'email': user.email,
     }
     return JsonResponse({'profile': data}, status=200)   



@api_view(['GET'])
@permission_classes((IsAuthenticated,))
def view_recipe(request, recipe_id):
     try:
          recipes = recipe.objects.get(id=recipe_id)
          serializer=RecipeSerializer(recipes)
          
          return JsonResponse({'recipe': serializer.data}  , status=200)
     except recipe.DoesNotExist:
          return JsonResponse({'message':'Recipe not found'}, status=404)
     

@api_view(['GET'])
@permission_classes((IsAuthenticated,))
def home(request):
     recipes = recipe.objects.all().order_by('-views')[:10]
     serializer=RecipeSerializer(recipes, many=True)
     data = serializer.data

     return JsonResponse({'recipes': data}, status=200)  



@api_view(['POST'])
@permission_classes((IsAuthenticated,))
def edit_password(request):
     user_id = request.user.id
     user = User.objects.get(id=user_id)
     print("password changing user",user)
   
     new_password = request.data.get("newPassword")
     CURRENT_PASSWORD = request.data.get("currentPassword")
     CONFRIM_PASSWORD = request.data.get("confirmPassword")
     print("new password",new_password,"current password",CURRENT_PASSWORD,"confirm password",CONFRIM_PASSWORD)

     if not new_password or not CURRENT_PASSWORD or not CONFRIM_PASSWORD:
          return JsonResponse({'message':'All fields are required'}, status=400)
     if new_password != CONFRIM_PASSWORD:
          return JsonResponse({'message':'New password and confirm password do not match'}, status=400)
     if not user.check_password(CURRENT_PASSWORD):
          return JsonResponse({'message':'Current password is incorrect'}, status=400)
     
     user.set_password(new_password)
     user.save()
     return JsonResponse({'message':'Password updated successfully'}, status=200)



     
@api_view(['POST'])
@permission_classes((IsAuthenticated,))
def edit_recipe(request, recipe_id):
     user = request.user
     try:
          recipes = recipe.objects.get(id=recipe_id)
          if recipes.created_by != user:
               return JsonResponse({'message':'Unauthorized'}, status=401)
          # image need to save to the media folder and then save the path to the database
          

          recipe_name = request.data.get("recipe_name")
          
          cook_time = request.data.get("cook_time")
          image = request.FILES.get("image")
          print(image)
          descreption = request.data.get("description")
          ingredients = request.data.get("ingredients")
          prepreation = request.data.get("instructions")
          difficalty_level = request.data.get("difficulty_level")
          print(recipe_name,cook_time,image,descreption,ingredients,prepreation,difficalty_level)
          if not recipe_name or  not cook_time or not image or not descreption or not ingredients or not prepreation or not difficalty_level:

               return Response({'message':'All fields are required'})
          
          recipes.recipe_name = recipe_name

          recipes.cook_time = cook_time
          recipes.images = image
          recipes.description = descreption
          recipes.ingredients = ingredients
          recipes.instructions = prepreation
          recipes.difficulty_level = difficalty_level
          
          recipes.save()
          
          return JsonResponse({'message':'Recipe updated successfully'}, status=200)
     except recipe.DoesNotExist:
          return JsonResponse({'message':'Recipe not found'}, status=404)
     




@api_view(['POST'])
@permission_classes((IsAuthenticated,))
def edit_profile(request, user_id):
     user = request.user
     if user.id != user_id:
          return JsonResponse({'message':'Unauthorized'}, status=401)
     name = request.data.get("name")
     email = request.data.get("email")
     if not name or not email:
          return JsonResponse({'message':'Name and email are required'}, status=400)
     if User.objects.filter(email=email).exclude(id=user_id).exists():
          return JsonResponse({'message':'Email already exists'}, status=400)
     user.name = name
     user.email = email
     user.save()
     return JsonResponse({'message':'Profile updated successfully'}, status=200)


@api_view(['DELETE'])
@permission_classes((IsAuthenticated,))
def delete_recipe(request, recipe_id):
     user = request.user
     try:
          recipes = recipe.objects.get(id=recipe_id)
          if recipes.created_by != user:
               return JsonResponse({'message':'Unauthorized'}, status=401)
          recipes.delete()
          return JsonResponse({'message':'Recipe deleted successfully'}, status=200)
     except recipe.DoesNotExist:
          return JsonResponse({'message':'Recipe not found'}, status=404)
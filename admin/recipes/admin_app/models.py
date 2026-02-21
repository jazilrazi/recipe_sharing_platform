from django.contrib.auth.models import AbstractBaseUser, BaseUserManager 
from django.db import models 


class UserManager(BaseUserManager): 
      def create_user(self, email, password=None): 
            if not email: 
                 raise ValueError("Users must have an email address") 
            email = self.normalize_email(email) 
            user = self.model(email=email) 
            user.set_password(password) 
            user.save(using=self._db) 
            return user 
            
      def create_superuser(self, email, password): 
         user = self.create_user(email, password) 
         user.is_admin = True 
         User.is_superuser = True 
         user.save(using=self._db) 
         return user 
 
class User(AbstractBaseUser): 
    email = models.EmailField(unique=True) 
    name = models.CharField(max_length=255) 
    is_active = models.BooleanField(default=True) 
    is_admin = models.BooleanField(default=False) 
    objects = UserManager() 
 
    USERNAME_FIELD = 'email'

class recipe(models.Model):
    Choices = (
         ('Easy', 'Easy'),
         ('Medium', 'Medium'),
         ('Hard', 'Hard'),
    )
    recipe_name = models.CharField(max_length=255)
    description = models.TextField()
    ingredients = models.TextField()
    instructions = models.TextField()
    difficulty_level = models.CharField(max_length=50 ,choices=Choices)
    images = models.FileField(upload_to='')
    views = models.IntegerField(default=0)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    cook_time = models.IntegerField()

  
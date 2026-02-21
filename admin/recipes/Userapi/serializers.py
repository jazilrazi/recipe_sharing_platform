from rest_framework import serializers
from admin_app.models import recipe

class RecipeSerializer(serializers.ModelSerializer):
    class Meta:
        model = recipe
        fields = '__all__'
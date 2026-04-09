from rest_framework import serializers
from post.models import Category, Post
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "date_joined"]
     

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "title", "post_count"]
        
        
class PostSerializer(serializers.ModelSerializer):
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source="category",
        write_only=True
    )

    
    category = CategorySerializer(read_only=True)
    author = UserSerializer(read_only=True)
    
    
    class Meta:
        model = Post
        fields = ["id", "author", "category_id", "title", "body", "category", "created_at", "updated_at"]
        
        
    
    def create(self, validated_data):
        request = self.context.get("request")
        user = request.user
        validated_data["author"] = user
        return super().create(validated_data)
        
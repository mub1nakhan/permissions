from main.models import Book, Author, Category
from rest_framework import serializers


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name', "year", "book_count"]
        
        
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "title", "book_count"]
        

class BookDetailSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    
    

    class Meta:
        model = Book
        fields = ["id", "title", "description", "author", "price", "category", "created_at", "updated_at"]
        read_anly_fields = ["created_at", "updated_at"]
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      
        
class BookSerializer(serializers.ModelSerializer):
    
    
    class Meta:
        model = Book
        fields = "__all__"
        
# class MemberSerializer(serializers.ModelSerializer):
#     book = BookSerializer(read_only=True)
    
#     class Meta:
#         model = Member
#         fields = "__all__"
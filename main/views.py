from django.shortcuts import render
from main.models import Book,Author, Category
from rest_framework.response import Response
from rest_framework.decorators import api_view
from main.serializers import BookSerializer, AuthorSerializer, CategorySerializer, BookDetailSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404


@api_view(["GET"])
def first_api(request):
    return Response({
        "success": "True",
        "message": "api ga murojaat qildingiz",
        "method": request.method
        
        
        
    })
    

@api_view(["GET", "POST"])
def books_api(request):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    
    
    if request.method == "POST":
        serializer = BookSerializer(data = request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        
    
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET", "POST"])
def author_api(request):
    author = Author.objects.all()
    serializer = AuthorSerializer(author, many=True)
    
    
    if request.method == "POST":
        serializer = AuthorSerializer(data = request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=400)
        
        
    
    return Response(serializer.data, status=status.HTTP_200_OK)
    
    
@api_view(["GET", "POST"])
def category_api(request):
    category = Category.objects.all()
    serializer = CategorySerializer(category, many=True)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["GET", "POST", "PATCH"])
def book_detail_api(request, pk):
    book = get_object_or_404(Book, id=pk)
    
    serializer = BookDetailSerializer(book)
    
    if request.method == "PATCH":
        serializer = BookDetailSerializer(book, data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
        
    
    return Response(serializer.data, status=200)

# @api_view(["GET", "POST", "PATCH"])
# def member_api(request):
#     member = Member.objects.all()
#     serializer = MemberSerializer(member, data=request.data)
    
#     if serializer.is_valid():
#         serializer.save()
    
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#     return Response(serializer.data, status=status.HTTP_200_OK)
     


@api_view(["GET"])
def me_api(request):
    if not request.user.is_authenticated:
    
        return Response({
            
            "success": "False",
            "message": "Siz tizimga kirmagansiz.."
            
        }) 
    user = request.user
    return Response({
        "user": user.username
    })


        

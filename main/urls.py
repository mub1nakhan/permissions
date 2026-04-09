from django.urls import path
from main import views

urlpatterns = [
    path("", views.first_api, name="frist_api"),
    path("books/", views.books_api, name="books_api"),
    path("author/", views.author_api, name="author_api"),
    path("category/", views.category_api, name="category_api"),
    path("books/<int:pk>/", views.book_detail_api, name="book_detail_api"),
    path("me/", views.me_api, name="me_api")
    
    
    # path("member/", views.member_api, name="member_api")
    
]

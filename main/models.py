from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=255)
    year = models.PositiveIntegerField()

    @property
    def book_count(self):
        return self.book.count() 
    
    def __str__(self):
        return self.name
    
class Category(models.Model):
    title = models.CharField(max_length=255)
    
    @property
    def book_count(self):
        return self.book.count() 
    
    def __str__(self):
        return self.title
    

class Book(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    price = models.PositiveIntegerField()
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, related_name="book")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name="book")
    
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    


# class Member(models.Model):
#     name = models.CharField(max_length=255)
#     phone_number = models.CharField(max_length=15)
#     book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="member")
    
    
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
    
    
#     def __str__(self):
#         return self.name
    

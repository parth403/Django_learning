from django.db import models
from datetime import date
from django.db.models import signals
from django.dispatch import receiver
from django.db.models.signals import post_save

# Create your models here.
class Author(models.Model):
    name=models.CharField(max_length=100)
    bio=models.TextField()
    date_of_birth=models.DateField()
    nationality=models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
class Category(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()

    def __str__(self):
        return self.name
    
class Book(models.Model):
    title=models.CharField(max_length=100)
    isbn=models.CharField(max_length=30,unique=True)
    published_date=models.DateField()
    pages=models.IntegerField()
    author=models.ForeignKey(Author,on_delete=models.CASCADE,related_name='books')
    categories=models.ManyToManyField(Category)
    available_copies=models.IntegerField()

    def __str__(self):
        return self.title
    
class Member(models.Model):
    name=models.CharField(max_length=50)
    email=models.CharField(max_length=100,unique=True)
    joined_date=models.DateField()
    is_active=models.BooleanField()

    def __str__(self):
        return self.name
    
class BorrowRecord(models.Model):
    book=models.ForeignKey(Book,on_delete=models.CASCADE,related_name='borrow_records')
    member=models.ForeignKey(Member,on_delete=models.CASCADE,related_name='borrow_records')
    borrowed_on=models.DateField()
    due_date=models.DateField()
    returned_on=models.DateField(null=True,blank=True)

    def __str__(self):
        return f"{self.member.name} borrowed {self.book.title}"
    
    class Meta:
        ordering=['-borrowed_on']

    @property
    def is_overdue(self):
        if self.returned_on is None and self.due_date<date.today():
            return True
        return False
    
@receiver(post_save,sender=BorrowRecord)
def decrease_available_copies(sender,instance,created,**kwargs):
    if created:
        book=instance.book
        if book.availabe_copies>0:
            book.available_copies-=1
            book.save()
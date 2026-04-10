from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(Category)
admin.site.register(Member)

class BorrowRecordInline(admin.TabularInline):
    model=Book
    extra=1

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display=['title']
    list_filter=['published_date','author']


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display=['name','date_of_birth']
    list_filter=['date_of_birth','nationality']
    fields=['name','bio',('date_of_birth','nationality')]
    inlines=[BorrowRecordInline]

@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display=['book']
    list_filter=['borrowed_on','due_date']




    


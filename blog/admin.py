from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(Blog)
admin.site.register(Document)
admin.site.register(Image1)

class BlogAdmin(admin.ModelAdmin):
    list_display=['name']

@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
    list_display=['blog','rating']
    list_filter=['pub_date','mod_date']
    fieldsets=[
        (None,{
            'fields':('blog','headline','body_text','pub_date','rating')
        }),
        ('Availability',{
            'fields':('authors','number_of_comments','number_of_pingbacks')
        })
    ]
    search_fields=['rating']
    list_display_links=['blog']
    readonly_fields=['pub_date']
    list_editable=['rating']
    date_hierarchy='pub_date'

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display=['name']
    list_filter=['email']
    search_fields=['name']
    list_per_page=1
